import re
from langchain_core.documents import Document

def clean_text(text: str) -> str:
    text = re.sub(r"\n{2,}", "\n", text) # TO REMOVE MULTIPLE NEWLINES.
    text = re.sub(r"-\n", "", text) # TO FIX HYPENETED TEXT.
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text) # FOR PARAGRAPH CONTIUITY, BY REMOVING SINGLE LINES.
    text = re.sub(r"\s{2,}", " ", text) # TO NORMALIZE text.
    return text.strip()
def clean_documents(documents):
    cleaned_docs = []
    for doc in documents:
        if not doc.page_content:   #skipp empty pages
            
            continue

        cleaned_text = clean_text(doc.page_content)

        if cleaned_text.strip():  # extra safety
            cleaned_docs.append(
                Document(
                    page_content=cleaned_text,
                    metadata=doc.metadata
                )
            )
    return cleaned_docs

