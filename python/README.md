# crawlora-eventbrite — Eventbrite API client for Python

Python client for Crawlora's hosted Eventbrite API. It exposes 10 API endpoints covering event search, collections, organizers, locations, and local things to do. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-homepage); the package does not run a browser or scrape
Eventbrite locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Eventbrite or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-pricing)

## Install

```sh
python -m pip install crawlora-eventbrite
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=eventbrite-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_eventbrite import EventbriteClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with EventbriteClient(api_key=api_key) as client:
    result_1 = client.locations(q='New York')
    print(result_1)
    result_2 = client.things_to_do(location='ny--new-york')
    print(result_2)
```

The package also exports `Client` as an alias for `EventbriteClient`. Operation
methods are available directly in snake_case and through the `eventbrite`
group. The async package client is `AsyncEventbriteClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_eventbrite import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.locations(q='New York')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/examples/python.py) for a complete usage example.

## Supported Eventbrite API endpoints

This package exposes every route below through direct snake_case methods and the `eventbrite` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-eventbrite/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
