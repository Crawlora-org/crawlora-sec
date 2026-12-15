# SEC EDGAR API endpoint reference and client usage

This reference lists all 10 public SEC EDGAR API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/sec`, `crawlora-sec`, and `crawlora-sec` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape SEC EDGAR locally; Crawlora is independent from and not endorsed by SEC EDGAR or its owners.

The package tracks the public API contract revision `sha256:ae2c312ad8f3e092a5de2de5f3582746d338c8ef9205860159b4bf2d1d8ccc94` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `sec`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `companyIntelligence` | `company_intelligence` | `sec.company_intelligence` | `GET /sec/company/intelligence` | `cik` (query, optional), `ticker` (query, optional), `enrich` (query, optional; values: `market`, `news`, `hiring`), `ats` (query, optional; values: `greenhouse`, `lever`, `ashby`, `workday`, `smartrecruiters`), `careers_slug` (query, optional), `tenant` (query, optional), `datacenter` (query, optional), `site` (query, optional) | Company 360 overview from SEC data |
| `companySearch` | `company_search` | `sec.company_search` | `GET /sec/company/search` | `q` (query, required), `limit` (query, optional) | Resolve a ticker or company name to EDGAR companies |
| `companySubmissions` | `company_submissions` | `sec.company_submissions` | `GET /sec/company/submissions` | `cik` (query, optional), `ticker` (query, optional), `form` (query, optional), `from` (query, optional), `to` (query, optional), `limit` (query, optional) | List a company's EDGAR filings |
| `filing` | `filing` | `sec.filing` | `GET /sec/filing` | `cik` (query, optional), `ticker` (query, optional), `accession` (query, required) | Get a single filing by accession number |
| `filingSections` | `filing_sections` | `sec.filing_sections` | `GET /sec/filing/sections` | `cik` (query, optional), `ticker` (query, optional), `accession` (query, required), `items` (query, optional), `max_chars` (query, optional) | Extract 10-K/10-Q/8-K item sections |
| `financials` | `financials` | `sec.financials` | `GET /sec/financials` | `cik` (query, optional), `ticker` (query, optional), `statement` (query, optional; values: `income`, `balance`, `cash_flow`), `period` (query, optional; values: `annual`, `quarterly`), `limit` (query, optional) | Normalized income statement, balance sheet, or cash flow |
| `frames` | `frames` | `sec.frames` | `GET /sec/frames` | `concept` (query, required), `period` (query, required), `unit` (query, optional), `taxonomy` (query, optional; values: `dei`, `ifrs-full`, `srt`, `us-gaap`), `limit` (query, optional) | Cross-company values for one XBRL concept and period |
| `fullTextSearch` | `full_text_search` | `sec.full_text_search` | `GET /sec/full-text-search` | `q` (query, required), `forms` (query, optional), `from` (query, optional), `to` (query, optional), `page` (query, optional) | Full-text search across EDGAR filings |
| `insider` | `insider` | `sec.insider` | `GET /sec/insider` | `cik` (query, optional), `ticker` (query, optional), `limit` (query, optional) | Insider transactions (Forms 3/4/5) |
| `institutionalHoldings` | `institutional_holdings` | `sec.institutional_holdings` | `GET /sec/institutional-holdings` | `cik` (query, required), `limit` (query, optional) | Institutional holdings (13F-HR) |

## Client forms

- JavaScript: import `SecClient` (also exported as `Client`) from `@crawlora-org/sec`; use `new SecClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SecClient` (also exported as `Client`) from `crawlora_sec`; use `with SecClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSecClient`, used with `async with` and `await`.
- Rust: add `crawlora-sec` with Cargo; import `Client` and the generated operation parameter struct, then call `client.sec.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-sec/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
