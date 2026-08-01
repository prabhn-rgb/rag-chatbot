from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database.db import Base


class Message(Base):
    """
    Stores incoming and outgoing chat messages.
    """

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    phone_number = Column(String(20), nullable=False, index=True)

    direction = Column(String(20), nullable=False)

    message_text = Column(Text, nullable=False)

    whatsapp_message_id = Column(
        String(100),
        nullable=True,
        unique=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class Document(Base):
    """
    Stores uploaded knowledge-base documents.
    """

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)

    source_type = Column(String(50), nullable=True)

    file_path = Column(String(500), nullable=True)

    status = Column(String(50), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    chunks = relationship(
        "Chunk",
        back_populates="document",
        cascade="all, delete"
    )


class Chunk(Base):
    """
    Stores document chunks used for retrieval.
    """

    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
        index=True
    )

    chunk_text = Column(
        Text,
        nullable=False
    )

    chunk_metadata = Column(
        Text,
        nullable=True
    )

    embedding = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    document = relationship(
        "Document",
        back_populates="chunks"
    )


class Conversation(Base):
    """
    Stores one conversation per phone number.
    """

    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)

    phone_number = Column(
        String(20),
        nullable=False,
        unique=True,
        index=True
    )

    last_message_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    summary = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )