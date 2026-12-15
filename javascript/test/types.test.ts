import { EventbriteClient } from "../src/index.js";

const client = new EventbriteClient({ apiKey: "test-key" });
void client.collection({"collection": "sample"});
void client.request("eventbrite-collection", {"collection": "sample"});
const streamResponse: Promise<Response> = client.request("eventbrite-collection", {"collection": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("eventbrite-collection", {"collection": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collection({"collection": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("eventbrite-collection", {"collection": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("eventbrite-collection", {"collection": "sample"}, { responseType: "text" });
void rawText;


void client.locations();
void client.request("eventbrite-locations");
// @ts-expect-error The selected operation requires its documented params.
void client.collection();
