import json
import unittest
from urllib.parse import parse_qs, urlsplit

from __MODULE__ import Client, dataset_pages, dataset_rows, dataset_jsonl, dataset_csv
from __MODULE__.client import _Response


class DatasetWorkflows(unittest.TestCase):
    def test_offset_checkpoint_dedup_and_serialization(self):
        calls = []

        def transport(request, _timeout):
            query = parse_qs(urlsplit(request.full_url).query)
            calls.append(query)
            page = query["page"][0]
            rows = [{"id": "1"}] if page == "1" else [{"id": "1" if page == "2" else "2"}]
            data = {"items": rows, "page_size": 1, "total": 3}
            return _Response(200, {"content-type": "application/json"}, json.dumps({"data": data}).encode())

        with Client(api_key="mock", transport=transport) as client:
            op = "datasets-x-users-search"
            options = {"page_size": 1, "key": "id", "since": ("crawled_after", "2026-12-01")}
            pages = dataset_pages(client, op, **options)
            self.assertEqual(calls, [])
            checkpoint = next(pages)["checkpoint"]
            stable = json.loads(json.dumps(checkpoint))
            rows = dataset_rows(dataset_pages(client, op, **options, checkpoint=stable, seen_ids=["1"]))
            self.assertEqual([json.loads(line) for line in dataset_jsonl(rows)], [{"id": "2"}])
            with self.assertRaisesRegex(ValueError, "original operation and query"):
                next(dataset_pages(client, op, {"username": "somebody"}, **options, checkpoint=stable))
        self.assertEqual([query["page"][0] for query in calls], ["1", "2", "3"])
        self.assertEqual(calls[-1]["crawled_after"], ["2026-12-01"])
        self.assertEqual(list(dataset_csv([{"name": 'a,"b"'}], ["name"])), ["name\r\n", '"a,""b"""\r\n'])

    def test_cursor_uses_opaque_continuation(self):
        calls = []

        def transport(request, _timeout):
            query = parse_qs(urlsplit(request.full_url).query)
            calls.append(query)
            data = {"items": [{"id": len(calls)}], "next_cursor": "opaque+/=" if len(calls) == 1 else None}
            return _Response(200, {"content-type": "application/json"}, json.dumps({"data": data}).encode())

        with Client(api_key="mock", transport=transport) as client:
            rows = list(dataset_rows(dataset_pages(client, "datasets-congress-filings-search")))
        self.assertEqual(rows, [{"id": 1}, {"id": 2}])
        self.assertEqual(calls[1]["cursor"], ["opaque+/="])
