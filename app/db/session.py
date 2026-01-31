from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typing import Generator

DATABASE_URL = "postgresql://ai_counsellor_kwia_user:Wb4Nt4x2gJ1NGpTGyMn7Bqqfco44eTvX@dpg-d5uqm1l6ubrc73bv4s20-a/ai_counsellor_kwia"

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
