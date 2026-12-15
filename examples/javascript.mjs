import { EventbriteClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new EventbriteClient({ apiKey });

  const locations = await client.locations({ q: "New York" });
  console.log("locations", locations);
  const thingsToDo = await client.thingsToDo({ location: "ny--new-york" });
  console.log("thingsToDo", thingsToDo);
