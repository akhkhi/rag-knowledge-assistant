from rag.rag_chain import run_rag

query = "Explain the Layer 2 blockchain architecture used in the project"

answer, sources = run_rag(query)

print("\nANSWER:\n")
print(answer)

print("\nSOURCES:\n")
for i, doc in enumerate(sources, start=1):
    print(f"[{i}] Page {doc.metadata.get('page')}")
