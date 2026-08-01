import logging

from langchain_groq import ChatGroq

from utils.config import GROQ_API_KEY, MODEL_NAME, TEMPERATURE

logger = logging.getLogger(__name__)


def get_llm() -> ChatGroq:
    """
    Create and return the configured Groq LLM instance.
    """

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is not configured. Please check your .env file."
        )

    logger.info("Loading LLM model: %s", MODEL_NAME)

    try:
        return ChatGroq(
            model=MODEL_NAME,
            temperature=TEMPERATURE,
            api_key=GROQ_API_KEY,
        )

    except Exception:
        logger.exception("Failed to initialize the Groq LLM.")
        raise


llm = get_llm()