from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "RAG Document Intelligence System Running"}

@app.get("/query")
def query_document(question: str):
    return {
        "question": question,
        "answer": "Sample response generated using RAG pipeline"
    }