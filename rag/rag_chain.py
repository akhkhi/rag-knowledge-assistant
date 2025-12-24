from retrieval.retriever import load_retriever
from llm.local_llm import load_local_llm
from rag.prompt import RAG_PROMPT

def run_rag(query: str):
    retriever = load_retriever(k=4)
    llm = load_local_llm()

    docs = retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in docs)

    response = llm.invoke(
        RAG_PROMPT.format(
            context=context,
            question=query
        )
    )

    return response, docs
