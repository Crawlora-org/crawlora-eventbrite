"""Typed Eventbrite client for the Crawlora hosted API."""

from .platform import EventbriteClient, AsyncEventbriteClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = EventbriteClient
AsyncClient = AsyncEventbriteClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Eventbrite'
PLATFORM = 'eventbrite'
CONTRACT_REVISION = 'sha256:39d491f2a51dd09ed7a42d4316c64c944079ea22cd38a111edfedbd3ad761c9a'

__all__ = [
    "EventbriteClient", "AsyncEventbriteClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
