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

ModelEventbriteThingsToDoResponseDoc = TypedDict('ModelEventbriteThingsToDoResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteThingsToDoResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteThingsToDoResponse = TypedDict('ModelEventbriteThingsToDoResponse', {
    'chrome': NotRequired[dict[str, Any]],
    'data': NotRequired[dict[str, Any]],
    'location': NotRequired[str],
    'place_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbriteSearchResponseDoc = TypedDict('ModelEventbriteSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteSearchResponse = TypedDict('ModelEventbriteSearchResponse', {
    'category_filtered': NotRequired[bool],
    'chrome': NotRequired[dict[str, Any]],
    'data': NotRequired[dict[str, Any]],
    'event_count': NotRequired[int],
    'object_count': NotRequired[int],
    'page': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelEventbritePointsOfInterestResponseDoc = TypedDict('ModelEventbritePointsOfInterestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbritePointsOfInterestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbritePointsOfInterestResponse = TypedDict('ModelEventbritePointsOfInterestResponse', {
    'has_more': NotRequired[bool],
    'matched': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'points_of_interest': NotRequired[list[ModelEventbritePointOfInterestListing]],
    'total': NotRequired[int],
}, total=False)

ModelEventbritePointOfInterestListing = TypedDict('ModelEventbritePointOfInterestListing', {
    'last_modified': NotRequired[str],
    'location': NotRequired[str],
    'place_id': NotRequired[str],
    'poi': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbritePointOfInterestResponseDoc = TypedDict('ModelEventbritePointOfInterestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbritePointOfInterestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbritePointOfInterestResponse = TypedDict('ModelEventbritePointOfInterestResponse', {
    'chrome': NotRequired[dict[str, Any]],
    'data': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'poi': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbriteOrganizersResponseDoc = TypedDict('ModelEventbriteOrganizersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteOrganizersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteOrganizersResponse = TypedDict('ModelEventbriteOrganizersResponse', {
    'has_more': NotRequired[bool],
    'matched': NotRequired[int],
    'organizers': NotRequired[list[ModelEventbriteOrganizerListing]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'shard': NotRequired[int],
    'shards': NotRequired[list[ModelEventbriteOrganizerShard]],
    'total': NotRequired[int],
}, total=False)

ModelEventbriteOrganizerShard = TypedDict('ModelEventbriteOrganizerShard', {
    'last_modified': NotRequired[str],
    'shard': NotRequired[int],
    'sitemap_url': NotRequired[str],
}, total=False)

ModelEventbriteOrganizerListing = TypedDict('ModelEventbriteOrganizerListing', {
    'last_modified': NotRequired[str],
    'organizer_id': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbriteOrganizerEventsResponseDoc = TypedDict('ModelEventbriteOrganizerEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteOrganizerEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteOrganizerEventsResponse = TypedDict('ModelEventbriteOrganizerEventsResponse', {
    'event_count': NotRequired[int],
    'events': NotRequired[list[dict[str, Any]]],
    'has_more': NotRequired[bool],
    'month': NotRequired[int],
    'organizer_id': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'scope': NotRequired[str],
    'total': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelEventbriteOrganizerResponseDoc = TypedDict('ModelEventbriteOrganizerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteOrganizerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteOrganizerResponse = TypedDict('ModelEventbriteOrganizerResponse', {
    'chrome': NotRequired[dict[str, Any]],
    'data': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'organizer_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbriteLocationsResponseDoc = TypedDict('ModelEventbriteLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteLocationsResponse = TypedDict('ModelEventbriteLocationsResponse', {
    'areas': NotRequired[list[ModelEventbriteAreaCount]],
    'categories': NotRequired[list[str]],
    'has_more': NotRequired[bool],
    'locations': NotRequired[list[ModelEventbriteLocation]],
    'matched': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelEventbriteLocation = TypedDict('ModelEventbriteLocation', {
    'area': NotRequired[str],
    'browse_url': NotRequired[str],
    'categories': NotRequired[list[str]],
    'directory_url': NotRequired[str],
    'in_directory': NotRequired[bool],
    'last_modified': NotRequired[str],
    'place': NotRequired[str],
    'slug': NotRequired[str],
    'slug_encoded': NotRequired[str],
}, total=False)

ModelEventbriteAreaCount = TypedDict('ModelEventbriteAreaCount', {
    'area': NotRequired[str],
    'locations': NotRequired[int],
}, total=False)

ModelEventbriteEventResponseDoc = TypedDict('ModelEventbriteEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteEventResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteEventResponse = TypedDict('ModelEventbriteEventResponse', {
    'chrome': NotRequired[dict[str, Any]],
    'data': NotRequired[dict[str, Any]],
    'event_id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEventbriteCollectionResponseDoc = TypedDict('ModelEventbriteCollectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEventbriteCollectionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEventbriteCollectionResponse = TypedDict('ModelEventbriteCollectionResponse', {
    'chrome': NotRequired[dict[str, Any]],
    'collection_id': NotRequired[str],
    'data': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

EventbriteCollectionResponse = ModelEventbriteCollectionResponseDoc
EventbriteCollectionParams = TypedDict('EventbriteCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection': Required[str],
}, total=False)

EventbriteEventResponse = ModelEventbriteEventResponseDoc
EventbriteEventParams = TypedDict('EventbriteEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_id': Required[str],
}, total=False)

EventbriteLocationsResponse = ModelEventbriteLocationsResponseDoc
EventbriteLocationsParams = TypedDict('EventbriteLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'area': NotRequired[str],
    'category': NotRequired[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizerResponse = ModelEventbriteOrganizerResponseDoc
EventbriteOrganizerParams = TypedDict('EventbriteOrganizerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'organizer': Required[str],
}, total=False)

EventbriteOrganizerEventsResponse = ModelEventbriteOrganizerEventsResponseDoc
EventbriteOrganizerEventsParams = TypedDict('EventbriteOrganizerEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'organizer': Required[str],
    'scope': NotRequired[Literal['upcoming', 'past', 'calendar']],
    'month': NotRequired[int],
    'year': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizersResponse = ModelEventbriteOrganizersResponseDoc
EventbriteOrganizersParams = TypedDict('EventbriteOrganizersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'shard': NotRequired[int],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbritePointOfInterestResponse = ModelEventbritePointOfInterestResponseDoc
EventbritePointOfInterestParams = TypedDict('EventbritePointOfInterestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'poi': Required[str],
}, total=False)

EventbritePointsOfInterestResponse = ModelEventbritePointsOfInterestResponseDoc
EventbritePointsOfInterestParams = TypedDict('EventbritePointsOfInterestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteSearchResponse = ModelEventbriteSearchResponseDoc
EventbriteSearchParams = TypedDict('EventbriteSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'location': Required[str],
    'category': Required[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'date': NotRequired[Literal['today', 'tomorrow', 'this_weekend', 'this_week', 'next_week', 'this_month', 'next_month']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'locale': NotRequired[Literal['fr_BE', 'fr_CA', 'fr_CH']],
}, total=False)

EventbriteThingsToDoResponse = ModelEventbriteThingsToDoResponseDoc
EventbriteThingsToDoParams = TypedDict('EventbriteThingsToDoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'location': Required[str],
}, total=False)

class EventbriteGroup:
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionDefaultParams]) -> EventbriteCollectionResponse: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventDefaultParams]) -> EventbriteEventResponse: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsDefaultParams]) -> EventbriteLocationsResponse: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerTextResponseParams]) -> str: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerDefaultParams]) -> EventbriteOrganizerResponse: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsTextResponseParams]) -> str: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsDefaultParams]) -> EventbriteOrganizerEventsResponse: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersStreamParams]) -> BinaryIO: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersTextResponseParams]) -> str: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersDefaultParams]) -> EventbriteOrganizersResponse: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestTextResponseParams]) -> str: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestDefaultParams]) -> EventbritePointOfInterestResponse: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestTextResponseParams]) -> str: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestDefaultParams]) -> EventbritePointsOfInterestResponse: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchDefaultParams]) -> EventbriteSearchResponse: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoStreamParams]) -> BinaryIO: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoTextResponseParams]) -> str: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoDefaultParams]) -> EventbriteThingsToDoResponse: ...

OperationId = Literal[
    'eventbrite-collection',
    'eventbrite-event',
    'eventbrite-locations',
    'eventbrite-organizer',
    'eventbrite-organizer-events',
    'eventbrite-organizers',
    'eventbrite-point-of-interest',
    'eventbrite-points-of-interest',
    'eventbrite-search',
    'eventbrite-things-to-do',
]

class CrawloraClient:
    eventbrite: EventbriteGroup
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
        operation_id: Literal['eventbrite-collection'],
        params: EventbriteCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-event'],
        params: EventbriteEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-locations'],
        params: EventbriteLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-organizer'],
        params: EventbriteOrganizerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-organizer-events'],
        params: EventbriteOrganizerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizerEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-organizers'],
        params: EventbriteOrganizersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-point-of-interest'],
        params: EventbritePointOfInterestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbritePointOfInterestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-points-of-interest'],
        params: EventbritePointsOfInterestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbritePointsOfInterestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-search'],
        params: EventbriteSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eventbrite-things-to-do'],
        params: EventbriteThingsToDoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteThingsToDoResponse: ...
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
        operation_id: Literal['eventbrite-collection'],
        params: EventbriteCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-event'],
        params: EventbriteEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-locations'],
        params: EventbriteLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-organizer'],
        params: EventbriteOrganizerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-organizer-events'],
        params: EventbriteOrganizerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizerEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-organizers'],
        params: EventbriteOrganizersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteOrganizersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-point-of-interest'],
        params: EventbritePointOfInterestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbritePointOfInterestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-points-of-interest'],
        params: EventbritePointsOfInterestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbritePointsOfInterestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-search'],
        params: EventbriteSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eventbrite-things-to-do'],
        params: EventbriteThingsToDoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EventbriteThingsToDoResponse: ...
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

class EventbriteClient(CrawloraClient):
    def __enter__(self) -> EventbriteClient: ...
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[EventbriteCollectionDefaultParams]) -> EventbriteCollectionResponse: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[EventbriteEventDefaultParams]) -> EventbriteEventResponse: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[EventbriteLocationsDefaultParams]) -> EventbriteLocationsResponse: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerTextResponseParams]) -> str: ...
    @overload
    def organizer(self, **params: Unpack[EventbriteOrganizerDefaultParams]) -> EventbriteOrganizerResponse: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsTextResponseParams]) -> str: ...
    @overload
    def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsDefaultParams]) -> EventbriteOrganizerEventsResponse: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersStreamParams]) -> BinaryIO: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersTextResponseParams]) -> str: ...
    @overload
    def organizers(self, **params: Unpack[EventbriteOrganizersDefaultParams]) -> EventbriteOrganizersResponse: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestTextResponseParams]) -> str: ...
    @overload
    def point_of_interest(self, **params: Unpack[EventbritePointOfInterestDefaultParams]) -> EventbritePointOfInterestResponse: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestTextResponseParams]) -> str: ...
    @overload
    def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestDefaultParams]) -> EventbritePointsOfInterestResponse: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EventbriteSearchDefaultParams]) -> EventbriteSearchResponse: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoStreamParams]) -> BinaryIO: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoTextResponseParams]) -> str: ...
    @overload
    def things_to_do(self, **params: Unpack[EventbriteThingsToDoDefaultParams]) -> EventbriteThingsToDoResponse: ...

class AsyncEventbriteClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncEventbriteClient: ...
    eventbrite: _AsyncEventbriteGroup
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionDefaultParams]) -> EventbriteCollectionResponse: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventDefaultParams]) -> EventbriteEventResponse: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsDefaultParams]) -> EventbriteLocationsResponse: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerTextResponseParams]) -> str: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerDefaultParams]) -> EventbriteOrganizerResponse: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsTextResponseParams]) -> str: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsDefaultParams]) -> EventbriteOrganizerEventsResponse: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersStreamParams]) -> BinaryIO: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersTextResponseParams]) -> str: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersDefaultParams]) -> EventbriteOrganizersResponse: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestTextResponseParams]) -> str: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestDefaultParams]) -> EventbritePointOfInterestResponse: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestTextResponseParams]) -> str: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestDefaultParams]) -> EventbritePointsOfInterestResponse: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchDefaultParams]) -> EventbriteSearchResponse: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoStreamParams]) -> BinaryIO: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoTextResponseParams]) -> str: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoDefaultParams]) -> EventbriteThingsToDoResponse: ...

class _AsyncEventbriteGroup:
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[EventbriteCollectionDefaultParams]) -> EventbriteCollectionResponse: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[EventbriteEventDefaultParams]) -> EventbriteEventResponse: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[EventbriteLocationsDefaultParams]) -> EventbriteLocationsResponse: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerTextResponseParams]) -> str: ...
    @overload
    async def organizer(self, **params: Unpack[EventbriteOrganizerDefaultParams]) -> EventbriteOrganizerResponse: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsTextResponseParams]) -> str: ...
    @overload
    async def organizer_events(self, **params: Unpack[EventbriteOrganizerEventsDefaultParams]) -> EventbriteOrganizerEventsResponse: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersStreamParams]) -> BinaryIO: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersTextResponseParams]) -> str: ...
    @overload
    async def organizers(self, **params: Unpack[EventbriteOrganizersDefaultParams]) -> EventbriteOrganizersResponse: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestTextResponseParams]) -> str: ...
    @overload
    async def point_of_interest(self, **params: Unpack[EventbritePointOfInterestDefaultParams]) -> EventbritePointOfInterestResponse: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestTextResponseParams]) -> str: ...
    @overload
    async def points_of_interest(self, **params: Unpack[EventbritePointsOfInterestDefaultParams]) -> EventbritePointsOfInterestResponse: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EventbriteSearchDefaultParams]) -> EventbriteSearchResponse: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoStreamParams]) -> BinaryIO: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoTextResponseParams]) -> str: ...
    @overload
    async def things_to_do(self, **params: Unpack[EventbriteThingsToDoDefaultParams]) -> EventbriteThingsToDoResponse: ...

EventbriteCollectionDefaultParams = TypedDict('EventbriteCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection': Required[str],
}, total=False)

EventbriteCollectionTextResponseParams = TypedDict('EventbriteCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection': Required[str],
}, total=False)

EventbriteCollectionStreamParams = TypedDict('EventbriteCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection': Required[str],
}, total=False)

EventbriteEventDefaultParams = TypedDict('EventbriteEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_id': Required[str],
}, total=False)

EventbriteEventTextResponseParams = TypedDict('EventbriteEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_id': Required[str],
}, total=False)

EventbriteEventStreamParams = TypedDict('EventbriteEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_id': Required[str],
}, total=False)

EventbriteLocationsDefaultParams = TypedDict('EventbriteLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'area': NotRequired[str],
    'category': NotRequired[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteLocationsTextResponseParams = TypedDict('EventbriteLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'area': NotRequired[str],
    'category': NotRequired[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteLocationsStreamParams = TypedDict('EventbriteLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'area': NotRequired[str],
    'category': NotRequired[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizerDefaultParams = TypedDict('EventbriteOrganizerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'organizer': Required[str],
}, total=False)

EventbriteOrganizerTextResponseParams = TypedDict('EventbriteOrganizerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'organizer': Required[str],
}, total=False)

EventbriteOrganizerStreamParams = TypedDict('EventbriteOrganizerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'organizer': Required[str],
}, total=False)

EventbriteOrganizerEventsDefaultParams = TypedDict('EventbriteOrganizerEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'organizer': Required[str],
    'scope': NotRequired[Literal['upcoming', 'past', 'calendar']],
    'month': NotRequired[int],
    'year': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizerEventsTextResponseParams = TypedDict('EventbriteOrganizerEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'organizer': Required[str],
    'scope': NotRequired[Literal['upcoming', 'past', 'calendar']],
    'month': NotRequired[int],
    'year': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizerEventsStreamParams = TypedDict('EventbriteOrganizerEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'organizer': Required[str],
    'scope': NotRequired[Literal['upcoming', 'past', 'calendar']],
    'month': NotRequired[int],
    'year': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizersDefaultParams = TypedDict('EventbriteOrganizersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'shard': NotRequired[int],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizersTextResponseParams = TypedDict('EventbriteOrganizersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'shard': NotRequired[int],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteOrganizersStreamParams = TypedDict('EventbriteOrganizersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'shard': NotRequired[int],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbritePointOfInterestDefaultParams = TypedDict('EventbritePointOfInterestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'poi': Required[str],
}, total=False)

EventbritePointOfInterestTextResponseParams = TypedDict('EventbritePointOfInterestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'poi': Required[str],
}, total=False)

EventbritePointOfInterestStreamParams = TypedDict('EventbritePointOfInterestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'poi': Required[str],
}, total=False)

EventbritePointsOfInterestDefaultParams = TypedDict('EventbritePointsOfInterestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbritePointsOfInterestTextResponseParams = TypedDict('EventbritePointsOfInterestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbritePointsOfInterestStreamParams = TypedDict('EventbritePointsOfInterestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

EventbriteSearchDefaultParams = TypedDict('EventbriteSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'location': Required[str],
    'category': Required[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'date': NotRequired[Literal['today', 'tomorrow', 'this_weekend', 'this_week', 'next_week', 'this_month', 'next_month']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'locale': NotRequired[Literal['fr_BE', 'fr_CA', 'fr_CH']],
}, total=False)

EventbriteSearchTextResponseParams = TypedDict('EventbriteSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'location': Required[str],
    'category': Required[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'date': NotRequired[Literal['today', 'tomorrow', 'this_weekend', 'this_week', 'next_week', 'this_month', 'next_month']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'locale': NotRequired[Literal['fr_BE', 'fr_CA', 'fr_CH']],
}, total=False)

EventbriteSearchStreamParams = TypedDict('EventbriteSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'location': Required[str],
    'category': Required[Literal['business', 'science-and-tech', 'music', 'film-and-media', 'arts', 'fashion', 'health', 'sports-and-fitness', 'travel-and-outdoor', 'food-and-drink', 'charity-and-causes', 'government', 'community', 'spirituality', 'family-and-education', 'holiday', 'home-and-lifestyle', 'auto-boat-and-air', 'hobbies', 'school-activities', 'other', 'nightlife', 'comedy', 'sports', 'seasonal', 'science', 'tech', 'charity', 'politics', 'religion']],
    'page': NotRequired[int],
    'date': NotRequired[Literal['today', 'tomorrow', 'this_weekend', 'this_week', 'next_week', 'this_month', 'next_month']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'locale': NotRequired[Literal['fr_BE', 'fr_CA', 'fr_CH']],
}, total=False)

EventbriteThingsToDoDefaultParams = TypedDict('EventbriteThingsToDoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'location': Required[str],
}, total=False)

EventbriteThingsToDoTextResponseParams = TypedDict('EventbriteThingsToDoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'location': Required[str],
}, total=False)

EventbriteThingsToDoStreamParams = TypedDict('EventbriteThingsToDoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'location': Required[str],
}, total=False)
