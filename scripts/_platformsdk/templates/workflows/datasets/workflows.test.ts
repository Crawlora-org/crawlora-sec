import { Client, datasetPages, datasetRows, datasetCsv } from "../src/index.js";

declare const client: Client;
const pages = datasetPages(client, "datasets-x-users-search", {}, { key: "id" });
void datasetCsv(datasetRows(pages), ["id", "username"]);
// @ts-expect-error Only dataset search operation IDs are accepted.
void datasetPages(client, "web-scrape");
