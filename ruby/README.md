# Crawlora Eventbrite API client for Ruby (`crawlora-eventbrite`)

This Ruby gem calls Crawlora's hosted Eventbrite API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering event search, collections, organizers, locations, and local things to do; it does not call or scrape Eventbrite directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-pricing)

## Install

```ruby
gem "crawlora-eventbrite"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/eventbrite"

client = Crawlora::Eventbrite::Client.new
result = client.request("eventbrite-locations", JSON.parse("{\"q\": \"New York\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Eventbrite::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Eventbrite API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-eventbrite) for account setup, the API operation reference, and release history.
