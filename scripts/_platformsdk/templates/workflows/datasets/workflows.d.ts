import type { DatasetsClient } from "./index.js";

export type DatasetSearch = __DATASET_OPERATIONS__;
export type DatasetRow = Record<string, unknown>;
export type DatasetIdentity = string | number;
type DatasetFilters = Record<string, string | number | boolean>;
type Stream<T> = Iterable<T> | AsyncIterable<T>;

export interface DatasetCheckpoint {
  operation: DatasetSearch;
  query: DatasetFilters;
  position: string | number | null;
}
export interface DatasetPage {
  rows: DatasetRow[];
  checkpoint: DatasetCheckpoint;
  truncated: boolean;
}
export interface DatasetOptions {
  pageSize?: number;
  checkpoint?: DatasetCheckpoint;
  since?: readonly [filter: string, value: string];
  key?: string | ((row: DatasetRow) => DatasetIdentity);
  seenIds?: Iterable<DatasetIdentity>;
  signal?: AbortSignal;
}
export function datasetPages(client: DatasetsClient, operation: DatasetSearch, query?: DatasetFilters,
  options?: DatasetOptions): AsyncGenerator<DatasetPage>;
export function datasetRows(pages: Stream<DatasetPage>): AsyncGenerator<DatasetRow>;
export function datasetJsonl(rows: Stream<DatasetRow>): AsyncGenerator<string>;
export function datasetCsv(rows: Stream<DatasetRow>, columns: readonly string[],
  options?: { header?: boolean }): AsyncGenerator<string>;
