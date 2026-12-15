import { SecClient } from "../src/index.js";

const client = new SecClient({ apiKey: "test-key" });
void client.companySearch({"q": "sample"});
void client.request("sec-company-search", {"q": "sample"});
const streamResponse: Promise<Response> = client.request("sec-company-search", {"q": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("sec-company-search", {"q": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.companySearch({"q": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("sec-company-search", {"q": "sample", "limit": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("sec-company-search", {"q": "sample"}, { responseType: "text" });
void rawText;


void client.companyIntelligence();
void client.request("sec-company-intelligence");
// @ts-expect-error The selected operation requires its documented params.
void client.companySearch();
