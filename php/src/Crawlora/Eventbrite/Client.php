<?php

declare(strict_types=1);

namespace Crawlora\Eventbrite;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'eventbrite';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["eventbrite-collection", "eventbrite-event", "eventbrite-locations", "eventbrite-organizer", "eventbrite-organizer-events", "eventbrite-organizers", "eventbrite-point-of-interest", "eventbrite-points-of-interest", "eventbrite-search", "eventbrite-things-to-do"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"eventbrite-collection": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-collection", "method": "GET", "params": [{"description": "Collection page URL, {slug}-{id} segment or numeric collection id", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "4885058"}], "path": "/eventbrite/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-event": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-event", "method": "GET", "params": [{"description": "Numeric event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "1999180911924"}], "path": "/eventbrite/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-locations": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-locations", "method": "GET", "params": [{"description": "Slug text filter, case-insensitive (spaces match hyphens)", "in": "query", "name": "q", "type": "string", "x-example": "new-york"}, {"description": "Area: the part of the slug before --, such as ny, ca, united-kingdom", "in": "query", "name": "area", "type": "string", "x-example": "ny"}, {"description": "Only locations with a browse page for this category", "enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Locations per page", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "area", "type": "string"}, {"enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizer": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizer", "method": "GET", "params": [{"description": "Organizer profile URL, {slug}-{id} segment or numeric organizer id", "in": "query", "name": "organizer", "required": true, "type": "string", "x-example": "6154752783"}], "path": "/eventbrite/organizer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "organizer", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizer-events": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizer-events", "method": "GET", "params": [{"description": "Organizer profile URL, {slug}-{id} segment or numeric organizer id", "in": "query", "name": "organizer", "required": true, "type": "string", "x-example": "13918197129"}, {"default": "upcoming", "description": "Which events to list", "enum": ["upcoming", "past", "calendar"], "in": "query", "name": "scope", "type": "string"}, {"description": "Month 1 to 12; required with scope calendar", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 12}, {"description": "Year 2000 to 2100; required with scope calendar", "in": "query", "maximum": 2100, "minimum": 2000, "name": "year", "type": "integer", "x-example": 2026}, {"default": 1, "description": "Page, 1-based", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 12, "description": "Events per page", "in": "query", "maximum": 50, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/organizer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "organizer", "required": true, "type": "string"}, {"enum": ["upcoming", "past", "calendar"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-organizers": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-organizers", "method": "GET", "params": [{"description": "Shard number to list; omit to list the shards", "in": "query", "maximum": 999, "minimum": 0, "name": "shard", "type": "integer", "x-example": 1}, {"description": "Slug text filter, case-insensitive; only with shard", "in": "query", "name": "q", "type": "string", "x-example": "coffee"}, {"default": 1, "description": "Page, 1-based; only with shard", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Organizers per page; only with shard", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/organizers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "shard", "type": "integer"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-point-of-interest": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-point-of-interest", "method": "GET", "params": [{"description": "Point of interest page URL or {location}/{slug}--{id} path", "in": "query", "name": "poi", "required": true, "type": "string", "x-example": "united-kingdom--derbyshire/peak-district-national-park--wabZA"}], "path": "/eventbrite/point-of-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "poi", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-points-of-interest": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-points-of-interest", "method": "GET", "params": [{"description": "Slug text filter, case-insensitive (spaces match hyphens)", "in": "query", "name": "q", "type": "string", "x-example": "national-park"}, {"description": "Exact location slug", "in": "query", "name": "location", "type": "string", "x-example": "united-kingdom--derbyshire"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Places per page", "in": "query", "maximum": 500, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/eventbrite/points-of-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "eventbrite-search": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-search", "method": "GET", "params": [{"description": "Eventbrite location slug; list the valid slugs with eventbrite-locations", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "ny--new-york"}, {"description": "Browse category", "enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "required": true, "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "maximum": 50, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Date window relative to today", "enum": ["today", "tomorrow", "this_weekend", "this_week", "next_week", "this_month", "next_month"], "in": "query", "name": "date", "type": "string", "x-example": "this_weekend"}, {"description": "Start of a custom window, YYYY-MM-DD; needs end_date and cannot be combined with date", "in": "query", "name": "start_date", "type": "string", "x-example": "2026-12-10"}, {"description": "End of a custom window, YYYY-MM-DD; needs start_date", "in": "query", "name": "end_date", "type": "string", "x-example": "2026-12-12"}, {"description": "Interface locale served under a path prefix", "enum": ["fr_BE", "fr_CA", "fr_CH"], "in": "query", "name": "locale", "type": "string"}], "path": "/eventbrite/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}, {"enum": ["business", "science-and-tech", "music", "film-and-media", "arts", "fashion", "health", "sports-and-fitness", "travel-and-outdoor", "food-and-drink", "charity-and-causes", "government", "community", "spirituality", "family-and-education", "holiday", "home-and-lifestyle", "auto-boat-and-air", "hobbies", "school-activities", "other", "nightlife", "comedy", "sports", "seasonal", "science", "tech", "charity", "politics", "religion"], "in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["today", "tomorrow", "this_weekend", "this_week", "next_week", "this_month", "next_month"], "in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["fr_BE", "fr_CA", "fr_CH"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "eventbrite-things-to-do": {"bodyParam": null, "bodyRequired": false, "id": "eventbrite-things-to-do", "method": "GET", "params": [{"description": "Eventbrite location slug; list the valid slugs with eventbrite-locations", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "ny--new-york"}], "path": "/eventbrite/things-to-do", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-eventbrite-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-collection", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-event", $params, $responseType);
    }
    public function locations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-locations", $params, $responseType);
    }
    public function organizer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-organizer", $params, $responseType);
    }
    public function organizer_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-organizer-events", $params, $responseType);
    }
    public function organizers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-organizers", $params, $responseType);
    }
    public function point_of_interest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-point-of-interest", $params, $responseType);
    }
    public function points_of_interest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-points-of-interest", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-search", $params, $responseType);
    }
    public function things_to_do(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("eventbrite-things-to-do", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
