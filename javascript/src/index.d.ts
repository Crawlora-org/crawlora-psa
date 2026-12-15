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

export class PSAClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autographfactsCategories(params?: OperationParamsMap["psa-autographfacts-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autographfactsGallery(params: OperationParamsMap["psa-autographfacts-gallery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autographfactsSubject(params: OperationParamsMap["psa-autographfacts-subject"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autographfactsSubjects(params: OperationParamsMap["psa-autographfacts-subjects"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardfactsCard(params: OperationParamsMap["psa-cardfacts-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardfactsCategories(params?: OperationParamsMap["psa-cardfacts-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardfactsChecklist(params: OperationParamsMap["psa-cardfacts-checklist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardfactsPopulation(params: OperationParamsMap["psa-cardfacts-population"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardfactsSets(params: OperationParamsMap["psa-cardfacts-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  certLookup(params: OperationParamsMap["psa-cert-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuideCategories(params?: OperationParamsMap["psa-price-guide-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuideSearch(params: OperationParamsMap["psa-price-guide-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuideSet(params: OperationParamsMap["psa-price-guide-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuideSets(params: OperationParamsMap["psa-price-guide-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  probatfactsCategories(params?: OperationParamsMap["psa-probatfacts-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  probatfactsGallery(params: OperationParamsMap["psa-probatfacts-gallery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  probatfactsSubject(params: OperationParamsMap["psa-probatfacts-subject"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  probatfactsSubjects(params: OperationParamsMap["psa-probatfacts-subjects"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsCategories(params?: OperationParamsMap["psa-ticketfacts-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsGallery(params: OperationParamsMap["psa-ticketfacts-gallery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsPopulation(params: OperationParamsMap["psa-ticketfacts-population"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsPrices(params: OperationParamsMap["psa-ticketfacts-prices"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsSubject(params: OperationParamsMap["psa-ticketfacts-subject"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ticketfactsSubjects(params: OperationParamsMap["psa-ticketfacts-subjects"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autographfactsCategories(params?: OperationParamsMap["psa-autographfacts-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autographfactsGallery(params: OperationParamsMap["psa-autographfacts-gallery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autographfactsSubject(params: OperationParamsMap["psa-autographfacts-subject"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autographfactsSubjects(params: OperationParamsMap["psa-autographfacts-subjects"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardfactsCard(params: OperationParamsMap["psa-cardfacts-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardfactsCategories(params?: OperationParamsMap["psa-cardfacts-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardfactsChecklist(params: OperationParamsMap["psa-cardfacts-checklist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardfactsPopulation(params: OperationParamsMap["psa-cardfacts-population"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardfactsSets(params: OperationParamsMap["psa-cardfacts-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  certLookup(params: OperationParamsMap["psa-cert-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuideCategories(params?: OperationParamsMap["psa-price-guide-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuideSearch(params: OperationParamsMap["psa-price-guide-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuideSet(params: OperationParamsMap["psa-price-guide-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuideSets(params: OperationParamsMap["psa-price-guide-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  probatfactsCategories(params?: OperationParamsMap["psa-probatfacts-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  probatfactsGallery(params: OperationParamsMap["psa-probatfacts-gallery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  probatfactsSubject(params: OperationParamsMap["psa-probatfacts-subject"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  probatfactsSubjects(params: OperationParamsMap["psa-probatfacts-subjects"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsCategories(params?: OperationParamsMap["psa-ticketfacts-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsGallery(params: OperationParamsMap["psa-ticketfacts-gallery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsPopulation(params: OperationParamsMap["psa-ticketfacts-population"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsPrices(params: OperationParamsMap["psa-ticketfacts-prices"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsSubject(params: OperationParamsMap["psa-ticketfacts-subject"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ticketfactsSubjects(params: OperationParamsMap["psa-ticketfacts-subjects"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  autographfactsCategories(...args: OperationRequestArgs<"psa-autographfacts-categories">): Promise<OperationResponseMap["psa-autographfacts-categories"]>;
  autographfactsGallery(...args: OperationRequestArgs<"psa-autographfacts-gallery">): Promise<OperationResponseMap["psa-autographfacts-gallery"]>;
  autographfactsSubject(...args: OperationRequestArgs<"psa-autographfacts-subject">): Promise<OperationResponseMap["psa-autographfacts-subject"]>;
  autographfactsSubjects(...args: OperationRequestArgs<"psa-autographfacts-subjects">): Promise<OperationResponseMap["psa-autographfacts-subjects"]>;
  cardfactsCard(...args: OperationRequestArgs<"psa-cardfacts-card">): Promise<OperationResponseMap["psa-cardfacts-card"]>;
  cardfactsCategories(...args: OperationRequestArgs<"psa-cardfacts-categories">): Promise<OperationResponseMap["psa-cardfacts-categories"]>;
  cardfactsChecklist(...args: OperationRequestArgs<"psa-cardfacts-checklist">): Promise<OperationResponseMap["psa-cardfacts-checklist"]>;
  cardfactsPopulation(...args: OperationRequestArgs<"psa-cardfacts-population">): Promise<OperationResponseMap["psa-cardfacts-population"]>;
  cardfactsSets(...args: OperationRequestArgs<"psa-cardfacts-sets">): Promise<OperationResponseMap["psa-cardfacts-sets"]>;
  certLookup(...args: OperationRequestArgs<"psa-cert-lookup">): Promise<OperationResponseMap["psa-cert-lookup"]>;
  priceGuideCategories(...args: OperationRequestArgs<"psa-price-guide-categories">): Promise<OperationResponseMap["psa-price-guide-categories"]>;
  priceGuideSearch(...args: OperationRequestArgs<"psa-price-guide-search">): Promise<OperationResponseMap["psa-price-guide-search"]>;
  priceGuideSet(...args: OperationRequestArgs<"psa-price-guide-set">): Promise<OperationResponseMap["psa-price-guide-set"]>;
  priceGuideSets(...args: OperationRequestArgs<"psa-price-guide-sets">): Promise<OperationResponseMap["psa-price-guide-sets"]>;
  probatfactsCategories(...args: OperationRequestArgs<"psa-probatfacts-categories">): Promise<OperationResponseMap["psa-probatfacts-categories"]>;
  probatfactsGallery(...args: OperationRequestArgs<"psa-probatfacts-gallery">): Promise<OperationResponseMap["psa-probatfacts-gallery"]>;
  probatfactsSubject(...args: OperationRequestArgs<"psa-probatfacts-subject">): Promise<OperationResponseMap["psa-probatfacts-subject"]>;
  probatfactsSubjects(...args: OperationRequestArgs<"psa-probatfacts-subjects">): Promise<OperationResponseMap["psa-probatfacts-subjects"]>;
  ticketfactsCategories(...args: OperationRequestArgs<"psa-ticketfacts-categories">): Promise<OperationResponseMap["psa-ticketfacts-categories"]>;
  ticketfactsGallery(...args: OperationRequestArgs<"psa-ticketfacts-gallery">): Promise<OperationResponseMap["psa-ticketfacts-gallery"]>;
  ticketfactsPopulation(...args: OperationRequestArgs<"psa-ticketfacts-population">): Promise<OperationResponseMap["psa-ticketfacts-population"]>;
  ticketfactsPrices(...args: OperationRequestArgs<"psa-ticketfacts-prices">): Promise<OperationResponseMap["psa-ticketfacts-prices"]>;
  ticketfactsSubject(...args: OperationRequestArgs<"psa-ticketfacts-subject">): Promise<OperationResponseMap["psa-ticketfacts-subject"]>;
  ticketfactsSubjects(...args: OperationRequestArgs<"psa-ticketfacts-subjects">): Promise<OperationResponseMap["psa-ticketfacts-subjects"]>;
}
export { PSAClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default PSAClient;
