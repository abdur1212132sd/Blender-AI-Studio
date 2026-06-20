# backend/src/database/models/collection.py
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Collection(Base):
    """SQLAlchemy model representing a Blender collection."""

    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"<Collection id={self.id!r} name={self.name!r}>"
