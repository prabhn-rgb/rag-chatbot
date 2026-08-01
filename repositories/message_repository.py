from typing import List, Optional

from sqlalchemy.orm import Session

from database.models import Message


def _save_message(
    db: Session,
    phone_number: str,
    direction: str,
    message_text: str,
    whatsapp_message_id: Optional[str] = None,
) -> Message:
    """
    Save a WhatsApp message to the database.
    """

    message = Message(
        phone_number=phone_number,
        direction=direction,
        message_text=message_text,
        whatsapp_message_id=whatsapp_message_id,
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def save_incoming_message(
    db: Session,
    phone_number: str,
    message_text: str,
    whatsapp_message_id: Optional[str] = None,
) -> Message:
    """
    Save an incoming WhatsApp message.
    """

    return _save_message(
        db=db,
        phone_number=phone_number,
        direction="incoming",
        message_text=message_text,
        whatsapp_message_id=whatsapp_message_id,
    )


def save_outgoing_message(
    db: Session,
    phone_number: str,
    message_text: str,
    whatsapp_message_id: Optional[str] = None,
) -> Message:
    """
    Save an outgoing WhatsApp message.
    """

    return _save_message(
        db=db,
        phone_number=phone_number,
        direction="outgoing",
        message_text=message_text,
        whatsapp_message_id=whatsapp_message_id,
    )


def get_recent_messages(
    db: Session,
    phone_number: str,
    limit: int = 5,
) -> List[Message]:
    """
    Fetch the most recent messages for a phone number.
    """

    return (
        db.query(Message)
        .filter(Message.phone_number == phone_number)
        .order_by(Message.created_at.desc())
        .limit(limit)
        .all()
    )