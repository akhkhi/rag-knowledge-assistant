# COMPLETE CHUNKING PIPELINE
from ingestion.load_pdf import load_report      
from processing.CleanText import clean_documents
from chunking.chunk_documents import chunk_documents


docs = load_report("data/raw/report.pdf")
cleaned_docs = clean_documents(docs)
chunks = chunk_documents(cleaned_docs)

print(f"Cleaned pages: {len(cleaned_docs)}")
print(f"Generated chunks: {len(chunks)}")


for i in [0, len(chunks)//2, -1]:        # testing few chunks to check if chunking is working as intented
    print("\n" + "="*60)
    print(f"Chunk {i}")
    print(f"Metadata: {chunks[i].metadata}")
    print(chunks[i].page_content[:500])