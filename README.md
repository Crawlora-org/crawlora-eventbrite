# Eventbrite clients for Crawlora

Official Crawlora client packages for the hosted Eventbrite API. Access 10 API endpoints covering event search, collections, organizers, locations, and local things to do from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Eventbrite locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Eventbrite or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/eventbrite`](javascript/README.md)
- Python: [`crawlora-eventbrite`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-eventbrite`](go.mod)
- Ruby: [`crawlora-eventbrite`](ruby/README.md)
- Java: [`net.crawlora:crawlora-eventbrite:0.1.0`](java/README.md)
- PHP: [`crawlora/eventbrite`](php/README.md)
- Rust: [`crawlora-eventbrite`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Eventbrite API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
