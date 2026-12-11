
import json

with open("knowledge_base/zafran_products.json", "r", encoding="utf-8") as file:
    data = json.load(file)

documents = []

for product in data["products"]:

    product_text = f"""
Product: {product["name"]}
Category: {product["category"]}
Price: {product["price"]} {data["currency"]}
Rating: {product["rating"]}
Description: {product["description"]}
"""

    product_text += "\nAvailable Add-ons:\n"

    for addon in product["addons"]:
        product_text += f'{addon["name"]}: {addon["price"]} {data["currency"]}\n'

    documents.append(product_text)

for document in documents:
    print(document)
    print("-----------------------------")
