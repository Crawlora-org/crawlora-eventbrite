import os

from crawlora_eventbrite import EventbriteClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with EventbriteClient(api_key=api_key) as client:
    locations = client.locations(q='New York')
    print('locations', locations)
    things_to_do = client.things_to_do(location='ny--new-york')
    print('things_to_do', things_to_do)
