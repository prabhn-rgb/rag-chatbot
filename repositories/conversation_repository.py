from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from database.models import Conversation


def get_conversation(
    db: Session,
    phone_number: str,
) -> Optional[Conversation]:
    """
    Retrieve a conversation by phone number.
    """

    return (
        db.query(Conversation)
        .filter(Conversation.phone_number == phone_number)
        .first()
    )


def create_conversation(
    db: Session,
    phone_number: str,
) -> Conversation:
    """
    Create a new conversation.
    """

    conversation = Conversation(
        phone_number=phone_number,
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation


def update_last_message(
    db: Session,
    conversation: Conversation,
) -> Conversation:
    """
    Update the timestamp of the latest message.
    """

    conversation.last_message_at = func.now()

    db.commit()
    db.refresh(conversation)

    return conversation


def update_summary(
    db: Session,
    conversation: Conversation,
    summary: str,
) -> Conversation:
    """
    Update the stored conversation summary.
    """

    conversation.summary = summary

    db.commit()
    db.refresh(conversation)

    return conversation