import logging

from utils.config import TOP_K_RESULTS
from utils.vector_store import create_vector_store

logger = logging.getLogger(__name__)


def get_retriever(chunks):
    """
    Creates and returns the retriever.

    Parameters:
        chunks: Split document chunks.

    Returns:
        LangChain Retriever
    """

    try:
        logger.info("Creating Vector Store...")

        vector_store = create_vector_store(chunks)

        logger.info("Creating Retriever...")

        retriever = vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": TOP_K_RESULTS,
            },
        )

        logger.info("Retriever Ready.")

        return retriever

    except Exception:
        logger.exception("Failed to create retriever.")
        raise