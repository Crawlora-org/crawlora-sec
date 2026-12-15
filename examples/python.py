import os

from crawlora_sec import SecClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SecClient(api_key=api_key) as client:
    company_search = client.company_search(q='Apple', limit=3)
    print('company_search', company_search)
    company_submissions = client.company_submissions(ticker='AAPL', limit=3)
    print('company_submissions', company_submissions)
