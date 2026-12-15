import { SecClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SecClient({ apiKey });

  const companySearch = await client.companySearch({ q: "Apple", limit: 3 });
  console.log("companySearch", companySearch);
  const companySubmissions = await client.companySubmissions({ ticker: "AAPL", limit: 3 });
  console.log("companySubmissions", companySubmissions);
