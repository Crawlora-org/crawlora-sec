from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSecHoldingsResponseDoc = TypedDict('ModelSecHoldingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecHoldingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecHoldingsResponse = TypedDict('ModelSecHoldingsResponse', {
    'accession_number': NotRequired[str],
    'cik': NotRequired[int],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'filing_date': NotRequired[str],
    'holdings': NotRequired[list[ModelSecHolding]],
    'manager_name': NotRequired[str],
    'report_date': NotRequired[str],
    'source_url': NotRequired[str],
    'total_holdings': NotRequired[int],
    'total_value': NotRequired[float],
}, total=False)

ModelSecHolding = TypedDict('ModelSecHolding', {
    'cusip': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'investment_discretion': NotRequired[str],
    'issuer': NotRequired[str],
    'put_call': NotRequired[str],
    'share_type': NotRequired[str],
    'shares': NotRequired[float],
    'title_of_class': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelSecInsiderResponseDoc = TypedDict('ModelSecInsiderResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecInsiderResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecInsiderResponse = TypedDict('ModelSecInsiderResponse', {
    'cik': NotRequired[int],
    'count': NotRequired[int],
    'filing_extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'ticker': NotRequired[str],
    'transactions': NotRequired[list[ModelSecInsiderTransaction]],
}, total=False)

ModelSecInsiderTransaction = TypedDict('ModelSecInsiderTransaction', {
    'accession_number': NotRequired[str],
    'acquired_or_disposed': NotRequired[str],
    'code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'filing_date': NotRequired[str],
    'filing_url': NotRequired[str],
    'form': NotRequired[str],
    'is_director': NotRequired[bool],
    'is_officer': NotRequired[bool],
    'is_ten_percent_owner': NotRequired[bool],
    'owner_name': NotRequired[str],
    'owner_title': NotRequired[str],
    'price_per_share': NotRequired[float],
    'security_title': NotRequired[str],
    'shares': NotRequired[float],
    'shares_owned_after': NotRequired[float],
    'transaction_date': NotRequired[str],
}, total=False)

ModelSecFullTextResponseDoc = TypedDict('ModelSecFullTextResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecFullTextSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecFullTextSearchResponse = TypedDict('ModelSecFullTextSearchResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'hits': NotRequired[list[ModelSecFullTextHit]],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSecFullTextHit = TypedDict('ModelSecFullTextHit', {
    'accession_number': NotRequired[str],
    'cik': NotRequired[int],
    'company_names': NotRequired[list[str]],
    'document_url': NotRequired[str],
    'filed_at': NotRequired[str],
    'form': NotRequired[str],
}, total=False)

ModelSecFramesResponseDoc = TypedDict('ModelSecFramesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecFramesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecFramesResponse = TypedDict('ModelSecFramesResponse', {
    'concept': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'facts': NotRequired[list[ModelSecFrameFact]],
    'period': NotRequired[str],
    'source_url': NotRequired[str],
    'taxonomy': NotRequired[str],
    'total': NotRequired[int],
    'unit': NotRequired[str],
}, total=False)

ModelSecFrameFact = TypedDict('ModelSecFrameFact', {
    'accession_number': NotRequired[str],
    'cik': NotRequired[int],
    'end': NotRequired[str],
    'entity_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'form': NotRequired[str],
    'start': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelSecFinancialsResponseDoc = TypedDict('ModelSecFinancialsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecFinancialsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecFinancialsResponse = TypedDict('ModelSecFinancialsResponse', {
    'cik': NotRequired[int],
    'concepts': NotRequired[dict[str, ModelSecFinancialConcept]],
    'extras': NotRequired[dict[str, Any]],
    'line_order': NotRequired[list[str]],
    'name': NotRequired[str],
    'period': NotRequired[str],
    'periods': NotRequired[list[ModelSecFinancialPeriod]],
    'source_url': NotRequired[str],
    'statement': NotRequired[str],
    'ticker': NotRequired[str],
}, total=False)

ModelSecFinancialPeriod = TypedDict('ModelSecFinancialPeriod', {
    'currency': NotRequired[str],
    'end_date': NotRequired[str],
    'fiscal_period': NotRequired[str],
    'fiscal_year': NotRequired[int],
    'form': NotRequired[str],
    'lines': NotRequired[dict[str, float]],
    'ratios': NotRequired[dict[str, float]],
    'sources': NotRequired[dict[str, ModelSecFinancialSource]],
}, total=False)

ModelSecFinancialSource = TypedDict('ModelSecFinancialSource', {
    'accession_number': NotRequired[str],
    'concept': NotRequired[str],
    'end': NotRequired[str],
    'filed': NotRequired[str],
    'form': NotRequired[str],
    'frame': NotRequired[str],
    'start': NotRequired[str],
    'taxonomy': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelSecFinancialConcept = TypedDict('ModelSecFinancialConcept', {
    'concept': NotRequired[str],
    'description': NotRequired[str],
    'label': NotRequired[str],
    'taxonomy': NotRequired[str],
}, total=False)

ModelSecFilingSectionsResponseDoc = TypedDict('ModelSecFilingSectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecFilingSectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecFilingSectionsResponse = TypedDict('ModelSecFilingSectionsResponse', {
    'accession_number': NotRequired[str],
    'cik': NotRequired[int],
    'count': NotRequired[int],
    'document_url': NotRequired[str],
    'form': NotRequired[str],
    'sections': NotRequired[list[ModelSecFilingSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelSecFilingSection = TypedDict('ModelSecFilingSection', {
    'char_count': NotRequired[int],
    'item': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
    'truncated': NotRequired[bool],
}, total=False)

ModelSecFilingResponseDoc = TypedDict('ModelSecFilingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecFilingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecFilingResponse = TypedDict('ModelSecFilingResponse', {
    'accession_number': NotRequired[str],
    'cik': NotRequired[int],
    'cik_padded': NotRequired[str],
    'description': NotRequired[str],
    'documents': NotRequired[list[ModelSecFilingDocument]],
    'extras': NotRequired[dict[str, Any]],
    'filing_date': NotRequired[str],
    'filing_index_url': NotRequired[str],
    'form': NotRequired[str],
    'is_xbrl': NotRequired[bool],
    'items': NotRequired[str],
    'name': NotRequired[str],
    'primary_doc_url': NotRequired[str],
    'primary_document': NotRequired[str],
    'report_date': NotRequired[str],
    'size': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelSecFilingDocument = TypedDict('ModelSecFilingDocument', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSecSubmissionsResponseDoc = TypedDict('ModelSecSubmissionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecSubmissionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecSubmissionsResponse = TypedDict('ModelSecSubmissionsResponse', {
    'category': NotRequired[str],
    'cik': NotRequired[int],
    'cik_padded': NotRequired[str],
    'count': NotRequired[int],
    'entity_type': NotRequired[str],
    'exchanges': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'filings': NotRequired[list[ModelSecFiling]],
    'fiscal_year_end': NotRequired[str],
    'former_names': NotRequired[list[str]],
    'name': NotRequired[str],
    'sic': NotRequired[str],
    'sic_description': NotRequired[str],
    'source_url': NotRequired[str],
    'state_of_incorporation': NotRequired[str],
    'tickers': NotRequired[list[str]],
}, total=False)

ModelSecFiling = TypedDict('ModelSecFiling', {
    'accession_number': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'filing_date': NotRequired[str],
    'filing_index_url': NotRequired[str],
    'form': NotRequired[str],
    'is_xbrl': NotRequired[bool],
    'items': NotRequired[str],
    'primary_doc_url': NotRequired[str],
    'primary_document': NotRequired[str],
    'report_date': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

ModelSecCompanySearchResponseDoc = TypedDict('ModelSecCompanySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecCompanySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecCompanySearchResponse = TypedDict('ModelSecCompanySearchResponse', {
    'count': NotRequired[int],
    'matches': NotRequired[list[ModelSecCompanyMatch]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelSecCompanyMatch = TypedDict('ModelSecCompanyMatch', {
    'cik': NotRequired[int],
    'cik_padded': NotRequired[str],
    'name': NotRequired[str],
    'ticker': NotRequired[str],
}, total=False)

ModelSecIntelligenceResponseDoc = TypedDict('ModelSecIntelligenceResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSecCompanyIntelligenceResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSecCompanyIntelligenceResponse = TypedDict('ModelSecCompanyIntelligenceResponse', {
    'degraded': NotRequired[list[str]],
    'financial_snapshot': NotRequired[dict[str, float]],
    'hiring': NotRequired[ModelSecHiringBlock],
    'latest_8k': NotRequired[ModelSecFiling],
    'latest_annual_10k': NotRequired[ModelSecFiling],
    'latest_quarterly_10q': NotRequired[ModelSecFiling],
    'market': NotRequired[ModelSecMarketBlock],
    'news': NotRequired[list[ModelSecNewsItem]],
    'profile': NotRequired[ModelSecCompanyProfile],
    'recent_events': NotRequired[list[ModelSecEventFiling]],
    'snapshot_fiscal_year': NotRequired[int],
    'snapshot_period_end': NotRequired[str],
    'source_urls': NotRequired[list[str]],
}, total=False)

ModelSecEventFiling = TypedDict('ModelSecEventFiling', {
    'accession_number': NotRequired[str],
    'filing_date': NotRequired[str],
    'items': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSecCompanyProfile = TypedDict('ModelSecCompanyProfile', {
    'cik': NotRequired[int],
    'name': NotRequired[str],
    'sic': NotRequired[str],
    'sic_description': NotRequired[str],
    'ticker': NotRequired[str],
    'tickers': NotRequired[list[str]],
}, total=False)

ModelSecNewsItem = TypedDict('ModelSecNewsItem', {
    'published_at': NotRequired[str],
    'publisher': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSecMarketBlock = TypedDict('ModelSecMarketBlock', {
    'change_percent': NotRequired[float],
    'currency': NotRequired[str],
    'day_high': NotRequired[float],
    'day_low': NotRequired[float],
    'market_cap': NotRequired[float],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'symbol': NotRequired[str],
}, total=False)

ModelSecHiringBlock = TypedDict('ModelSecHiringBlock', {
    'new_last_30d': NotRequired[int],
    'provider': NotRequired[str],
    'remote_pct': NotRequired[float],
    'source_url': NotRequired[str],
    'top_departments': NotRequired[list[ModelSecNameCount]],
    'total_open_roles': NotRequired[int],
}, total=False)

ModelSecNameCount = TypedDict('ModelSecNameCount', {
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

SecCompanyIntelligenceResponse = ModelSecIntelligenceResponseDoc
SecCompanyIntelligenceParams = TypedDict('SecCompanyIntelligenceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'enrich': NotRequired[Literal['market', 'news', 'hiring']],
    'ats': NotRequired[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters']],
    'careers_slug': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
}, total=False)

SecCompanySearchResponse = ModelSecCompanySearchResponseDoc
SecCompanySearchParams = TypedDict('SecCompanySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySubmissionsResponse = ModelSecSubmissionsResponseDoc
SecCompanySubmissionsParams = TypedDict('SecCompanySubmissionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'form': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecFilingResponse = ModelSecFilingResponseDoc
SecFilingParams = TypedDict('SecFilingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
}, total=False)

SecFilingSectionsResponse = ModelSecFilingSectionsResponseDoc
SecFilingSectionsParams = TypedDict('SecFilingSectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
    'items': NotRequired[str],
    'max_chars': NotRequired[int],
}, total=False)

SecFinancialsResponse = ModelSecFinancialsResponseDoc
SecFinancialsParams = TypedDict('SecFinancialsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'statement': NotRequired[Literal['income', 'balance', 'cash_flow']],
    'period': NotRequired[Literal['annual', 'quarterly']],
    'limit': NotRequired[int],
}, total=False)

SecFramesResponse = ModelSecFramesResponseDoc
SecFramesParams = TypedDict('SecFramesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'concept': Required[str],
    'period': Required[str],
    'unit': NotRequired[str],
    'taxonomy': NotRequired[Literal['dei', 'ifrs-full', 'srt', 'us-gaap']],
    'limit': NotRequired[int],
}, total=False)

SecFullTextSearchResponse = ModelSecFullTextResponseDoc
SecFullTextSearchParams = TypedDict('SecFullTextSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'forms': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SecInsiderResponse = ModelSecInsiderResponseDoc
SecInsiderParams = TypedDict('SecInsiderParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecInstitutionalHoldingsResponse = ModelSecHoldingsResponseDoc
SecInstitutionalHoldingsParams = TypedDict('SecInstitutionalHoldingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cik': Required[str],
    'limit': NotRequired[int],
}, total=False)

class SecGroup:
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceStreamParams]) -> BinaryIO: ...
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceTextResponseParams]) -> str: ...
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceDefaultParams]) -> SecCompanyIntelligenceResponse: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchDefaultParams]) -> SecCompanySearchResponse: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsStreamParams]) -> BinaryIO: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsTextResponseParams]) -> str: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsDefaultParams]) -> SecCompanySubmissionsResponse: ...
    @overload
    def filing(self, **params: Unpack[SecFilingStreamParams]) -> BinaryIO: ...
    @overload
    def filing(self, **params: Unpack[SecFilingTextResponseParams]) -> str: ...
    @overload
    def filing(self, **params: Unpack[SecFilingDefaultParams]) -> SecFilingResponse: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsTextResponseParams]) -> str: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsDefaultParams]) -> SecFilingSectionsResponse: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsTextResponseParams]) -> str: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsDefaultParams]) -> SecFinancialsResponse: ...
    @overload
    def frames(self, **params: Unpack[SecFramesStreamParams]) -> BinaryIO: ...
    @overload
    def frames(self, **params: Unpack[SecFramesTextResponseParams]) -> str: ...
    @overload
    def frames(self, **params: Unpack[SecFramesDefaultParams]) -> SecFramesResponse: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchStreamParams]) -> BinaryIO: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchTextResponseParams]) -> str: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchDefaultParams]) -> SecFullTextSearchResponse: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderStreamParams]) -> BinaryIO: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderTextResponseParams]) -> str: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderDefaultParams]) -> SecInsiderResponse: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsStreamParams]) -> BinaryIO: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsTextResponseParams]) -> str: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsDefaultParams]) -> SecInstitutionalHoldingsResponse: ...

OperationId = Literal[
    'sec-company-intelligence',
    'sec-company-search',
    'sec-company-submissions',
    'sec-filing',
    'sec-filing-sections',
    'sec-financials',
    'sec-frames',
    'sec-full-text-search',
    'sec-insider',
    'sec-institutional-holdings',
]

class CrawloraClient:
    sec: SecGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-company-intelligence'],
        params: SecCompanyIntelligenceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanyIntelligenceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-company-search'],
        params: SecCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-company-submissions'],
        params: SecCompanySubmissionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanySubmissionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-filing'],
        params: SecFilingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFilingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-filing-sections'],
        params: SecFilingSectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFilingSectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-financials'],
        params: SecFinancialsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFinancialsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-frames'],
        params: SecFramesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFramesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-full-text-search'],
        params: SecFullTextSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFullTextSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-insider'],
        params: SecInsiderParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecInsiderResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['sec-institutional-holdings'],
        params: SecInstitutionalHoldingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecInstitutionalHoldingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-company-intelligence'],
        params: SecCompanyIntelligenceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanyIntelligenceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-company-search'],
        params: SecCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-company-submissions'],
        params: SecCompanySubmissionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecCompanySubmissionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-filing'],
        params: SecFilingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFilingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-filing-sections'],
        params: SecFilingSectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFilingSectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-financials'],
        params: SecFinancialsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFinancialsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-frames'],
        params: SecFramesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFramesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-full-text-search'],
        params: SecFullTextSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecFullTextSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-insider'],
        params: SecInsiderParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecInsiderResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['sec-institutional-holdings'],
        params: SecInstitutionalHoldingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SecInstitutionalHoldingsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SecClient(CrawloraClient):
    def __enter__(self) -> SecClient: ...
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceStreamParams]) -> BinaryIO: ...
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceTextResponseParams]) -> str: ...
    @overload
    def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceDefaultParams]) -> SecCompanyIntelligenceResponse: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[SecCompanySearchDefaultParams]) -> SecCompanySearchResponse: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsStreamParams]) -> BinaryIO: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsTextResponseParams]) -> str: ...
    @overload
    def company_submissions(self, **params: Unpack[SecCompanySubmissionsDefaultParams]) -> SecCompanySubmissionsResponse: ...
    @overload
    def filing(self, **params: Unpack[SecFilingStreamParams]) -> BinaryIO: ...
    @overload
    def filing(self, **params: Unpack[SecFilingTextResponseParams]) -> str: ...
    @overload
    def filing(self, **params: Unpack[SecFilingDefaultParams]) -> SecFilingResponse: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsTextResponseParams]) -> str: ...
    @overload
    def filing_sections(self, **params: Unpack[SecFilingSectionsDefaultParams]) -> SecFilingSectionsResponse: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsTextResponseParams]) -> str: ...
    @overload
    def financials(self, **params: Unpack[SecFinancialsDefaultParams]) -> SecFinancialsResponse: ...
    @overload
    def frames(self, **params: Unpack[SecFramesStreamParams]) -> BinaryIO: ...
    @overload
    def frames(self, **params: Unpack[SecFramesTextResponseParams]) -> str: ...
    @overload
    def frames(self, **params: Unpack[SecFramesDefaultParams]) -> SecFramesResponse: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchStreamParams]) -> BinaryIO: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchTextResponseParams]) -> str: ...
    @overload
    def full_text_search(self, **params: Unpack[SecFullTextSearchDefaultParams]) -> SecFullTextSearchResponse: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderStreamParams]) -> BinaryIO: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderTextResponseParams]) -> str: ...
    @overload
    def insider(self, **params: Unpack[SecInsiderDefaultParams]) -> SecInsiderResponse: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsStreamParams]) -> BinaryIO: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsTextResponseParams]) -> str: ...
    @overload
    def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsDefaultParams]) -> SecInstitutionalHoldingsResponse: ...

class AsyncSecClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSecClient: ...
    sec: _AsyncSecGroup
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceStreamParams]) -> BinaryIO: ...
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceTextResponseParams]) -> str: ...
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceDefaultParams]) -> SecCompanyIntelligenceResponse: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchDefaultParams]) -> SecCompanySearchResponse: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsStreamParams]) -> BinaryIO: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsTextResponseParams]) -> str: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsDefaultParams]) -> SecCompanySubmissionsResponse: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingStreamParams]) -> BinaryIO: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingTextResponseParams]) -> str: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingDefaultParams]) -> SecFilingResponse: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsTextResponseParams]) -> str: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsDefaultParams]) -> SecFilingSectionsResponse: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsTextResponseParams]) -> str: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsDefaultParams]) -> SecFinancialsResponse: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesStreamParams]) -> BinaryIO: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesTextResponseParams]) -> str: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesDefaultParams]) -> SecFramesResponse: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchTextResponseParams]) -> str: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchDefaultParams]) -> SecFullTextSearchResponse: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderStreamParams]) -> BinaryIO: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderTextResponseParams]) -> str: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderDefaultParams]) -> SecInsiderResponse: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsStreamParams]) -> BinaryIO: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsTextResponseParams]) -> str: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsDefaultParams]) -> SecInstitutionalHoldingsResponse: ...

class _AsyncSecGroup:
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceStreamParams]) -> BinaryIO: ...
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceTextResponseParams]) -> str: ...
    @overload
    async def company_intelligence(self, **params: Unpack[SecCompanyIntelligenceDefaultParams]) -> SecCompanyIntelligenceResponse: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[SecCompanySearchDefaultParams]) -> SecCompanySearchResponse: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsStreamParams]) -> BinaryIO: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsTextResponseParams]) -> str: ...
    @overload
    async def company_submissions(self, **params: Unpack[SecCompanySubmissionsDefaultParams]) -> SecCompanySubmissionsResponse: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingStreamParams]) -> BinaryIO: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingTextResponseParams]) -> str: ...
    @overload
    async def filing(self, **params: Unpack[SecFilingDefaultParams]) -> SecFilingResponse: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsTextResponseParams]) -> str: ...
    @overload
    async def filing_sections(self, **params: Unpack[SecFilingSectionsDefaultParams]) -> SecFilingSectionsResponse: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsTextResponseParams]) -> str: ...
    @overload
    async def financials(self, **params: Unpack[SecFinancialsDefaultParams]) -> SecFinancialsResponse: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesStreamParams]) -> BinaryIO: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesTextResponseParams]) -> str: ...
    @overload
    async def frames(self, **params: Unpack[SecFramesDefaultParams]) -> SecFramesResponse: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchTextResponseParams]) -> str: ...
    @overload
    async def full_text_search(self, **params: Unpack[SecFullTextSearchDefaultParams]) -> SecFullTextSearchResponse: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderStreamParams]) -> BinaryIO: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderTextResponseParams]) -> str: ...
    @overload
    async def insider(self, **params: Unpack[SecInsiderDefaultParams]) -> SecInsiderResponse: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsStreamParams]) -> BinaryIO: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsTextResponseParams]) -> str: ...
    @overload
    async def institutional_holdings(self, **params: Unpack[SecInstitutionalHoldingsDefaultParams]) -> SecInstitutionalHoldingsResponse: ...

SecCompanyIntelligenceDefaultParams = TypedDict('SecCompanyIntelligenceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'enrich': NotRequired[Literal['market', 'news', 'hiring']],
    'ats': NotRequired[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters']],
    'careers_slug': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
}, total=False)

SecCompanyIntelligenceTextResponseParams = TypedDict('SecCompanyIntelligenceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'enrich': NotRequired[Literal['market', 'news', 'hiring']],
    'ats': NotRequired[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters']],
    'careers_slug': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
}, total=False)

SecCompanyIntelligenceStreamParams = TypedDict('SecCompanyIntelligenceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'enrich': NotRequired[Literal['market', 'news', 'hiring']],
    'ats': NotRequired[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters']],
    'careers_slug': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
}, total=False)

SecCompanySearchDefaultParams = TypedDict('SecCompanySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySearchTextResponseParams = TypedDict('SecCompanySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySearchStreamParams = TypedDict('SecCompanySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySubmissionsDefaultParams = TypedDict('SecCompanySubmissionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'form': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySubmissionsTextResponseParams = TypedDict('SecCompanySubmissionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'form': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecCompanySubmissionsStreamParams = TypedDict('SecCompanySubmissionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'form': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecFilingDefaultParams = TypedDict('SecFilingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
}, total=False)

SecFilingTextResponseParams = TypedDict('SecFilingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
}, total=False)

SecFilingStreamParams = TypedDict('SecFilingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
}, total=False)

SecFilingSectionsDefaultParams = TypedDict('SecFilingSectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
    'items': NotRequired[str],
    'max_chars': NotRequired[int],
}, total=False)

SecFilingSectionsTextResponseParams = TypedDict('SecFilingSectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
    'items': NotRequired[str],
    'max_chars': NotRequired[int],
}, total=False)

SecFilingSectionsStreamParams = TypedDict('SecFilingSectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'accession': Required[str],
    'items': NotRequired[str],
    'max_chars': NotRequired[int],
}, total=False)

SecFinancialsDefaultParams = TypedDict('SecFinancialsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'statement': NotRequired[Literal['income', 'balance', 'cash_flow']],
    'period': NotRequired[Literal['annual', 'quarterly']],
    'limit': NotRequired[int],
}, total=False)

SecFinancialsTextResponseParams = TypedDict('SecFinancialsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'statement': NotRequired[Literal['income', 'balance', 'cash_flow']],
    'period': NotRequired[Literal['annual', 'quarterly']],
    'limit': NotRequired[int],
}, total=False)

SecFinancialsStreamParams = TypedDict('SecFinancialsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'statement': NotRequired[Literal['income', 'balance', 'cash_flow']],
    'period': NotRequired[Literal['annual', 'quarterly']],
    'limit': NotRequired[int],
}, total=False)

SecFramesDefaultParams = TypedDict('SecFramesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'concept': Required[str],
    'period': Required[str],
    'unit': NotRequired[str],
    'taxonomy': NotRequired[Literal['dei', 'ifrs-full', 'srt', 'us-gaap']],
    'limit': NotRequired[int],
}, total=False)

SecFramesTextResponseParams = TypedDict('SecFramesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'concept': Required[str],
    'period': Required[str],
    'unit': NotRequired[str],
    'taxonomy': NotRequired[Literal['dei', 'ifrs-full', 'srt', 'us-gaap']],
    'limit': NotRequired[int],
}, total=False)

SecFramesStreamParams = TypedDict('SecFramesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'concept': Required[str],
    'period': Required[str],
    'unit': NotRequired[str],
    'taxonomy': NotRequired[Literal['dei', 'ifrs-full', 'srt', 'us-gaap']],
    'limit': NotRequired[int],
}, total=False)

SecFullTextSearchDefaultParams = TypedDict('SecFullTextSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'forms': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SecFullTextSearchTextResponseParams = TypedDict('SecFullTextSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'forms': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SecFullTextSearchStreamParams = TypedDict('SecFullTextSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'forms': NotRequired[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SecInsiderDefaultParams = TypedDict('SecInsiderDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecInsiderTextResponseParams = TypedDict('SecInsiderTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecInsiderStreamParams = TypedDict('SecInsiderStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': NotRequired[str],
    'ticker': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

SecInstitutionalHoldingsDefaultParams = TypedDict('SecInstitutionalHoldingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cik': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecInstitutionalHoldingsTextResponseParams = TypedDict('SecInstitutionalHoldingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cik': Required[str],
    'limit': NotRequired[int],
}, total=False)

SecInstitutionalHoldingsStreamParams = TypedDict('SecInstitutionalHoldingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cik': Required[str],
    'limit': NotRequired[int],
}, total=False)
