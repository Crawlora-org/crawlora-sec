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

export class SecClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companyIntelligence(params?: OperationParamsMap["sec-company-intelligence"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companySearch(params: OperationParamsMap["sec-company-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companySubmissions(params?: OperationParamsMap["sec-company-submissions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filing(params: OperationParamsMap["sec-filing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filingSections(params: OperationParamsMap["sec-filing-sections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  financials(params?: OperationParamsMap["sec-financials"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  frames(params: OperationParamsMap["sec-frames"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fullTextSearch(params: OperationParamsMap["sec-full-text-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  insider(params?: OperationParamsMap["sec-insider"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  institutionalHoldings(params: OperationParamsMap["sec-institutional-holdings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companyIntelligence(params?: OperationParamsMap["sec-company-intelligence"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companySearch(params: OperationParamsMap["sec-company-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companySubmissions(params?: OperationParamsMap["sec-company-submissions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filing(params: OperationParamsMap["sec-filing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filingSections(params: OperationParamsMap["sec-filing-sections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  financials(params?: OperationParamsMap["sec-financials"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  frames(params: OperationParamsMap["sec-frames"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fullTextSearch(params: OperationParamsMap["sec-full-text-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  insider(params?: OperationParamsMap["sec-insider"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  institutionalHoldings(params: OperationParamsMap["sec-institutional-holdings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  companyIntelligence(...args: OperationRequestArgs<"sec-company-intelligence">): Promise<OperationResponseMap["sec-company-intelligence"]>;
  companySearch(...args: OperationRequestArgs<"sec-company-search">): Promise<OperationResponseMap["sec-company-search"]>;
  companySubmissions(...args: OperationRequestArgs<"sec-company-submissions">): Promise<OperationResponseMap["sec-company-submissions"]>;
  filing(...args: OperationRequestArgs<"sec-filing">): Promise<OperationResponseMap["sec-filing"]>;
  filingSections(...args: OperationRequestArgs<"sec-filing-sections">): Promise<OperationResponseMap["sec-filing-sections"]>;
  financials(...args: OperationRequestArgs<"sec-financials">): Promise<OperationResponseMap["sec-financials"]>;
  frames(...args: OperationRequestArgs<"sec-frames">): Promise<OperationResponseMap["sec-frames"]>;
  fullTextSearch(...args: OperationRequestArgs<"sec-full-text-search">): Promise<OperationResponseMap["sec-full-text-search"]>;
  insider(...args: OperationRequestArgs<"sec-insider">): Promise<OperationResponseMap["sec-insider"]>;
  institutionalHoldings(...args: OperationRequestArgs<"sec-institutional-holdings">): Promise<OperationResponseMap["sec-institutional-holdings"]>;
}
export { SecClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SecClient;
