from retrieval.retriever import load_retriever

# Loading retriever (local embeddings + Chroma)
retriever = load_retriever(k=4)

# example querey
query = "summirise the document"

results = retriever.invoke(query)


print(f"\nQuery: {query}")
print(f"Retrieved {len(results)} chunks\n")

for i, doc in enumerate(results, start=1):
    print("=" * 70)
    print(f"Result {i}")
    print("Metadata:", doc.metadata)
    print(doc.page_content[:600])
