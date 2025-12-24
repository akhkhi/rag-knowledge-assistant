# RAG Knowledge Assistant

## Project Overview

RAG Knowledge Assistant is a **Retrieval-Augmented Generation (RAG) system** designed to answer user questions by retrieving relevant information from a document corpus and generating **grounded, context-aware responses**.

The focus of this project is not just answer generation, but **building a clean, modular, and interview-ready GenAI pipeline** that emphasizes retrieval quality, grounding, and system design best practices.

---

## Architecture Overview

```
User Query
   ↓
Retriever (Vector Database)
   ↓
Relevant Document Chunks
   ↓
Grounded Prompt Construction
   ↓
Language Model (LLM)
   ↓
Final Answer
```

Each component is modular and can be independently improved or replaced.

---

## Detailed Pipeline Explanation

### 1. Document Ingestion

* Source documents are loaded page-by-page from PDFs
* Page numbers are preserved as metadata for traceability
* Non-text or empty pages are safely ignored

---

### 2. Text Preprocessing

* PDF artifacts such as broken line breaks and hyphenated words are cleaned
* Excess whitespace is normalized
* Only meaningful textual content is retained

This step ensures higher-quality embeddings and better retrieval accuracy.

---

### 3. Chunking

* Cleaned text is split into **semantically meaningful chunks**
* Recursive chunking is used instead of fixed-size splitting
* Chunk size and overlap are tuned to balance context and precision

Metadata (such as page numbers) is preserved across all chunks.

---

### 4. Embeddings

* Each chunk is converted into a dense vector representation
* Local, open-source embedding models are used
* Embeddings are generated once and reused

This enables fast and scalable semantic search.

---

### 5. Vector Storage

* Embeddings are stored in a persistent vector database (Chroma)
* The database is saved locally and reused across runs
* This avoids recomputing embeddings and improves performance

---

### 6. Retrieval

* User queries are embedded and matched against stored vectors
* Top-k most relevant chunks are retrieved using similarity search
* Retrieved chunks are manually verifiable and traceable via metadata

Retrieval quality is treated as the most critical part of the system.

---

### 7. Answer Generation (RAG)

* Retrieved chunks are injected into a grounded prompt
* The language model is instructed to answer **strictly from the provided context**
* If the answer is not present, the model is instructed to explicitly say so

This design significantly reduces hallucinations.

---

## How to Use the Project

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2. Run Embedding Pipeline (One-Time)

```bash
python -m embeddings.test_embeddings
```

This step creates and persists the vector database.

---

### 3. Test Retrieval

```bash
python -m retrieval.test_retrieval
```

This verifies that relevant document chunks are being retrieved.

---

### 4. Run RAG Pipeline

```bash
python -m rag.test_rag
```

This executes the full RAG flow: retrieval + answer generation.

---

## Design Highlights

* Modular, production-style project structure
* Model-agnostic design (local or hosted LLMs)
* Persistent vector storage
* Emphasis on retrieval quality and grounding

---

## Project Status

✔ End-to-end RAG pipeline implemented
✔ Retrieval validated
✔ Ready for extension and evaluation

---


