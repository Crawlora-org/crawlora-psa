import os

from crawlora_psa import PSAClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PSAClient(api_key=api_key) as client:
    price_guide_categories = client.price_guide_categories()
    print('price_guide_categories', price_guide_categories)
    cardfacts_categories = client.cardfacts_categories()
    print('cardfacts_categories', cardfacts_categories)
