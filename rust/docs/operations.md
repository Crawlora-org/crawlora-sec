# Crawlora SEC EDGAR Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sec | `sec.company_intelligence` | `sec-company-intelligence` | `GET /sec/company/intelligence` | `cik` (query String)<br>`ticker` (query String)<br>`enrich` (query String enum{market, news, hiring})<br>`ats` (query String enum{greenhouse, lever, ashby, workday, smartrecruiters})<br>`careers_slug` (query String)<br>`tenant` (query String)<br>`datacenter` (query String)<br>`site` (query String) | `ApiKeyAuth` | `SecCompanyIntelligenceResponse` |  |
| sec | `sec.company_search` | `sec-company-search` | `GET /sec/company/search` | `q` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `SecCompanySearchResponse` |  |
| sec | `sec.company_submissions` | `sec-company-submissions` | `GET /sec/company/submissions` | `cik` (query String)<br>`ticker` (query String)<br>`form` (query String)<br>`from` (query String)<br>`to` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `SecCompanySubmissionsResponse` |  |
| sec | `sec.filing` | `sec-filing` | `GET /sec/filing` | `cik` (query String)<br>`ticker` (query String)<br>`accession` (query String required) | `ApiKeyAuth` | `SecFilingResponse` |  |
| sec | `sec.filing_sections` | `sec-filing-sections` | `GET /sec/filing/sections` | `cik` (query String)<br>`ticker` (query String)<br>`accession` (query String required)<br>`items` (query String)<br>`max_chars` (query i64) | `ApiKeyAuth` | `SecFilingSectionsResponse` |  |
| sec | `sec.financials` | `sec-financials` | `GET /sec/financials` | `cik` (query String)<br>`ticker` (query String)<br>`statement` (query String enum{income, balance, cash_flow})<br>`period` (query String enum{annual, quarterly})<br>`limit` (query i64) | `ApiKeyAuth` | `SecFinancialsResponse` |  |
| sec | `sec.frames` | `sec-frames` | `GET /sec/frames` | `concept` (query String required)<br>`period` (query String required)<br>`unit` (query String)<br>`taxonomy` (query String enum{dei, ifrs-full, srt, us-gaap})<br>`limit` (query i64) | `ApiKeyAuth` | `SecFramesResponse` |  |
| sec | `sec.full_text_search` | `sec-full-text-search` | `GET /sec/full-text-search` | `q` (query String required)<br>`forms` (query String)<br>`from` (query String)<br>`to` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `SecFullTextSearchResponse` |  |
| sec | `sec.insider` | `sec-insider` | `GET /sec/insider` | `cik` (query String)<br>`ticker` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `SecInsiderResponse` |  |
| sec | `sec.institutional_holdings` | `sec-institutional-holdings` | `GET /sec/institutional-holdings` | `cik` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `SecInstitutionalHoldingsResponse` |  |
