# Crawlora Eventbrite API client for PHP (`crawlora/eventbrite`)

This PHP package calls Crawlora's hosted Eventbrite API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering event search, collections, organizers, locations, and local things to do. It does not call or scrape Eventbrite directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-pricing)

## Install

```sh
composer require crawlora/eventbrite
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Eventbrite\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("eventbrite-locations", ['q' => 'New York']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported Eventbrite API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/eventbrite/collection` | `eventbrite-collection` | Get an Eventbrite creator collection |
| `GET` | `/eventbrite/event` | `eventbrite-event` | Get an Eventbrite event page |
| `GET` | `/eventbrite/locations` | `eventbrite-locations` | List the Eventbrite location slugs the search route accepts |
| `GET` | `/eventbrite/organizer` | `eventbrite-organizer` | Get an Eventbrite organizer profile |
| `GET` | `/eventbrite/organizer-events` | `eventbrite-organizer-events` | Page an Eventbrite organizer's upcoming or past events |
| `GET` | `/eventbrite/organizers` | `eventbrite-organizers` | List Eventbrite organizer profiles from the sitemap |
| `GET` | `/eventbrite/point-of-interest` | `eventbrite-point-of-interest` | Get an Eventbrite point of interest page |
| `GET` | `/eventbrite/points-of-interest` | `eventbrite-points-of-interest` | List Eventbrite point of interest pages from the sitemap |
| `GET` | `/eventbrite/search` | `eventbrite-search` | Browse Eventbrite events by category in a location |
| `GET` | `/eventbrite/things-to-do` | `eventbrite-things-to-do` | Get the Eventbrite things-to-do page for a location |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-eventbrite). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md).
