# Web crawl and batch scrape

```python
from crawlora_web import Client, crawl_and_wait, scrape_batch

with Client() as client:  # CRAWLORA_API_KEY
    status = crawl_and_wait(client, {
        "url": "https://example.com/",
        "limits": {"max_credits": 25, "max_pages": 10, "max_depth": 1},
    }, timeout=120, poll_interval=2)
    print(status["job_id"], status["state"], status.get("partial"))
    for outcome in scrape_batch(client, ["https://example.com/"],
                                concurrency=4, options={"formats": ["markdown"]}):
        print(outcome)
```

```js
import { Client, crawlAndWait, scrapeBatch } from "@crawlora-org/web";

const client = new Client({ apiKey: process.env.CRAWLORA_API_KEY });
const status = await crawlAndWait(client, {
  url: "https://example.com/",
  limits: { max_credits: 25, max_pages: 10, max_depth: 1 },
}, { timeout: 120_000, pollInterval: 2_000 });
console.log(status.job_id, status.state, status.partial);
for await (const outcome of scrapeBatch(client, ["https://example.com/"], {
  concurrency: 4, options: { formats: ["markdown"] },
})) {
  console.log(outcome);
}
```

Polling times are seconds in Python and milliseconds in Node.js. The polling
deadline starts after submission. Polling retries transient status reads up to
three consecutive times by default and honors `Retry-After` within the
deadline. A timeout ends local polling. To resume, keep the job ID returned by
`client.request("web-crawl", {"request": body})` and call `wait_for_crawl` or
`waitForCrawl`. Submit with your own stable `idempotency_key` if you need to
recover from an ambiguous submission. The helper returns all terminal states
and retains partial-result metadata. Use `web-crawl-results` with `job_id` and
the returned `next_cursor` to read outcomes.

Batch scraping yields results in input order, using at most the given number
of URLs in each concurrent group. Each result contains either `data` or an
`error` and the original URL. Node.js polling and batching accept an
`AbortSignal`.
