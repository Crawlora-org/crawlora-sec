"""Stream dataset searches and serialize their records."""

import csv
import io
import json
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from typing import Any, TypedDict

from .platform import DatasetsClient

_SEARCHES = __DATASET_METADATA__
Row = dict[str, Any]
Identity = str | int


class DatasetCheckpoint(TypedDict):
    operation: str
    query: dict[str, Any]
    position: int | str | None


class DatasetPage(TypedDict):
    rows: list[Row]
    checkpoint: DatasetCheckpoint
    truncated: bool


def dataset_pages(
    client: DatasetsClient,
    operation: str,
    query: Mapping[str, Any] | None = None,
    *,
    page_size: int = 100,
    checkpoint: DatasetCheckpoint | None = None,
    since: tuple[str, str] | None = None,
    key: str | Callable[[Row], Identity] | None = None,
    seen_ids: Iterable[Identity] = (),
) -> Iterator[DatasetPage]:
    """Yield one page at a time. Save its checkpoint after storing its rows."""
    meta = _SEARCHES.get(operation)
    if meta is None:
        raise ValueError(f"Unsupported dataset search operation: {operation}")
    if type(page_size) is not int or not 1 <= page_size <= 100:
        raise ValueError("page_size must be an integer from 1 to 100")
    params = dict(query or {})
    if since is not None:
        field, value = since
        if not field.endswith(("_after", "_since")) or not value or field in params:
            raise ValueError("since requires an unused documented lower-bound filter and value")
        params[field] = value
    invalid = set(params) - (set(meta["query"]) - {"page", "page_size", "cursor", "pagination"})
    if invalid:
        raise ValueError(f"Invalid dataset filters: {sorted(invalid)}")
    params["page_size"] = page_size
    if "pagination" in meta["query"]:
        params["pagination"] = "cursor"
    cursor = meta["cursor"]
    position: int | str | None = "" if cursor else 1
    if checkpoint is not None:
        if checkpoint["operation"] != operation or checkpoint["query"] != params:
            raise ValueError("Checkpoint requires the original operation and query")
        position = checkpoint["position"]
        if position is not None and not (
            isinstance(position, str) if cursor else type(position) is int and position >= 1
        ):
            raise ValueError("Invalid checkpoint position")

    seen = set(seen_ids) if key is not None else set()
    requested = set()
    while position is not None:
        query_page = params.copy()
        if cursor:
            if position:
                query_page["cursor"] = position
        else:
            query_page["page"] = position
        requested.add(position)
        data = client.request(operation, query_page)["data"]
        items = data[meta["rows"]]
        if not isinstance(items, list) or any(not isinstance(row, dict) for row in items):
            raise ValueError("Expected a dataset response containing a list of records")
        truncated = False
        if cursor:
            next_position = data.get("next_cursor") or None
            if (next_position is not None and (not isinstance(next_position, str) or next_position in requested)
                    or data.get("has_more") and next_position is None):
                raise ValueError("Dataset returned an invalid continuation cursor")
        else:
            assert isinstance(position, int)
            count = data["page_size"]
            more = bool(items) and ((position - 1) * count + len(items)) < data["total"]
            truncated = bool(more and meta["window"] and (position + 1) * count > meta["window"])
            next_position = position + 1 if more and not truncated else None

        rows = []
        for row in items:
            if key is not None:
                identity = key(row) if callable(key) else row.get(key)
                if type(identity) not in (str, int) or identity == "":
                    raise ValueError("Dataset deduplication requires a string or integer ID for every row")
                if identity in seen:
                    continue
                seen.add(identity)
            rows.append(row)
        yield {"rows": rows, "truncated": truncated, "checkpoint": {
            "operation": operation, "query": params.copy(), "position": next_position,
        }}
        position = next_position


def dataset_rows(pages: Iterable[DatasetPage]) -> Iterator[Row]:
    """Flatten a stream of pages. Raise if the search hits its offset limit."""
    for page in pages:
        yield from page["rows"]
        if page["truncated"]:
            raise ValueError("Dataset search hit its offset window. Narrow the filters and rerun.")


def dataset_jsonl(rows: Iterable[Row]) -> Iterator[str]:
    """Yield one serialized record plus a newline per row."""
    for row in rows:
        yield json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n"


def dataset_csv(rows: Iterable[Row], columns: Sequence[str], *, header: bool = True) -> Iterator[str]:
    """Yield the optional header and one serialized CSV record per row."""
    if not columns:
        raise ValueError("CSV requires explicit column names")
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer)

    def serialize(values):
        buffer.seek(0)
        buffer.truncate()
        writer.writerow(values)
        return buffer.getvalue()

    if header:
        yield serialize(columns)
    for row in rows:
        values = (row.get(column) for column in columns)
        yield serialize(json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value
                        for value in values)


def dataset_dataframe(rows: Iterable[Row]) -> Any:
    """Collect records as a DataFrame. Install pandas separately."""
    import pandas

    return pandas.DataFrame.from_records(list(rows))
