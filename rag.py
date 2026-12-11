
import json
import chromadb
import re
import requests
OLLAMA_URL = "http://10.42.2.28:11434/api/generate"

MODEL = "qwen3.5:9b"
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="zafran_products"
)


def validate_expanded_queries(question, expanded_queries):

    validated_queries = []
    rejected_queries = []

    unsupported_terms = [
        "traffic",
        "high demand",
        "busy restaurant",
        "driver delay",
        "real-time",
        "live tracking",
        "live delivery location",
        "current delivery location",
        "gps tracking",
        "driver's location",
        "what caused",
        "causes of delay",
        "reasons for delay",
        "delay in my recent order preparation",
        "meal has been prepared",
        "preparation confirmed",
        "ready for pickup",
        "ready for delivery"
    ]

    for query in expanded_queries:

        query = query.strip()

        if not query:
            continue

        query_lower = query.lower()

        if any(term in query_lower for term in unsupported_terms):
            rejected_queries.append(query)
        else:
            validated_queries.append(query)

    print("\nQUERY VALIDATION:")

    for query in validated_queries:
        print("ACCEPTED:", query)

    for query in rejected_queries:
        print("REJECTED:", query)

    print("\nAccepted queries:", len(validated_queries))
    print("Rejected queries:", len(rejected_queries))

    return validated_queries


def expand_query(question):

    prompt = f"""
You are an advanced search query expansion assistant
for the ZAFRAN restaurant knowledge base.

Generate exactly 3 alternative search queries
for the following user question.

Your goal is to improve document retrieval, not to answer
the user's question.

Follow these rules:

1. Preserve the user's original intent.
2. Use different wording and relevant synonyms.
3. Explore different aspects of the same question
   when they could help retrieve relevant knowledge.
4. Think about relevant restaurant knowledge base topics,
   such as ordering, order status, tracking, notifications,
   delivery, pickup, payments, menu, prices, and policies.
5. Do not introduce unrelated topics.
6. Keep every alternative directly connected to
   the original question.


7. Do not speculate about why an order is delayed.
8. Do not assume that live tracking, exact delivery times,
   preparation updates, or driver location services exist.
9. Focus on information explicitly documented in the
   ZAFRAN knowledge base.
10. For delivery-related questions, prioritize:
    - How customers check order status.
    - Order confirmation and notification information.
    - ZAFRAN delivery policies.
    - Whether estimated preparation and delivery times
      are documented or require confirmation.
11. Generate search queries that help retrieve information.
    Do not assume the answer to the user's question.

Return exactly 3 queries.
Write each query on a separate line.
Do not include numbering, bullets, or explanations.

Original question: {question}
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "think": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=125
    )

    response.raise_for_status()

    data = response.json()

    expanded_queries = data["response"].strip().split("\n")

    expanded_queries = validate_expanded_queries(
        question,
        expanded_queries
    )

    print("\nVALIDATED EXPANDED QUERIES:")
    for query in expanded_queries:
        print(query)

    return expanded_queries


def store_products():
    with open("knowledge_base/zafran_products.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    documents = []
    ids = []
    metadatas = []

    for index, product in enumerate(data["products"], start=1):
        name = product.get("name") or "Unknown product"
        category = product.get("category") or "Not provided"
        price = product.get("price")
        rating = product.get("rating")
        description = product.get("description") or "Not provided"
        addons = product.get("addons") or []

        price_text = (
            f"{price} {data['currency']}"
            if price is not None
            else "Not confirmed"
        )

        rating_text = (
            str(rating)
            if rating is not None
            else "Not provided"
        )

        product_text = f"""
Product: {name}
Category: {category}
Price: {price_text}
Rating: {rating_text}
Description: {description}

Available Add-ons:
"""

        for addon in addons:
            addon_name = addon.get("name", "Unknown add-on")
            addon_price = addon.get("price")

            if addon_price is not None:
                product_text += f"{addon_name}: {addon_price} {data['currency']}\n"
            else:
                product_text += f"{addon_name}: Price not provided\n"

        price_note = product.get("price_note")
        if price_note:
            product_text += f"\nPrice note: {price_note}\n"

        documents.append(product_text)
        ids.append(f"product_{index}")

        metadatas.append({
            "name": name,
            "category": category,
            "type": "product"
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return len(documents)


def retrieve_products(question, limit=3):

    results = collection.query(
        query_texts=[question],
        n_results=limit,
        where={"type": "product"}
    )

    documents = results["documents"][0]

    return "\n\n".join(documents)


def retrieve_products_with_expansion(question, expanded_queries=None, limit=3):

    if expanded_queries is None:
        expanded_queries = expand_query(question)

    all_queries = [question] + expanded_queries

    all_documents = []

    for query in all_queries:

        results = collection.query(
            query_texts=[query],
            n_results=limit,
            where={"type": "product"}
        )

        documents = results["documents"][0]

        all_documents.extend(documents)

    unique_documents = list(dict.fromkeys(all_documents))

    return "\n\n".join(unique_documents)


def retrieve_products_by_category(category):
    results = collection.get(
        where={
            "$and": [
                {"type": "product"},
                {"category": category}
            ]
        },
        include=["documents"]
    )

    documents = results["documents"]

    return "\n\n".join(documents)


def retrieve_knowledge(question, expanded_queries=None, limit=2):

    if expanded_queries is None:
        expanded_queries = expand_query(question)

    all_queries = [question] + expanded_queries

    all_documents = []

    for query in all_queries:

        results = collection.query(
            query_texts=[query],
            n_results=limit,
            where={"type": "knowledge"}
        )

        documents = results["documents"][0]

        all_documents.extend(documents)

    unique_documents = list(dict.fromkeys(all_documents))

    return "\n\n".join(unique_documents)


def store_knowledge_base():
    with open(
        "docs/zafran_knowledge_base.md",
        "r",
        encoding="utf-8"
    ) as file:
        content = file.read()
# split the content into sections based on the '##' headings
    sections = re.split(
        # regular expression regex staring with '##' at the beginning of a line
        r"(?m)(?=^##\s)",
        content
    )

    chunks = [
        section.strip()  # removes unnecessary whitespace from the beginning and end of each section
        for section in sections
        if section.strip()
    ]

    collection.delete(
        where={"type": "knowledge"}
    )

    documents = []
    ids = []
    metadatas = []

    for index, chunk in enumerate(chunks, start=1):
        documents.append(chunk)
        ids.append(f"knowledge_{index}")
        metadatas.append({
            "source": "zafran_knowledge_base",
            "type": "knowledge"
        })

    collection.upsert(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )

    return len(chunks)
