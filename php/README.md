# Crawlora SEC EDGAR API client for PHP (`crawlora/sec`)

This PHP package calls Crawlora's hosted SEC EDGAR API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering public filings, company submissions, financial statements, insider transactions, and institutional holdings. It does not call or scrape SEC EDGAR directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-pricing)

## Install

```sh
composer require crawlora/sec
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Sec\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("sec-company-search", ['q' => 'Apple', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported SEC EDGAR API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-sec). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md).
