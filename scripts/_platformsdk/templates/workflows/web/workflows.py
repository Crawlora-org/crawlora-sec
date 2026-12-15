"""Bounded workflows for Crawlora's web API."""

from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from math import isfinite
import time
from typing import Any, Iterable, Iterator, Mapping
from uuid import uuid4

from .client import CrawloraError
from .platform import WebClient

_TERMINAL = {"succeeded", "failed", "cancelled"}


def _retry_delay(error: CrawloraError, interval: float) -> float:
    value = next((v for k, v in error.headers.items() if k.lower() == "retry-after"), None)
    if value is None:
        return interval
    try:
        delay = float(value)
    except ValueError:
        try:
            delay = parsedate_to_datetime(value).timestamp() - time.time()
        except (TypeError, ValueError, OverflowError):
            return interval
    return max(interval, delay) if isfinite(delay) else interval


def _validate_wait(timeout: float, poll_interval: float, max_retries: int) -> None:
    if not all(isfinite(n) and n > 0 for n in (timeout, poll_interval)):
        raise ValueError("timeout and poll_interval must be finite and positive")
    if not isinstance(max_retries, int) or max_retries < 0:
        raise ValueError("max_retries must be a nonnegative integer")


def wait_for_crawl(client: WebClient, job_id: str, *, timeout: float = 600,
                   poll_interval: float = 1, max_retries: int = 3) -> dict[str, Any]:
    """Return terminal job status. Timeout and interval are in seconds."""
    _validate_wait(timeout, poll_interval, max_retries)
    deadline = time.monotonic() + timeout
    failures = 0
    while (remaining := deadline - time.monotonic()) > 0:
        delay = poll_interval
        try:
            status = client.request("web-crawl-status", {"job_id": job_id},
                                    timeout=remaining, retries=0)["data"]
        except CrawloraError as error:
            if error.status not in {0, 408, 429, 500, 502, 503, 504} or failures >= max_retries:
                raise
            failures += 1
            delay = _retry_delay(error, poll_interval)
        else:
            if time.monotonic() >= deadline:
                break
            if status["state"] in _TERMINAL:
                return status
            if status["state"] not in {"queued", "running", "cancelling"}:
                raise ValueError(f"Unknown crawl job state: {status['state']}")
            failures = 0
        time.sleep(max(0, min(delay, deadline - time.monotonic())))
    raise TimeoutError(f"Timed out waiting for crawl {job_id}")


def crawl_and_wait(client: WebClient, request: Mapping[str, Any], *, timeout: float = 600,
                   poll_interval: float = 1, max_retries: int = 3) -> dict[str, Any]:
    """Submit one crawl and wait for its terminal status."""
    _validate_wait(timeout, poll_interval, max_retries)
    body = {"idempotency_key": uuid4().hex, **request}
    submission = client.request("web-crawl", {"request": body}, retries=0)["data"]
    return wait_for_crawl(client, submission["job_id"], timeout=timeout,
                          poll_interval=poll_interval, max_retries=max_retries)


def scrape_batch(client: WebClient, urls: Iterable[str], *, concurrency: int = 4,
                 options: Mapping[str, Any] | None = None) -> Iterator[dict[str, Any]]:
    """Yield successes or errors in input order with at most concurrency in flight."""
    from itertools import islice

    if not isinstance(concurrency, int) or not 1 <= concurrency <= 32:
        raise ValueError("concurrency must be an integer from 1 to 32")

    def scrape(url: str) -> dict[str, Any]:
        try:
            envelope = client.request("web-scrape", {"scrapeOption": {**(options or {}), "url": url}})
            return {"url": url, "data": envelope["data"]}
        except CrawloraError as error:
            return {"url": url, "error": error}

    source = iter(urls)
    with ThreadPoolExecutor(max_workers=concurrency) as workers:
        while chunk := list(islice(source, concurrency)):
            yield from workers.map(scrape, chunk)
