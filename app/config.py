import os
from dotenv import load_dotenv

load_dotenv() 

def _env_list(name: str, default: str = ""):
    raw = os.getenv(name, default)
    if not raw:
        return []
    return [x.strip() for x in raw.split(",") if x.strip()]

class Settings:
    PROJECT_NAME: str = "ai_litigation_agent_wizard"

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

    CHROMA_PERSIST_DIR: str = os.getenv("CHROMA_PERSIST_DIR", "")
    CHROMA_COLLECTION1: str = os.getenv("CHROMA_COLLECTION1", "")
    CHROMA_COLLECTION2: str = os.getenv("CHROMA_COLLECTION2", "")
    CHROMA_API_KEY: str = os.getenv("CHROMA_API_KEY", "")
    CHROMA_TENANT: str = os.getenv("CHROMA_TENANT", "")
    CHROMA_DATABASE: str = os.getenv("CHROMA_DATABASE", "hackaiathon")

    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "app.db")
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "25"))
    SUPPORTED_FILE_TYPES: list[str] = _env_list("SUPPORTED_FILE_TYPES", "pdf")

    # API config
    API_HOST: str = os.getenv("API_HOST", "127.0.0.1")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    API_BASE_URL: str = os.getenv("API_BASE_URL", "")


settings = Settings()