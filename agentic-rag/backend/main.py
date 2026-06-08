from fastapi import FastAPI

app = FastAPI(title="Agentic RAG")

@app.get("/health")
def health():
    return {"status": "ok"}
