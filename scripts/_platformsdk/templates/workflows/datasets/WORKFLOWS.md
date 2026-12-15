# Dataset exports and incremental sync

Use the search operation ID from the API reference. The helpers fetch pages
when consumed and support offset or cursor pagination according to the
search operation. For example, X users exposes `crawled_after` and
`crawled_before` for incremental refreshes and returns a stable `id`.
Choose a key supported by the dataset. For a compound key, pass a function.

```python
from crawlora_datasets import Client, dataset_jsonl, dataset_pages, dataset_rows

with Client() as client, open("x-users.jsonl", "w", encoding="utf-8") as out:
    pages = dataset_pages(client, "datasets-x-users-search",
                          {"crawled_before": "2026-12-02T00:00:00Z"},
                          since=("crawled_after", "2026-12-01T00:00:00Z"),
                          key="id")
    out.writelines(dataset_jsonl(dataset_rows(pages)))
```

```js
import { createWriteStream } from "node:fs";
import { pipeline } from "node:stream/promises";
import { Client, datasetJsonl, datasetPages, datasetRows } from "@crawlora-org/datasets";

const client = new Client({ apiKey: process.env.CRAWLORA_API_KEY });
const pages = datasetPages(client, "datasets-x-users-search",
  { crawled_before: "2026-12-02T00:00:00Z" },
  { since: ["crawled_after", "2026-12-01T00:00:00Z"], key: "id" });
await pipeline(datasetJsonl(datasetRows(pages)), createWriteStream("x-users.jsonl"));
```

Use `dataset_csv(rows, ["id", "username"])` or
`datasetCsv(rows, ["id", "username"])` to stream CSV. Python also offers
`dataset_dataframe(rows)` with pandas installed, which loads the records into
memory. Deduplication keeps the first row per key in each iteration and
stores keys in memory. To deduplicate across a resumed iteration, seed
`seen_ids` or `seenIds` with the IDs already stored, or upsert by ID at the
destination.

For a resumable export, iterate pages directly. Upsert each page's `rows` and
persist its JSON-serializable `checkpoint` together, then pass the checkpoint
back with the same operation, filter values, and page size. A null
`position` marks completion of the available window. If a page has
`truncated` set, partition the query with filters before treating it as a
complete export. Flat row streams raise when they hit the search's offset
window. A cursor can expire, and offset results can move during export.

For incremental sync, use a fixed upper bound for each run if the dataset
provides one. Advance the stored watermark after a completed export. Overlap
windows and upsert by key to capture late arrivals and inclusive timestamp
boundaries. These search filters reflect the dataset's published freshness
field. Deletions require a separate reconciliation.
