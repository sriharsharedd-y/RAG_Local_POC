# RAG FastAPI

RAG API backed by ChromaDB and Ollama. Query documents or manage the collection via REST.

## Setup

```bash
pip install fastapi uvicorn chromadb ollama
```

Run [Ollama](https://ollama.ai) locally with the `tinyllama` model.

## Usage

1. **Index documents** (e.g. from `k8s.txt`):
   ```bash
   python embed.py
   ```

2. **Start the API**:
   ```bash
   uvicorn app:app --reload
   ```

## API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/query?q=` | RAG query over indexed docs |
| POST   | `/add?text=&id=` | Add document |
| PUT    | `/update?id=&text=` | Update document |
| DELETE | `/delete?id=` | Delete document |
| GET    | `/list` | List all documents |
| GET    | `/get?id=` | Get document by id |
