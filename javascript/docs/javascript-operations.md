# Crawlora SEC EDGAR JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sec | `sec.companyIntelligence` | `sec-company-intelligence` | `GET /sec/company/intelligence` | `cik` (query string)<br>`ticker` (query string)<br>`enrich` (query "market" \| "news" \| "hiring")<br>`ats` (query "greenhouse" \| "lever" \| "ashby" \| "workday" \| "smartrecruiters")<br>`careers_slug` (query string)<br>`tenant` (query string)<br>`datacenter` (query string)<br>`site` (query string) | `ApiKeyAuth` | `SecCompanyIntelligenceResponse` |  |
| sec | `sec.companySearch` | `sec-company-search` | `GET /sec/company/search` | `q` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `SecCompanySearchResponse` |  |
| sec | `sec.companySubmissions` | `sec-company-submissions` | `GET /sec/company/submissions` | `cik` (query string)<br>`ticker` (query string)<br>`form` (query string)<br>`from` (query string)<br>`to` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `SecCompanySubmissionsResponse` |  |
| sec | `sec.filing` | `sec-filing` | `GET /sec/filing` | `cik` (query string)<br>`ticker` (query string)<br>`accession` (query string required) | `ApiKeyAuth` | `SecFilingResponse` |  |
| sec | `sec.filingSections` | `sec-filing-sections` | `GET /sec/filing/sections` | `cik` (query string)<br>`ticker` (query string)<br>`accession` (query string required)<br>`items` (query string)<br>`max_chars` (query number) | `ApiKeyAuth` | `SecFilingSectionsResponse` |  |
| sec | `sec.financials` | `sec-financials` | `GET /sec/financials` | `cik` (query string)<br>`ticker` (query string)<br>`statement` (query "income" \| "balance" \| "cash_flow")<br>`period` (query "annual" \| "quarterly")<br>`limit` (query number) | `ApiKeyAuth` | `SecFinancialsResponse` |  |
| sec | `sec.frames` | `sec-frames` | `GET /sec/frames` | `concept` (query string required)<br>`period` (query string required)<br>`unit` (query string)<br>`taxonomy` (query "dei" \| "ifrs-full" \| "srt" \| "us-gaap")<br>`limit` (query number) | `ApiKeyAuth` | `SecFramesResponse` |  |
| sec | `sec.fullTextSearch` | `sec-full-text-search` | `GET /sec/full-text-search` | `q` (query string required)<br>`forms` (query string)<br>`from` (query string)<br>`to` (query string)<br>`page` (query number) | `ApiKeyAuth` | `SecFullTextSearchResponse` |  |
| sec | `sec.insider` | `sec-insider` | `GET /sec/insider` | `cik` (query string)<br>`ticker` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `SecInsiderResponse` |  |
| sec | `sec.institutionalHoldings` | `sec-institutional-holdings` | `GET /sec/institutional-holdings` | `cik` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `SecInstitutionalHoldingsResponse` |  |
