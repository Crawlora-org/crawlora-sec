# SEC EDGAR clients for Crawlora

Official Crawlora client packages for the hosted SEC EDGAR API. Access 10 API endpoints covering public filings, company submissions, financial statements, insider transactions, and institutional holdings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape SEC EDGAR locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by SEC EDGAR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/sec`](javascript/README.md)
- Python: [`crawlora-sec`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-sec`](go.mod)
- Ruby: [`crawlora-sec`](ruby/README.md)
- Java: [`net.crawlora:crawlora-sec:0.1.0`](java/README.md)
- PHP: [`crawlora/sec`](php/README.md)
- Rust: [`crawlora-sec`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public SEC EDGAR API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/sec/company/intelligence` | `sec-company-intelligence` | Company 360 overview from SEC data |
| `GET` | `/sec/company/search` | `sec-company-search` | Resolve a ticker or company name to EDGAR companies |
| `GET` | `/sec/company/submissions` | `sec-company-submissions` | List a company's EDGAR filings |
| `GET` | `/sec/filing` | `sec-filing` | Get a single filing by accession number |
| `GET` | `/sec/filing/sections` | `sec-filing-sections` | Extract 10-K/10-Q/8-K item sections |
| `GET` | `/sec/financials` | `sec-financials` | Normalized income statement, balance sheet, or cash flow |
| `GET` | `/sec/frames` | `sec-frames` | Cross-company values for one XBRL concept and period |
| `GET` | `/sec/full-text-search` | `sec-full-text-search` | Full-text search across EDGAR filings |
| `GET` | `/sec/insider` | `sec-insider` | Insider transactions (Forms 3/4/5) |
| `GET` | `/sec/institutional-holdings` | `sec-institutional-holdings` | Institutional holdings (13F-HR) |

## License

MIT. See [LICENSE](LICENSE).
