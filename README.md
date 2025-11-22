# Medical-RAG

A Retrieval-Augmented Generation (RAG) system designed for medical question answering. This project uses a local LLM (Meditron 7B), PubMedBERT embeddings, and Qdrant vector database to provide accurate and context-aware answers from medical documents.

## Features

- **Document Ingestion**: Parses PDF documents and creates vector embeddings.
- **Vector Store**: Uses Qdrant for efficient similarity search.
- **Local LLM**: Utilizes `meditron-7b` via `ctransformers` for privacy-preserving, local inference.
- **Web Interface**: A FastAPI-based web UI for interacting with the system.
- **Custom Embeddings**: Uses `NeuML/pubmedbert-base-embeddings` specifically tuned for medical text.

## Prerequisites

- Python 3.8+
- [Qdrant](https://qdrant.tech/) running locally (default: `localhost:6333`)
- A local GGUF model file (specifically `meditron-7b.Q4_K_M.gguf`)

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd Medical-RAG
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r req.txt
    ```

3.  **Setup Qdrant:**
    Ensure you have a Qdrant instance running. You can run it using Docker:
    ```bash
    docker run -p 6333:6333 qdrant/qdrant
    ```

4.  **Download the Model:**
    Create a `models` directory and download the `meditron-7b.Q4_K_M.gguf` model into it.
    ```bash
    mkdir models
    # Download the model file and place it in models/ directory
    ```

## Usage

### 1. Ingest Data

Place your medical PDF documents in the `data/` directory. Then run the ingestion script to process the documents and populate the vector database:

```bash
python ingest.py
```
This will split the documents, generate embeddings, and store them in Qdrant.

### 2. Run the Web Application

Start the FastAPI server:

```bash
uvicorn rag:app --reload
```

Access the web interface at `http://localhost:8000`.

### 3. Test Retrieval (Optional)

You can test the retrieval component independently using:

```bash
python retriever.py
```

## Project Structure

- `ingest.py`: Script to load PDFs, create embeddings, and index them in Qdrant.
- `rag.py`: Main FastAPI application handling the RAG pipeline and web interface.
- `retriever.py`: Utility script to test the retrieval logic.
- `templates/`: Contains the HTML templates for the web UI.
- `data/`: Directory to store input PDF documents.
- `models/`: Directory to store the local LLM model (user created).
- `req.txt`: Python dependencies.

## Technologies Used

- **LangChain**: Framework for LLM applications.
- **FastAPI**: Web framework for the API and UI.
- **Qdrant**: Vector database.
- **Sentence Transformers**: For generating embeddings (`pubmedbert`).
- **CTransformers**: For running GGUF models locally.
