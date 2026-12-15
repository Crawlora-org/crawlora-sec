"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SecClient(CrawloraClient):
    """Synchronous SEC EDGAR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-sec-python/0.1.0')
        super().__init__(*args, **kwargs)

    def company_intelligence(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-company-intelligence', params, response_type=response_type, timeout=timeout, headers=headers)

    def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def company_submissions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-company-submissions', params, response_type=response_type, timeout=timeout, headers=headers)

    def filing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-filing', params, response_type=response_type, timeout=timeout, headers=headers)

    def filing_sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-filing-sections', params, response_type=response_type, timeout=timeout, headers=headers)

    def financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    def frames(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-frames', params, response_type=response_type, timeout=timeout, headers=headers)

    def full_text_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-full-text-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def insider(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-insider', params, response_type=response_type, timeout=timeout, headers=headers)

    def institutional_holdings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('sec-institutional-holdings', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSecClient(AsyncCrawloraClient):
    """Asynchronous SEC EDGAR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-sec-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def company_intelligence(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-company-intelligence', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company_submissions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-company-submissions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-filing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filing_sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-filing-sections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    async def frames(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-frames', params, response_type=response_type, timeout=timeout, headers=headers)

    async def full_text_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-full-text-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def insider(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-insider', params, response_type=response_type, timeout=timeout, headers=headers)

    async def institutional_holdings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('sec-institutional-holdings', params, response_type=response_type, timeout=timeout, headers=headers)
