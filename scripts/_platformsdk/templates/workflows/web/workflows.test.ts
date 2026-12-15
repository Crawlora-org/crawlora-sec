import { Client, crawlAndWait, scrapeBatch } from "../src/index.js";

declare const client: Client;
void crawlAndWait(client, { url: "https://example.com", limits: { max_credits: 5 } });
// @ts-expect-error Crawl submissions require a credit cap.
void crawlAndWait(client, { url: "https://example.com" });
void scrapeBatch(client, ["https://example.com"], { options: { formats: ["markdown"] } });
