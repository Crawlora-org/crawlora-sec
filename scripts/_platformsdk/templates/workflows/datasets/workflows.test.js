import test from "node:test";
import assert from "node:assert/strict";
import { Client, datasetPages, datasetRows, datasetJsonl, datasetCsv } from "../src/index.js";

const json = data => new Response(JSON.stringify({ data }), {
  headers: { "content-type": "application/json" },
});
async function collect(stream) {
  const values = [];
  for await (const value of stream) values.push(value);
  return values;
}

test("streams offset pages with checkpoint resume, freshness and deduplication", async () => {
  const calls = [];
  const client = new Client({ apiKey: "mock", fetch: async url => {
    const query = new URL(url).searchParams;
    calls.push(query);
    const page = query.get("page");
    return json({ items: [{ id: page === "3" ? "2" : "1" }], page_size: 1, total: 3 });
  }});
  const op = "datasets-x-users-search";
  const options = { pageSize: 1, since: ["crawled_after", "2026-12-01"], key: "id" };
  const iterator = datasetPages(client, op, {}, options);
  assert.deepEqual(calls, []);
  const { checkpoint } = (await iterator.next()).value;
  await iterator.return();
  const pages = datasetPages(client, op, {}, { ...options, checkpoint, seenIds: ["1"] });
  assert.deepEqual(await collect(datasetJsonl(datasetRows(pages))), ['{"id":"2"}\n']);
  assert.deepEqual(calls.map(query => query.get("page")), ["1", "2", "3"]);
  assert.equal(calls[2].get("crawled_after"), "2026-12-01");
  assert.deepEqual(await collect(datasetCsv([{ name: 'a,"b"' }], ["name"])), ["name\r\n", '"a,""b"""\r\n']);
});

test("passes opaque cursors through the real request encoder", async () => {
  const calls = [];
  const client = new Client({ apiKey: "mock", fetch: async url => {
    calls.push(new URL(url).searchParams);
    return json({ items: [{ id: calls.length }], next_cursor: calls.length === 1 ? "opaque+/=" : null });
  }});
  const rows = await collect(datasetRows(datasetPages(client, "datasets-congress-filings-search")));
  assert.deepEqual(rows, [{ id: 1 }, { id: 2 }]);
  assert.equal(calls[1].get("cursor"), "opaque+/=");
});
