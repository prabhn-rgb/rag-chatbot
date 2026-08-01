import logging

from database.db import SessionLocal

from repositories.message_repository import (
    get_recent_messages,
    save_incoming_message,
    save_outgoing_message,
)

from repositories.conversation_repository import (
    create_conversation,
    get_conversation,
    update_last_message,
    update_summary,
)

from rag.rag_chain import ask_rag

from services.intent_service import intent_service
from services.summary_service import generate_summary

from utils.conversation_formatter import format_conversation


logger = logging.getLogger(__name__)

RECENT_MESSAGES_LIMIT = 5
SUMMARY_MESSAGES_LIMIT = 10


class ChatService:
    """
    Handles the complete chat workflow.

    Responsibilities:
    - Create or fetch conversations
    - Store incoming and outgoing messages
    - Detect user intent
    - Retrieve answers using RAG
    - Generate conversation summaries
    - Update conversation metadata
    """

    def get_response(
        self,
        phone_number: str,
        question: str,
    ) -> str:

        logger.info("Received user question: %s", question)

        db = SessionLocal()

        try:
            # ---------------------------------
            # Get or Create Conversation
            # ---------------------------------

            conversation = get_conversation(
                db=db,
                phone_number=phone_number,
            )

            if conversation is None:
                conversation = create_conversation(
                    db=db,
                    phone_number=phone_number,
                )

            # ---------------------------------
            # Save Incoming Message
            # ---------------------------------

            save_incoming_message(
                db=db,
                phone_number=phone_number,
                message_text=question,
            )

            # ---------------------------------
            # Load Recent Conversation History
            # ---------------------------------

            recent_messages = get_recent_messages(
                db=db,
                phone_number=phone_number,
                limit=RECENT_MESSAGES_LIMIT,
            )

            conversation_history = format_conversation(recent_messages)

            logger.info("Conversation History:\n%s", conversation_history)

            # ---------------------------------
            # Detect Intent
            # ---------------------------------

            intent = intent_service.detect_intent(question)

            logger.info("Detected Intent: %s", intent)

            # ---------------------------------
            # Route Request
            # ---------------------------------

            if intent == "GREETING":

                response = "Hello! How can I help you today?"

            elif intent == "PRODUCT":

                response = "Product search feature is under development."

            elif intent == "ORDER":

                response = "Order placement feature is under development."

            elif intent == "TRACK_ORDER":

                response = "Order tracking feature is under development."

            else:

                response = ask_rag(
                    question=question,
                    conversation_history=conversation_history,
                    conversation_summary=conversation.summary or "",
                )

                logger.info("Response generated successfully.")

            # ---------------------------------
            # Save Outgoing Message
            # ---------------------------------

            save_outgoing_message(
                db=db,
                phone_number=phone_number,
                message_text=response,
            )

            # ---------------------------------
            # Generate Conversation Summary
            # ---------------------------------

            recent_messages = get_recent_messages(
                db=db,
                phone_number=phone_number,
                limit=SUMMARY_MESSAGES_LIMIT,
            )

            conversation_history = format_conversation(recent_messages)

            summary = generate_summary(conversation_history)

            update_summary(
                db=db,
                conversation=conversation,
                summary=summary,
            )

            logger.info("Conversation Summary: %s", summary)

            # ---------------------------------
            # Update Conversation Timestamp
            # ---------------------------------

            update_last_message(
                db=db,
                conversation=conversation,
            )

            return response

        except Exception:
            logger.exception(
                "Error while processing request for phone number: %s",
                phone_number,
            )
            raise

        finally:
            db.close()


chat_service = ChatService()


def get_chat_response(
    phone_number: str,
    question: str,
) -> str:
    return chat_service.get_response(
        phone_number=phone_number,
        question=question,
    )