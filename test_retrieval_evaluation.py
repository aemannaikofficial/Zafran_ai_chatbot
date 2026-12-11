
from rag import collection, expand_query

question = "Why is my food delivery taking so long?"

print("\nORIGINAL QUESTION:")
print(question)

expanded_queries = expand_query(question)

all_queries = [question] + expanded_queries

print("\nBASIC RETRIEVAL")
basic_results = collection.query(
    query_texts=[question],
    n_results=8,
    where={"type": "knowledge"},
    include=["documents", "metadatas", "distances"]
)

basic_documents = {}

for i, doc in enumerate(basic_results["documents"][0]):
    doc_id = basic_results["ids"][0][i]
    metadata = basic_results["metadatas"][0][i]
    distance = basic_results["distances"][0][i]

    basic_documents[doc_id] = doc

    print(f"\nDocument ID: {doc_id}")
    print(f"Metadata: {metadata}")
    print(f"Distance: {distance:.4f}")
    print(f"Content: {doc}")

print("\nMULTI-QUERY RETRIEVAL")

multi_documents = {}

for query in all_queries:
    print(f"\nSearching: {query}")

    results = collection.query(
        query_texts=[query],
        n_results=2,
        where={"type": "knowledge"},
        include=["documents", "metadatas", "distances"]
    )

    for i, doc in enumerate(results["documents"][0]):
        doc_id = results["ids"][0][i]

        if doc_id not in multi_documents:
            multi_documents[doc_id] = doc

            print(f"\nDocument ID: {doc_id}")
            print(f"Metadata: {results['metadatas'][0][i]}")
            print(f"Distance: {results['distances'][0][i]:.4f}")
            print(f"Content: {doc}")

print("\nRETRIEVAL COUNTS")
print("Basic retrieval:", len(basic_documents))
print("Multi-query retrieval:", len(multi_documents))

print("\nALL KNOWLEDGE BASE DOCUMENTS")

all_knowledge = collection.get(
    where={"type": "knowledge"},
    include=["documents", "metadatas"]
)

for i, doc in enumerate(all_knowledge["documents"]):
    print(f"\nDocument ID: {all_knowledge['ids'][i]}")
    print(f"Metadata: {all_knowledge['metadatas'][i]}")
    print(f"Content: {doc}")
