"""Database model for Blender collections.

This file is part of the canonical `src.db` package.
It imports the shared `Base` defined in `src.db.session`.
"""

from sqlalchemy import Column, Integer, String, Text
from src.db.session import Base

class Collection(Base):
    """SQLAlchemy model representing a Blender collection."""

    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"<Collection id={self.id!r} name={self.name!r}>"
