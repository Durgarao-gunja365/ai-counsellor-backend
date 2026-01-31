from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typing import Generator

DATABASE_URL = "postgresql://postgres:durgarao@localhost:5432/ai_counsellor"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 👇 THIS WAS MISSING
def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
