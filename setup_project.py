from pathlib import Path

PROJECT_NAME = "agentic-rag"

directories = [
    "backend/api/routes",
    "backend/api/dependencies",
    "backend/api/middleware",

    "backend/agents/tools",

    "backend/ingestion",

    "backend/vectorstore",

    "backend/database",

    "backend/services",

    "backend/core",

    "frontend/app",
    "frontend/components",
    "frontend/lib",

    "docker",

    "data/raw",
    "data/processed",

    "tests",
]

files = {
    ".env": "",

    "README.md": "# Agentic RAG\n",

    "backend/main.py": """
from fastapi import FastAPI

app = FastAPI(title="Agentic RAG")

@app.get("/health")
def health():
    return {"status": "ok"}
""",

    "backend/core/config.py": """
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str = ""
    QDRANT_URL: str = "http://localhost:6333"

settings = Settings()
""",

    "backend/core/logging.py": """
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
""",

    "backend/agents/graph.py": """
# LangGraph workflow
""",

    "backend/agents/planner.py": """
# Planner Agent
""",

    "backend/agents/retriever.py": """
# Retriever Agent
""",

    "backend/agents/answer.py": """
# Answer Agent
""",

    "backend/ingestion/parser.py": """
# Document parsing
""",

    "backend/ingestion/chunker.py": """
# Semantic chunking
""",

    "backend/ingestion/embeddings.py": """
# Embedding generation
""",

    "backend/ingestion/pipeline.py": """
# ETL pipeline
""",

    "backend/vectorstore/qdrant.py": """
# Qdrant wrapper
""",

    "backend/database/models.py": """
# SQLAlchemy models
""",

    "backend/database/session.py": """
# DB Session
""",

    "backend/services/rag_service.py": """
# Main RAG service
""",

    "backend/services/document_service.py": """
# Document service
""",

    "backend/api/routes/chat.py": """
from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def chat():
    return {"message": "chat endpoint"}
""",

    "backend/api/routes/documents.py": """
from fastapi import APIRouter

router = APIRouter()

@router.post("/upload")
async def upload():
    return {"message": "uploaded"}
""",

    "backend/requirements.txt": """
fastapi
uvicorn
langchain
langgraph
qdrant-client
openai
pydantic
pydantic-settings
sqlalchemy
psycopg2-binary
python-multipart
unstructured
pymupdf
python-docx
openpyxl
redis
""",

    "docker/docker-compose.yml": """
version: '3.9'

services:

  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: rag
      POSTGRES_PASSWORD: rag
      POSTGRES_DB: rag
    ports:
      - "5432:5432"

  qdrant:
    image: qdrant/qdrant
    ports:
      - "6333:6333"

  redis:
    image: redis:7
    ports:
      - "6379:6379"
""",

    "docker/Dockerfile": """
FROM python:3.12-slim

WORKDIR /app

COPY backend/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY backend .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
""",
}


def create_project():
    root = Path(PROJECT_NAME)

    root.mkdir(exist_ok=True)

    for directory in directories:
        path = root / directory
        path.mkdir(parents=True, exist_ok=True)

        init_file = path / "__init__.py"

        if "frontend" not in str(path):
            init_file.touch(exist_ok=True)

    for file_path, content in files.items():
        path = root / file_path

        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")

    print(f"✅ Project created: {PROJECT_NAME}")


if __name__ == "__main__":
    create_project()