# crawlora-sec — SEC EDGAR API client for Python

Python client for Crawlora's hosted SEC EDGAR API. It exposes 10 API endpoints covering public filings, company submissions, financial statements, insider transactions, and institutional holdings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-homepage); the package does not run a browser or scrape
SEC EDGAR locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
SEC EDGAR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-pricing)

## Install

```sh
python -m pip install crawlora-sec
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_sec import SecClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SecClient(api_key=api_key) as client:
    result_1 = client.company_search(q='Apple', limit=3)
    print(result_1)
    result_2 = client.company_submissions(ticker='AAPL', limit=3)
    print(result_2)
```

The package also exports `Client` as an alias for `SecClient`. Operation
methods are available directly in snake_case and through the `sec`
group. The async package client is `AsyncSecClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-sec/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_sec import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.company_search(q='Apple', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-sec/blob/main/examples/python.py) for a complete usage example.

## Supported SEC EDGAR API endpoints

This package exposes every route below through direct snake_case methods and the `sec` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
