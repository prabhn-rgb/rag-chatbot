import logging

from langchain_text_splitters import RecursiveCharacterTextSplitter

from utils.config import CHUNK_SIZE, CHUNK_OVERLAP

logger = logging.getLogger(__name__)


def get_text_splitter() -> RecursiveCharacterTextSplitter:
    """
    Creates and returns the RecursiveCharacterTextSplitter.
    """

    logger.info(
        "Initializing Text Splitter | Chunk Size: %d | Overlap: %d",
        CHUNK_SIZE,
        CHUNK_OVERLAP,
    )

    return RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )


text_splitter = get_text_splitter()


def split_documents(documents):
    """
    Splits the loaded documents into smaller chunks.
    """

    if not documents:
        logger.warning("No documents provided for splitting.")
        return []

    try:
        chunks = text_splitter.split_documents(documents)
        logger.info("Generated %d chunks.", len(chunks))
        return chunks

    except Exception:
        logger.exception("Failed to split documents.")
        raise