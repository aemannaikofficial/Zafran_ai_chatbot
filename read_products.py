
import json

with open("knowledge_base/zafran_products.json", "r", encoding="utf-8") as file:
    data = json.load(file)

for product in data["products"]:

    print("\nProduct:", product["name"])
    print("Price: PKR", product["price"])

    print("Available Add-ons:")

    for addon in product["addons"]:
        print("-", addon["name"], "PKR", addon["price"])
