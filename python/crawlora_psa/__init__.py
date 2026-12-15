"""Typed PSA client for the Crawlora hosted API."""

from .platform import PSAClient, AsyncPSAClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PSAClient
AsyncClient = AsyncPSAClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PSA'
PLATFORM = 'psa'
CONTRACT_REVISION = 'sha256:29bb029ad92a3c0d0c918ecc06721c4cfd0c4a0806469317049e12ee65688d43'

__all__ = [
    "PSAClient", "AsyncPSAClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
