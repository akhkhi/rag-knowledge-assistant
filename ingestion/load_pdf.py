from langchain_community.document_loaders import PyPDFLoader

def load_report(pdf_path):
    loader =PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents

if __name__ == "__main__":
    docs = load_report("/home/aki/rag-knowledge-assistant/data/raw/report.pdf")
    print(f"Loaded {len(docs)} pages")
    print(docs[0].page_content[:500])