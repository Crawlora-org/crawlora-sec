import json
import unittest

from __MODULE__ import Client, crawl_and_wait, scrape_batch, wait_for_crawl
from __MODULE__.client import _Response


class WebWorkflows(unittest.TestCase):
    def test_poll_retries_after_submission(self):
        responses = iter([(202, {"job_id": "test"}), (503, {}), (200, {"state": "running"}),
                          (200, {"state": "succeeded"})])
        calls = []

        def transport(request, timeout):
            calls.append((request.method, request.full_url, request.data, timeout))
            code, data = next(responses)
            return _Response(code, {"content-type": "application/json"}, json.dumps({"data": data}).encode())

        with Client(api_key="mock", transport=transport) as client:
            with self.assertRaises(ValueError):
                crawl_and_wait(client, {"url": "https://example.com", "limits": {"max_credits": 25}}, timeout=0)
            self.assertEqual(calls, [])
            result = crawl_and_wait(client, {"url": "https://example.com", "limits": {"max_credits": 25}}, poll_interval=0.001)
        self.assertEqual(result["state"], "succeeded")
        self.assertEqual([call[0] for call in calls], ["POST", "GET", "GET", "GET"])
        self.assertEqual(json.loads(calls[0][2])["url"], "https://example.com")

    def test_timeout_and_batch(self):
        def transport(request, _timeout):
            data = {"state": "running"} if request.method == "GET" else json.loads(request.data)
            return _Response(200, {"content-type": "application/json"}, json.dumps({"data": data}).encode())

        with Client(api_key="mock", transport=transport) as client:
            with self.assertRaisesRegex(TimeoutError, "test"):
                wait_for_crawl(client, "test", timeout=0.01, poll_interval=1)
            urls = ["https://a.example.com", "https://b.example.com", "https://c.example.com"]
            rows = list(scrape_batch(client, urls, concurrency=2))
        self.assertEqual([row["data"]["url"] for row in rows], urls)

    def test_cancel_posts_without_a_body(self):
        def transport(request, _timeout):
            self.assertTrue(request.full_url.endswith("/web/crawl/example/cancel"))
            self.assertEqual(request.method, "POST")
            self.assertIsNone(request.data)
            return _Response(200, {"content-type": "application/json"}, b'{"data":{"state":"cancelled"}}')

        with Client(api_key="mock", transport=transport) as client:
            self.assertEqual(client.request("web-crawl-cancel", {"job_id": "example"})["data"]["state"], "cancelled")
