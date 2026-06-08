from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str = ""
    QDRANT_URL: str = "http://localhost:6333"

settings = Settings()
