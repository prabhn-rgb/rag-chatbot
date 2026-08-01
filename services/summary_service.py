import logging

from models.llm import llm

logger = logging.getLogger(__name__)

SUMMARY_PROMPT = """
You are an AI assistant.

Summarize the following conversation in 2–3 short sentences.

Conversation:

{conversation_history}

Summary:
"""


class SummaryService:
    """
    Generates a concise summary of a conversation.
    """

    def generate_summary(self, conversation_history: str) -> str:
        """
        Generate a summary for the provided conversation history.
        """

        if not conversation_history.strip():
            logger.info("Conversation history is empty. Skipping summary generation.")
            return ""

        logger.info("Generating conversation summary.")

        try:
            prompt = SUMMARY_PROMPT.format(
                conversation_history=conversation_history
            )

            response = llm.invoke(prompt)

            summary = getattr(response, "content", "").strip()

            logger.info("Conversation summary generated successfully.")

            return summary

        except Exception:
            logger.exception("Failed to generate conversation summary.")
            raise


summary_service = SummaryService()


def generate_summary(conversation_history: str) -> str:
    """
    Convenience wrapper for generating conversation summaries.
    """
    return summary_service.generate_summary(conversation_history)