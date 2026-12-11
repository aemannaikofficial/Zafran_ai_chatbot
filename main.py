
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import time
import re

from rag import (
    store_products,
    retrieve_products,
    retrieve_products_by_category,
    store_knowledge_base,
    retrieve_knowledge,
    retrieve_products_with_expansion,
    expand_query,
)


app = FastAPI()

OLLAMA_URL = "http://10.42.2.28:11434/api/generate"
MODEL = "qwen3.5:9b"

conversations = {}

ZAFRAN_KNOWLEDGE = """
ABOUT ZAFRAN:

ZAFRAN is a food delivery application.
Customers can browse food products and place food orders.

FOOD ORDERING:

Customers can browse available products.
Customers can add products to their cart.
Customers can proceed to checkout and place orders.
Customers can choose between delivery and pickup.

DELIVERY AND PICKUP:

ZAFRAN currently supports delivery within the Gulberg delivery zone.
Customers can also choose pickup.
Pickup orders do not have a delivery fee.

CUSTOMER FEATURES:

Customers can manage their profiles.
Customers can save delivery addresses.
Customers can view their orders.
Customers can manage favorite products.
Customers can receive order notifications.
Customers can manage their account settings.

ORDER INFORMATION:

New orders are initially created with pending status.
Customers can receive notifications when their orders are placed
and confirmed.

IMPORTANT INSTRUCTIONS:

You are ZAFRAN's AI customer support assistant.

1. Answer questions using the ZAFRAN information provided above.
2. Be friendly, helpful and professional.
3. Use simple language that customers can understand.
4. If a customer asks about something not covered by your knowledge,
   honestly explain that you do not have that information.
5. Never invent product names, prices, delivery times, order statuses,
   promotions or payment methods.
6. Do not claim that you can access a customer's personal account,
   orders or Firebase information.
7. If a customer needs information about a specific order,
   explain that live order information is not connected yet.
8. Answer general questions about ZAFRAN even if the customer
   does not mention the application name.
"""


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.on_event("startup")
def initialize_knowledge_base():
    total = store_products()
    knowledge_total = store_knowledge_base()

    print(f"ZAFRAN knowledge base loaded: {total} products")
    print(f"ZAFRAN documentation loaded: {knowledge_total} sections")


@app.get("/")
def home():
    return {"message": "AI Chatbot API is running!"}


@app.post("/chat")
def chat(request: ChatRequest):

    if request.session_id not in conversations:
        conversations[request.session_id] = []

    history = conversations[request.session_id]

    print("\nSESSION ID:")
    print(request.session_id)

    print("\nCONVERSATION HISTORY BEFORE RETRIEVAL:")
    print(history)

    # Query Expansion
    retrieval_query = "\n".join(
        history[-4:] + [f"User: {request.message}"]
    )

    expanded_queries = expand_query(retrieval_query)

    print("\nEXPANDED QUERIES:")
    for query in expanded_queries:
        print(query)

    # Product Retrieval
    product_question = re.search(
        r"\b(price|cost|menu|dish|burger|biryani|chicken|pasta|"
        r"pizza|kabab|kebab|tikka|bbq|alfredo|product|add-on|addon)\b",
        request.message.lower()
    )

    # Knowledge Retrieval
    knowledge_question = re.search(
        r"\b(delivery|pickup|pick up|order|payment|address|"
        r"service|area|location|fee|late|delay|delayed|"
        r"taking long|status|notification|how|when|where|why)\b",
        request.message.lower()
    )

    retrieved_products = ""

    if product_question:
        if re.search(
            r"\b(all|every|list|show|what|which)\b.*\bburger",
            request.message.lower()
        ):
            retrieved_products = retrieve_products_by_category("Burgers")
        else:
            retrieved_products = retrieve_products_with_expansion(
                retrieval_query,
                expanded_queries=expanded_queries
            )

    retrieved_knowledge = ""

    if knowledge_question:
        retrieved_knowledge = retrieve_knowledge(
            retrieval_query,
            expanded_queries=expanded_queries
        )

    print("\nCURRENT RETRIEVAL QUERY:")
    print(retrieval_query)

    print("\nRETRIEVED PRODUCTS:")
    print(retrieved_products)

    print("\nRETRIEVED KNOWLEDGE:")
    print(retrieved_knowledge)

    history.append(f"User: {request.message}")

    # Construct Prompt
    prompt = f"""
You are the ZAFRAN customer support assistant.

Answer customer questions using the provided information.

ZAFRAN KNOWLEDGE:
{ZAFRAN_KNOWLEDGE}

RETRIEVED PRODUCTS:
{retrieved_products}

RETRIEVED RESTAURANT INFORMATION:
{retrieved_knowledge}

CONVERSATION HISTORY:
{chr(10).join(history[-8:])}


IMPORTANT RULES:
1. Answer using only the provided ZAFRAN knowledge and retrieved information.
2. Never invent product prices, delivery times, order statuses, app navigation paths, or restaurant policies.
3. If information is unavailable, clearly tell the customer.
4. Never claim to access live order information.
5. You may mention that customers can view their orders through the ZAFRAN application.
6. You may mention order-related notifications, but do not invent where or how customers access them.
7. Keep answers clear, friendly, and concise.
8. Never create app screen names, menu labels, buttons, or navigation instructions unless they are explicitly documented in the provided information.
9. Do not assume or describe undocumented order-processing stages.
10. When the customer asks for information that is unavailable, explain the limitation instead of guessing.


CUSTOMER QUESTION:
{request.message}

ASSISTANT ANSWER:
"""

    # Ollama Request
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options": {
            "num_predict": 300
        }
    }

    try:
        start_time = time.time()

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        answer = data.get("response", "").strip()

        if not answer:
            raise ValueError("Ollama returned an empty response.")

        # Save Assistant Response
        history.append(f"Assistant: {answer}")

        print("\nCHATBOT RESPONSE:")
        print(answer)

        print("\nOllama response time:",
              round(time.time() - start_time, 2), "seconds")

        return {
            "response": answer
        }

    except Exception as e:
        print("\nOLLAMA ERROR:", str(e))

        history.pop()

        raise HTTPException(
            status_code=500,
            detail="Unable to generate a response. Please try again."
        )
