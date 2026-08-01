import logging

from langchain_huggingface import HuggingFaceEmbeddings

from utils.config import EMBEDDING_MODEL

logger = logging.getLogger(__name__)


def get_embeddings() -> HuggingFaceEmbeddings:
    """
    Creates and returns the embedding model.
    """

    try:
        logger.info("Loading Embedding Model: %s", EMBEDDING_MODEL)

        return HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

    except Exception:
        logger.exception("Failed to load embedding model.")
        raise


embeddings = get_embeddings()