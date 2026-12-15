const searches = __DATASET_METADATA__;

export async function* datasetPages(client, operation, query = {}, {
  pageSize = 100, checkpoint, since, key, seenIds = [], signal,
} = {}) {
  const meta = Object.hasOwn(searches, operation) && searches[operation];
  if (!meta) throw new RangeError(`Unsupported dataset search operation: ${operation}`);
  if (!Number.isInteger(pageSize) || pageSize < 1 || pageSize > 100) {
    throw new RangeError("pageSize must be an integer from 1 to 100");
  }
  const params = { ...query };
  if (since) {
    const [field, value] = since;
    if (!/_(after|since)$/.test(field) || !value || Object.hasOwn(params, field)) {
      throw new RangeError("since requires an unused documented lower-bound filter and value");
    }
    params[field] = value;
  }
  for (const field of Object.keys(params)) {
    if (!meta.query.includes(field) || ["page", "page_size", "cursor", "pagination"].includes(field)) {
      throw new RangeError(`Invalid dataset filter: ${field}`);
    }
  }
  params.page_size = pageSize;
  if (meta.query.includes("pagination")) params.pagination = "cursor";
  let position = meta.cursor ? "" : 1;
  if (checkpoint) {
    const canonical = value => JSON.stringify(Object.entries(value).sort(([left], [right]) => left.localeCompare(right)));
    if (checkpoint.operation !== operation || canonical(checkpoint.query) !== canonical(params)) {
      throw new RangeError("Checkpoint requires the original operation and query");
    }
    position = checkpoint.position;
    if (position !== null && !(meta.cursor ? typeof position === "string" : Number.isInteger(position) && position >= 1)) {
      throw new RangeError("Invalid checkpoint position");
    }
  }

  const seen = new Set(key === undefined ? [] : seenIds);
  const requested = new Set();
  while (position !== null) {
    signal?.throwIfAborted();
    const request = { ...params };
    if (!meta.cursor) request.page = position;
    else if (position) request.cursor = position;
    requested.add(position);
    const { data } = await client.request(operation, request, { signal });
    const items = data[meta.rows];
    if (!Array.isArray(items) || items.some(row => !row || typeof row !== "object" || Array.isArray(row))) {
      throw new TypeError("Expected a dataset response containing a list of records");
    }
    let truncated = false;
    if (meta.cursor) {
      position = data.next_cursor || null;
      if ((position !== null && (typeof position !== "string" || requested.has(position))) ||
          (data.has_more && position === null)) {
        throw new Error("Dataset returned an invalid continuation cursor");
      }
    } else {
      const count = data.page_size;
      const more = items.length > 0 && ((position - 1) * count + items.length) < data.total;
      truncated = Boolean(more && meta.window && (position + 1) * count > meta.window);
      position = more && !truncated ? position + 1 : null;
    }

    const rows = items.filter(row => {
      if (key === undefined) return true;
      const id = typeof key === "function" ? key(row) : Object.hasOwn(row, key) ? row[key] : undefined;
      if (!(typeof id === "string" && id.length > 0) && !Number.isSafeInteger(id)) {
        throw new TypeError("Dataset deduplication requires a string or safe integer ID for every row");
      }
      if (seen.has(id)) return false;
      seen.add(id);
      return true;
    });
    yield { rows, truncated, checkpoint: { operation, query: { ...params }, position } };
  }
}

export async function* datasetRows(pages) {
  for await (const page of pages) {
    yield* page.rows;
    if (page.truncated) throw new Error("Dataset search hit its offset window. Narrow the filters and rerun.");
  }
}

export async function* datasetJsonl(rows) {
  for await (const row of rows) yield JSON.stringify(row) + "\n";
}

export async function* datasetCsv(rows, columns, { header = true } = {}) {
  if (!columns.length) throw new RangeError("CSV requires explicit column names");
  const cell = value => {
    const text = value == null ? "" : typeof value === "object" ? JSON.stringify(value) : String(value);
    return /[,"\r\n]/.test(text) ? '"' + text.replaceAll('"', '""') + '"' : text;
  };
  const line = values => values.map(cell).join(",") + "\r\n";
  if (header) yield line(columns);
  for await (const row of rows) yield line(columns.map(column => Object.hasOwn(row, column) ? row[column] : undefined));
}
