import logging
import os

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


def get_env(name: str, default: str | None = None) -> str:
    """
    Retrieve an environment variable.
    Raises an exception if a required variable is missing.
    """
    value = os.getenv(name, default)

    if value is None:
        raise ValueError(f"Environment variable '{name}' is not set.")

    return value


# =========================
# API Keys
# =========================

GROQ_API_KEY = get_env("GROQ_API_KEY")

# =========================
# LLM Configuration
# =========================

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "llama-3.1-8b-instant",
)

TEMPERATURE = float(
    os.getenv("TEMPERATURE", "0")
)

# =========================
# Embedding Configuration
# =========================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "BAAI/bge-m3",
)

# =========================
# Text Splitter Configuration
# =========================

CHUNK_SIZE = int(
    os.getenv("CHUNK_SIZE", "300")
)

CHUNK_OVERLAP = int(
    os.getenv("CHUNK_OVERLAP", "50")
)

# =========================
# Retriever Configuration
# =========================

TOP_K_RESULTS = int(
    os.getenv("TOP_K_RESULTS", "4")
)

# =========================
# Vector Database
# =========================

VECTOR_DB_PATH = os.getenv(
    "VECTOR_DB_PATH",
    "database/chroma_db",
)

logger.info("Configuration loaded successfully.")