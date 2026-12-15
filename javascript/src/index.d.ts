import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class EventbriteClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["eventbrite-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["eventbrite-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  locations(params?: OperationParamsMap["eventbrite-locations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  organizer(params: OperationParamsMap["eventbrite-organizer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  organizerEvents(params: OperationParamsMap["eventbrite-organizer-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  organizers(params?: OperationParamsMap["eventbrite-organizers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pointOfInterest(params: OperationParamsMap["eventbrite-point-of-interest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pointsOfInterest(params?: OperationParamsMap["eventbrite-points-of-interest"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["eventbrite-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  thingsToDo(params: OperationParamsMap["eventbrite-things-to-do"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["eventbrite-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["eventbrite-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  locations(params?: OperationParamsMap["eventbrite-locations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  organizer(params: OperationParamsMap["eventbrite-organizer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  organizerEvents(params: OperationParamsMap["eventbrite-organizer-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  organizers(params?: OperationParamsMap["eventbrite-organizers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pointOfInterest(params: OperationParamsMap["eventbrite-point-of-interest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pointsOfInterest(params?: OperationParamsMap["eventbrite-points-of-interest"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["eventbrite-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  thingsToDo(params: OperationParamsMap["eventbrite-things-to-do"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  collection(...args: OperationRequestArgs<"eventbrite-collection">): Promise<OperationResponseMap["eventbrite-collection"]>;
  event(...args: OperationRequestArgs<"eventbrite-event">): Promise<OperationResponseMap["eventbrite-event"]>;
  locations(...args: OperationRequestArgs<"eventbrite-locations">): Promise<OperationResponseMap["eventbrite-locations"]>;
  organizer(...args: OperationRequestArgs<"eventbrite-organizer">): Promise<OperationResponseMap["eventbrite-organizer"]>;
  organizerEvents(...args: OperationRequestArgs<"eventbrite-organizer-events">): Promise<OperationResponseMap["eventbrite-organizer-events"]>;
  organizers(...args: OperationRequestArgs<"eventbrite-organizers">): Promise<OperationResponseMap["eventbrite-organizers"]>;
  pointOfInterest(...args: OperationRequestArgs<"eventbrite-point-of-interest">): Promise<OperationResponseMap["eventbrite-point-of-interest"]>;
  pointsOfInterest(...args: OperationRequestArgs<"eventbrite-points-of-interest">): Promise<OperationResponseMap["eventbrite-points-of-interest"]>;
  search(...args: OperationRequestArgs<"eventbrite-search">): Promise<OperationResponseMap["eventbrite-search"]>;
  thingsToDo(...args: OperationRequestArgs<"eventbrite-things-to-do">): Promise<OperationResponseMap["eventbrite-things-to-do"]>;
}
export { EventbriteClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default EventbriteClient;
