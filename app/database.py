import os
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

# Docker Compose will provide DATABASE_URL.
# For local non-Docker usage, this default expects PostgreSQL running on localhost.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/backend_db",
)

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency.
    Opens a database session for one request, then closes it after the request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
