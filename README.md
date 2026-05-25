# RAG-Based Document Intelligence System

## Overview
This project is a Retrieval-Augmented Generation (RAG) pipeline built using FastAPI, LangChain, AWS Bedrock, and Amazon S3.

The system ingests documents, generates embeddings, retrieves relevant context, and produces intelligent responses using LLMs.

---

## Tech Stack

- Python
- FastAPI
- LangChain
- AWS Bedrock
- Amazon S3
- Pandas
- Boto3

---

## Features

- Document ingestion pipeline
- Semantic search using embeddings
- Context-aware question answering
- FastAPI backend APIs
- AWS Bedrock integration
- Retrieval-Augmented Generation (RAG)
- Query response generation

---

## Project Structure

```text
rag-document-intelligence/
│
├── app/
│   └── main.py
│
├── data/
├── output/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## API Endpoints

### Home Endpoint

```bash
GET /
```

Response:

```json
{
  "message": "RAG Document Intelligence System Running"
}
```

---

### Query Endpoint

```bash
GET /query?question=What is RAG?
```

Response:

```json
{
  "question": "What is RAG?",
  "answer": "Sample response generated using RAG pipeline"
}
```

---

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run FastAPI server:

```bash
uvicorn app.main:app --reload
```

---

## Future Enhancements

- PDF ingestion
- Vector database integration
- LangSmith observability
- Multi-document retrieval
- AWS S3 live document sync

---

## Author

Manisha Konudula