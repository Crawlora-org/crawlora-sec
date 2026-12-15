import type { WebClient, CrawloraError } from "./index.js";
import type {
  ModelCrawlretrievalCrawlJobStatusDoc,
  ModelCrawlretrievalCrawlRequestDoc,
  ModelWebScrapeOption,
  ModelWebScrapeResult,
} from "./types.js";

export type CrawlState = NonNullable<ModelCrawlretrievalCrawlJobStatusDoc["state"]>;
export type CrawlStatus = Omit<ModelCrawlretrievalCrawlJobStatusDoc, "state"> & {
  state: Extract<CrawlState, "succeeded" | "failed" | "cancelled">;
};
export type CrawlRequest = Omit<ModelCrawlretrievalCrawlRequestDoc, "idempotency_key"> & {
  idempotency_key?: string;
};
export interface CrawlWaitOptions {
  timeout?: number;
  pollInterval?: number;
  maxRetries?: number;
  signal?: AbortSignal;
}
export type ScrapeBatchResult = { url: string; data: ModelWebScrapeResult } | { url: string; error: CrawloraError };
export function waitForCrawl(client: WebClient, jobId: string, options?: CrawlWaitOptions): Promise<CrawlStatus>;
export function crawlAndWait(client: WebClient, request: CrawlRequest, options?: CrawlWaitOptions): Promise<CrawlStatus>;
export function scrapeBatch(client: WebClient, urls: Iterable<string> | AsyncIterable<string>, options?: {
  concurrency?: number;
  options?: Omit<ModelWebScrapeOption, "url">;
  signal?: AbortSignal;
}): AsyncGenerator<ScrapeBatchResult>;
