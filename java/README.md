# Crawlora SEC EDGAR API client for Java

The official Java client for Crawlora's hosted SEC EDGAR API. It exposes 10 endpoints covering public filings, company submissions, financial statements, insider transactions, and institutional holdings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-sec</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-console) to get an API key.

```java
import net.crawlora.sec.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.companySearch(Map.ofEntries(Map.entry("q", "Apple"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SEC EDGAR API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-sec/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-sec)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=sec-java-api-docs)
