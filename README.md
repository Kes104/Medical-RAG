## Medical-RAG
AI-Powered Medical Question Answering using Retrieval-Augmented Generation

Medical-RAG is a privacy-preserving, retrieval-augmented generation (RAG) system designed to answer medical questions accurately and contextually using verified medical documents.
The system combines domain-specific embeddings, a local large language model, and a vector database to minimize hallucinations and ensure reliable responses.

## Project Overview

Traditional LLMs can hallucinate, which is risky in medical applications.
Medical-RAG addresses this by grounding responses strictly in retrieved medical documents instead of relying on the LLM’s internal knowledge.

Key design goals:

Accuracy through retrieval-based grounding

Privacy via local LLM inference

Reduced hallucinations through controlled context injection

## Architecture Overview

Medical documents are ingested and converted into embeddings

Embeddings are stored in a Qdrant vector database

User queries are embedded and matched using similarity search

Retrieved medical context is passed to a local LLM (Meditron 7B)

The LLM generates answers only from retrieved evidence

Key Features

✅ Retrieval-Augmented Generation (RAG) pipeline
✅ Medical-domain embeddings using PubMedBERT
✅ Local LLM inference using Meditron 7B (GGUF)
✅ Privacy-preserving, offline-capable architecture
✅ Vector similarity search with Qdrant
✅ FastAPI-based web interface
✅ Reduced hallucinations via controlled retrieval

## Tech Stack
Core AI / ML

Meditron 7B (GGUF) – Domain-specific medical LLM
PubMedBERT embeddings – Medical-text–optimized embeddings
RAG & Data Layer
Qdrant – Vector database for similarity search
LangChain – RAG pipeline orchestration
Backend
FastAPI – API and web interface
CTransformers – Local GGUF model inference

## System Components

Component	Description
Document Ingestion	Parses PDFs, chunks text, generates embeddings
Vector Store	Stores embeddings and metadata in Qdrant
Retriever	Finds top-K relevant medical passages
Generator	Local LLM generates context-aware answers
Web API	FastAPI interface for user interaction
Model & Embeddings
Local LLM

Model: Meditron 7B
Format: GGUF (.gguf)
Inference: Local, offline, privacy-safe

Embeddings
Model: NeuML/pubmedbert-base-embeddings
Optimized for medical terminology and semantics
Responsible AI & Safety
LLM responses are restricted to retrieved context
No retrieval → no answer
Low-temperature generation to reduce randomness
Designed to minimize medical hallucinations

⚠️ This system is intended for informational purposes only and does not provide medical advice.

## Prerequisites

Python 3.8+
Qdrant running locally (localhost:6333)
Local GGUF model file:
meditron-7b.Q4_K_M.gguf

## Installation & Setup

Clone the repository
git clone https://github.com/Kes104/Medical-RAG.git
cd Medical-RAG

Install dependencies
pip install -r req.txt

Run Qdrant
docker run -p 6333:6333 qdrant/qdrant

Download the LLM
mkdir models
# Place meditron-7b.Q4_K_M.gguf inside models/

Usage
1. Ingest Medical Documents

Place medical PDFs inside the data/ directory and run:

python ingest.py

This step:

Splits documents into chunks
Generates embeddings
Indexes them into Qdrant

2. Run the Application
uvicorn rag:app --reload

Access the web interface at:

http://localhost:8000

3. Test Retrieval (Optional)
python retriever.py

## Project Structure

Medical-RAG/
│
├── ingest.py        # PDF ingestion & embedding pipeline
├── rag.py           # FastAPI app + RAG logic
├── retriever.py     # Retrieval testing utility
├── templates/       # Web UI templates
├── data/            # Medical PDF documents
├── models/          # Local LLM (user-provided)
├── req.txt          # Python dependencies

What This Project Demonstrates

- Practical Retrieval-Augmented Generation (RAG) for document-grounded question answering
- End-to-end PDF document ingestion and embedding pipeline
- Vector database–driven semantic search using Qdrant
- Local LLM inference with a GGUF model for privacy-preserving deployment
- Embedding-based similarity retrieval for contextual answer generation
- FastAPI-based backend and web interface for interactive querying
- Modular ML system design separating ingestion, retrieval, and generation logic
