# Crawlora SEC EDGAR API client for Ruby (`crawlora-sec`)

This Ruby gem calls Crawlora's hosted SEC EDGAR API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering public filings, company submissions, financial statements, insider transactions, and institutional holdings; it does not call or scrape SEC EDGAR directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-pricing)

## Install

```ruby
gem "crawlora-sec"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/sec"

client = Crawlora::Sec::Client.new
result = client.request("sec-company-search", JSON.parse("{\"q\": \"Apple\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Sec::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported SEC EDGAR API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-sec) for account setup, the API operation reference, and release history.
