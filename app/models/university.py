from sqlalchemy import Column, Integer, String
from app.db.base import Base


class University(Base):
    __tablename__ = "universities"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    degree_level = Column(String)
    field = Column(String)

    avg_cost = Column(Integer)  # yearly
    difficulty = Column(String)  # low / medium / high
