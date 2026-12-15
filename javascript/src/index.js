import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class EventbriteClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-eventbrite-js/0.1.0" });
    this["collection"] = (...args) => this.request("eventbrite-collection", ...args);
    this["event"] = (...args) => this.request("eventbrite-event", ...args);
    this["locations"] = (...args) => this.request("eventbrite-locations", ...args);
    this["organizer"] = (...args) => this.request("eventbrite-organizer", ...args);
    this["organizerEvents"] = (...args) => this.request("eventbrite-organizer-events", ...args);
    this["organizers"] = (...args) => this.request("eventbrite-organizers", ...args);
    this["pointOfInterest"] = (...args) => this.request("eventbrite-point-of-interest", ...args);
    this["pointsOfInterest"] = (...args) => this.request("eventbrite-points-of-interest", ...args);
    this["search"] = (...args) => this.request("eventbrite-search", ...args);
    this["thingsToDo"] = (...args) => this.request("eventbrite-things-to-do", ...args);
  }
}

export { EventbriteClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default EventbriteClient;
