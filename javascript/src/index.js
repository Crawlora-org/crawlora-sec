import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SecClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-sec-js/0.1.0" });
    this["companyIntelligence"] = (...args) => this.request("sec-company-intelligence", ...args);
    this["companySearch"] = (...args) => this.request("sec-company-search", ...args);
    this["companySubmissions"] = (...args) => this.request("sec-company-submissions", ...args);
    this["filing"] = (...args) => this.request("sec-filing", ...args);
    this["filingSections"] = (...args) => this.request("sec-filing-sections", ...args);
    this["financials"] = (...args) => this.request("sec-financials", ...args);
    this["frames"] = (...args) => this.request("sec-frames", ...args);
    this["fullTextSearch"] = (...args) => this.request("sec-full-text-search", ...args);
    this["insider"] = (...args) => this.request("sec-insider", ...args);
    this["institutionalHoldings"] = (...args) => this.request("sec-institutional-holdings", ...args);
  }
}

export { SecClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SecClient;
