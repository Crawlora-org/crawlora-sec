"""Typed SEC EDGAR client for the Crawlora hosted API."""

from .platform import SecClient, AsyncSecClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SecClient
AsyncClient = AsyncSecClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SEC EDGAR'
PLATFORM = 'sec'
CONTRACT_REVISION = 'sha256:ae2c312ad8f3e092a5de2de5f3582746d338c8ef9205860159b4bf2d1d8ccc94'

__all__ = [
    "SecClient", "AsyncSecClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
