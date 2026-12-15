"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class EventbriteClient(CrawloraClient):
    """Synchronous Eventbrite API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-eventbrite-python/0.1.0')
        super().__init__(*args, **kwargs)

    def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def organizer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-organizer', params, response_type=response_type, timeout=timeout, headers=headers)

    def organizer_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-organizer-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def organizers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-organizers', params, response_type=response_type, timeout=timeout, headers=headers)

    def point_of_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-point-of-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    def points_of_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-points-of-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def things_to_do(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eventbrite-things-to-do', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncEventbriteClient(AsyncCrawloraClient):
    """Asynchronous Eventbrite API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-eventbrite-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def organizer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-organizer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def organizer_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-organizer-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def organizers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-organizers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def point_of_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-point-of-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def points_of_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-points-of-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def things_to_do(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eventbrite-things-to-do', params, response_type=response_type, timeout=timeout, headers=headers)
