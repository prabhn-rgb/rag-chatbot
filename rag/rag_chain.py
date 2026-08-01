import logging

from models.llm import llm
from utils.document_loader import load_documents
from utils.prompts import chat_prompt
from utils.retriever import get_retriever
from utils.text_splitter import split_documents

logger = logging.getLogger(__name__)


class RAGPipeline:
    """
    Retrieval-Augmented Generation (RAG) pipeline responsible for:
    - Loading documents
    - Building the retriever
    - Retrieving relevant context
    - Building prompts
    - Generating responses
    """

    def __init__(self) -> None:
        logger.info("Initializing RAG pipeline.")

        try:
            documents = load_documents("documents/sample.txt")
            chunks = split_documents(documents)
            self.retriever = get_retriever(chunks)

            logger.info("RAG pipeline initialized successfully.")

        except Exception:
            logger.exception("Failed to initialize RAG pipeline.")
            raise

    def retrieve_context(
        self,
        question: str,
    ) -> str:
        """
        Retrieve relevant document context for a question.
        """

        logger.info("Retrieving relevant documents.")

        try:
            context_docs = self.retriever.invoke(question)

            if not context_docs:
                logger.warning("No relevant documents found.")
                return ""

            logger.info(
                "Retrieved %d document chunks.",
                len(context_docs),
            )

            return "\n\n".join(
                doc.page_content
                for doc in context_docs
            )

        except Exception:
            logger.exception("Document retrieval failed.")
            raise

    def build_prompt(
        self,
        question: str,
        context: str,
        conversation_history: str,
        conversation_summary: str,
    ):
        """
        Build the chat prompt.
        """

        return chat_prompt.format_messages(
            question=question,
            context=context,
            conversation_history=conversation_history,
            conversation_summary=conversation_summary,
        )

    def generate_response(
        self,
        prompt,
    ) -> str:
        """
        Generate an LLM response.
        """

        logger.info("Generating response.")

        try:
            response = llm.invoke(prompt)

            return getattr(
                response,
                "content",
                "",
            ).strip()

        except Exception:
            logger.exception("LLM response generation failed.")
            raise

    def ask(
        self,
        question: str,
        conversation_history: str,
        conversation_summary: str,
    ) -> str:
        """
        Execute the complete RAG pipeline.
        """

        context = self.retrieve_context(question)

        prompt = self.build_prompt(
            question=question,
            context=context,
            conversation_history=conversation_history,
            conversation_summary=conversation_summary,
        )

        return self.generate_response(prompt)


pipeline = RAGPipeline()


def ask_rag(
    question: str,
    conversation_history: str,
    conversation_summary: str,
) -> str:
    """
    Convenience wrapper for the RAG pipeline.
    """

    return pipeline.ask(
        question=question,
        conversation_history=conversation_history,
        conversation_summary=conversation_summary,
    )