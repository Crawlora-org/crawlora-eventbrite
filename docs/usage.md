# Eventbrite API endpoint reference and client usage

This reference lists all 10 public Eventbrite API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/eventbrite`, `crawlora-eventbrite`, and `crawlora-eventbrite` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Eventbrite locally; Crawlora is independent from and not endorsed by Eventbrite or its owners.

The package tracks the public API contract revision `sha256:39d491f2a51dd09ed7a42d4316c64c944079ea22cd38a111edfedbd3ad761c9a` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `eventbrite`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `collection` | `collection` | `eventbrite.collection` | `GET /eventbrite/collection` | `collection` (query, required) | Get an Eventbrite creator collection |
| `event` | `event` | `eventbrite.event` | `GET /eventbrite/event` | `event_id` (query, required) | Get an Eventbrite event page |
| `locations` | `locations` | `eventbrite.locations` | `GET /eventbrite/locations` | `q` (query, optional), `area` (query, optional), `category` (query, optional; values: `business`, `science-and-tech`, `music`, `film-and-media`, `arts`, `fashion`, `health`, `sports-and-fitness`, `travel-and-outdoor`, `food-and-drink`, `charity-and-causes`, `government`, `community`, `spirituality`, `family-and-education`, `holiday`, `home-and-lifestyle`, `auto-boat-and-air`, `hobbies`, `school-activities`, `other`, `nightlife`, `comedy`, `sports`, `seasonal`, `science`, `tech`, `charity`, `politics`, `religion`), `page` (query, optional), `page_size` (query, optional) | List the Eventbrite location slugs the search route accepts |
| `organizer` | `organizer` | `eventbrite.organizer` | `GET /eventbrite/organizer` | `organizer` (query, required) | Get an Eventbrite organizer profile |
| `organizerEvents` | `organizer_events` | `eventbrite.organizer_events` | `GET /eventbrite/organizer-events` | `organizer` (query, required), `scope` (query, optional; values: `upcoming`, `past`, `calendar`), `month` (query, optional), `year` (query, optional), `page` (query, optional), `page_size` (query, optional) | Page an Eventbrite organizer's upcoming or past events |
| `organizers` | `organizers` | `eventbrite.organizers` | `GET /eventbrite/organizers` | `shard` (query, optional), `q` (query, optional), `page` (query, optional), `page_size` (query, optional) | List Eventbrite organizer profiles from the sitemap |
| `pointOfInterest` | `point_of_interest` | `eventbrite.point_of_interest` | `GET /eventbrite/point-of-interest` | `poi` (query, required) | Get an Eventbrite point of interest page |
| `pointsOfInterest` | `points_of_interest` | `eventbrite.points_of_interest` | `GET /eventbrite/points-of-interest` | `q` (query, optional), `location` (query, optional), `page` (query, optional), `page_size` (query, optional) | List Eventbrite point of interest pages from the sitemap |
| `search` | `search` | `eventbrite.search` | `GET /eventbrite/search` | `location` (query, required), `category` (query, required; values: `business`, `science-and-tech`, `music`, `film-and-media`, `arts`, `fashion`, `health`, `sports-and-fitness`, `travel-and-outdoor`, `food-and-drink`, `charity-and-causes`, `government`, `community`, `spirituality`, `family-and-education`, `holiday`, `home-and-lifestyle`, `auto-boat-and-air`, `hobbies`, `school-activities`, `other`, `nightlife`, `comedy`, `sports`, `seasonal`, `science`, `tech`, `charity`, `politics`, `religion`), `page` (query, optional), `date` (query, optional; values: `today`, `tomorrow`, `this_weekend`, `this_week`, `next_week`, `this_month`, `next_month`), `start_date` (query, optional), `end_date` (query, optional), `locale` (query, optional; values: `fr_BE`, `fr_CA`, `fr_CH`) | Browse Eventbrite events by category in a location |
| `thingsToDo` | `things_to_do` | `eventbrite.things_to_do` | `GET /eventbrite/things-to-do` | `location` (query, required) | Get the Eventbrite things-to-do page for a location |

## Client forms

- JavaScript: import `EventbriteClient` (also exported as `Client`) from `@crawlora-org/eventbrite`; use `new EventbriteClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `EventbriteClient` (also exported as `Client`) from `crawlora_eventbrite`; use `with EventbriteClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncEventbriteClient`, used with `async with` and `await`.
- Rust: add `crawlora-eventbrite` with Cargo; import `Client` and the generated operation parameter struct, then call `client.eventbrite.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
