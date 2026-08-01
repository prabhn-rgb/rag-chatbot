import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("DATABASE_URL is not set in the .env file.")

# SQLAlchemy Engine
engine = create_engine(
    DATABASE_URL,
    echo=False,
)

# Database Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base class for all ORM models
Base = declarative_base()


def get_db():
    """
    Dependency that provides a database session
    and ensures it is closed after the request.
    """
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()