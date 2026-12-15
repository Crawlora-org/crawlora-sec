import { CrawloraError } from "./client.js";

const terminal = new Set(["succeeded", "failed", "cancelled"]);
const pending = new Set(["queued", "running", "cancelling"]);
const retryable = new Set([0, 408, 429, 500, 502, 503, 504]);

function sleep(ms, signal) {
  signal?.throwIfAborted();
  return new Promise((resolve, reject) => {
    const abort = () => {
      clearTimeout(timer);
      reject(signal.reason);
    };
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", abort);
      resolve();
    }, ms);
    signal?.addEventListener("abort", abort, { once: true });
  });
}

function idempotencyKey() {
  return globalThis.crypto?.randomUUID?.() ??
    `crawl-${Date.now()}-${Math.random().toString(36).slice(2)}-${Math.random().toString(36).slice(2)}`;
}

function retryDelay(error, interval) {
  const header = Object.entries(error.headers).find(([name]) => name.toLowerCase() === "retry-after")?.[1];
  if (!header) return interval;
  const delay = Number.isFinite(Number(header)) ? Number(header) * 1000 : Date.parse(header) - Date.now();
  return Number.isFinite(delay) ? Math.max(interval, delay) : interval;
}

function validateWait({ timeout = 600_000, pollInterval = 1_000, maxRetries = 3 } = {}) {
  if (![timeout, pollInterval].every(n => Number.isFinite(n) && n > 0 && n <= 2_147_483_647)) {
    throw new RangeError("timeout and pollInterval must be positive and fit in a timer");
  }
  if (!Number.isSafeInteger(maxRetries) || maxRetries < 0) {
    throw new RangeError("maxRetries must be a nonnegative integer");
  }
  return { timeout, pollInterval, maxRetries };
}

export async function waitForCrawl(client, jobId, options = {}) {
  const { timeout, pollInterval, maxRetries } = validateWait(options);
  const { signal } = options;
  const deadline = performance.now() + timeout;
  let failures = 0;
  const expired = () => new Error(`Timed out waiting for crawl ${jobId}`);
  while (performance.now() < deadline) {
    signal?.throwIfAborted();
    let delay = pollInterval;
    const budget = AbortSignal.timeout(Math.max(1, Math.ceil(deadline - performance.now())));
    const controller = new AbortController();
    const cancel = () => controller.abort(signal?.aborted ? signal.reason : budget.reason);
    signal?.addEventListener("abort", cancel, { once: true });
    budget.addEventListener("abort", cancel, { once: true });
    try {
      const { data } = await client.request("web-crawl-status", { job_id: jobId }, {
        timeout: Math.max(1, deadline - performance.now()), retries: 0, signal: controller.signal,
      });
      if (performance.now() >= deadline) throw expired();
      if (terminal.has(data.state)) return data;
      if (!pending.has(data.state)) throw new Error(`Unknown crawl job state: ${data.state}`);
      failures = 0;
    } catch (error) {
      signal?.throwIfAborted();
      if (performance.now() >= deadline) throw expired();
      if (!(error instanceof CrawloraError) || error.retryable === false ||
          !retryable.has(error.status) || failures >= maxRetries) throw error;
      failures++;
      delay = retryDelay(error, pollInterval);
    } finally {
      signal?.removeEventListener("abort", cancel);
      budget.removeEventListener("abort", cancel);
    }
    await sleep(Math.max(0, Math.min(delay, deadline - performance.now())), signal);
  }
  throw expired();
}

export async function crawlAndWait(client, request, options = {}) {
  validateWait(options);
  options.signal?.throwIfAborted();
  const { data } = await client.request("web-crawl", {
    request: { ...request, idempotency_key: request.idempotency_key ?? idempotencyKey() },
  }, { retries: 0, signal: options.signal });
  return waitForCrawl(client, data.job_id, options);
}

export async function* scrapeBatch(client, urls, { concurrency = 4, options = {}, signal } = {}) {
  if (!Number.isInteger(concurrency) || concurrency < 1 || concurrency > 32) {
    throw new RangeError("concurrency must be an integer from 1 to 32");
  }
  const scrape = async url => {
    try {
      const { data } = await client.request("web-scrape", { scrapeOption: { ...options, url } }, { signal });
      return { url, data };
    } catch (error) {
      signal?.throwIfAborted();
      if (!(error instanceof CrawloraError)) throw error;
      return { url, error };
    }
  };
  let chunk = [];
  for await (const url of urls) {
    signal?.throwIfAborted();
    chunk.push(url);
    if (chunk.length === concurrency) {
      yield* await Promise.all(chunk.map(scrape));
      chunk = [];
    }
  }
  yield* await Promise.all(chunk.map(scrape));
}
