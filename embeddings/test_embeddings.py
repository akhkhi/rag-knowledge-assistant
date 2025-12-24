# complete pipeline to create vector store 
from dotenv import load_dotenv
load_dotenv()
from ingestion.load_pdf import load_report
from processing.CleanText import clean_documents
from chunking.chunk_documents import chunk_documents
from embeddings.embed_store import create_vector_store

docs = load_report("data/raw/report.pdf")
cleaned_docs = clean_documents(docs)
chunks = chunk_documents(cleaned_docs)

vectorstore = create_vector_store(chunks)

print("Vector store created and persisted successfully")
print(f"Total vectors stored: {vectorstore._collection.count()}")
