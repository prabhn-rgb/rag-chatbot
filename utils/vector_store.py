import logging

from langchain_chroma import Chroma

from models.embeddings import embeddings
from utils.config import VECTOR_DB_PATH

logger = logging.getLogger(__name__)


def create_vector_store(chunks):
    """
    Creates or loads the Chroma Vector Database.

    Parameters:
        chunks: List of split document chunks.

    Returns:
        Chroma Vector Store
    """

    try:
        logger.info("Loading Chroma Vector Database...")

        vector_store = Chroma(
            persist_directory=VECTOR_DB_PATH,
            embedding_function=embeddings,
        )

        collection_count = vector_store._collection.count()

        if collection_count == 0:
            logger.info("Vector database is empty. Adding document chunks...")

            vector_store.add_documents(chunks)

            logger.info(
                "Successfully stored %d document chunks.",
                len(chunks),
            )

        else:
            logger.info(
                "Loaded existing vector database with %d chunks.",
                collection_count,
            )

        return vector_store

    except Exception:
        logger.exception("Error creating vector store.")
        raise