# Crawlora Eventbrite API client for Java

The official Java client for Crawlora's hosted Eventbrite API. It exposes 10 endpoints covering event search, collections, organizers, locations, and local things to do. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-eventbrite</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-console) to get an API key.

```java
import net.crawlora.eventbrite.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.locations(Map.ofEntries(Map.entry("q", "New York")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Eventbrite API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-eventbrite)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-java-api-docs)
