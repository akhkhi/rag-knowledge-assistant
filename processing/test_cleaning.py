from ingestion.load_pdf import load_report
from processing.CleanText import clean_documents

docs = load_report("/home/aki/rag-knowledge-assistant/data/raw/report.pdf")
cleaned_docs = clean_documents(docs)

print(  cleaned_docs[0].page_content[:800])