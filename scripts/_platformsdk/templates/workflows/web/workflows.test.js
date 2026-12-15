import test from "node:test";
import assert from "node:assert/strict";
import { Client, crawlAndWait, waitForCrawl, scrapeBatch } from "../src/index.js";

const json = (data, status = 200) => new Response(JSON.stringify({ data }), {
  status, headers: { "content-type": "application/json" },
});

test("validates before submission, polls transient errors and returns terminal status", async () => {
  const calls = [];
  const client = new Client({ apiKey: "mock", fetch: async (url, init) => {
    calls.push([String(url), init.method]);
    if (init.method === "POST") {
      assert.equal(JSON.parse(init.body).url, "https://example.com");
      return json({ job_id: "test" }, 202);
    }
    return calls.length === 2 ? json({}, 503) : json({ state: "failed", partial: true });
  }});
  const request = { url: "https://example.com", limits: { max_credits: 25 } };
  await assert.rejects(crawlAndWait(client, request, { timeout: 0 }), RangeError);
  assert.equal(calls.length, 0);
  assert.deepEqual(await crawlAndWait(client, request, { pollInterval: 1 }), { state: "failed", partial: true });
  assert.equal(calls.length, 3);
  assert.match(calls[2][0], /\/web\/crawl\/test$/);
});

test("bounds polling and preserves order with limited scrape concurrency", async () => {
  let peak = 0;
  let active = 0;
  const client = new Client({ apiKey: "mock", fetch: async (_url, init) => {
    if (init.method === "GET") return json({ state: "running" });
    active++;
    peak = Math.max(active, peak);
    await new Promise(resolve => setTimeout(resolve, 5));
    active--;
    return json(JSON.parse(init.body));
  }});
  await assert.rejects(waitForCrawl(client, "test", { timeout: 10 }), /Timed out.*test/);
  const urls = ["https://a.example.com", "https://b.example.com", "https://c.example.com"];
  const seen = [];
  for await (const row of scrapeBatch(client, urls, { concurrency: 2 })) seen.push(row.data.url);
  assert.deepEqual(seen, urls);
  assert.equal(peak, 2);
});

test("cancels a crawl with a bodyless POST", async () => {
  const client = new Client({ apiKey: "mock", fetch: async (url, init) => {
    assert.match(String(url), /\/web\/crawl\/example\/cancel$/);
    assert.equal(init.method, "POST");
    assert.equal(init.body, undefined);
    return json({ state: "cancelled" });
  }});
  const response = await client.request("web-crawl-cancel", { job_id: "example" });
  assert.equal(response.data.state, "cancelled");
});
