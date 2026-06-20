# backend/src/database/models/scene.py
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Scene(Base):
    """SQLAlchemy model representing a Blender scene."""
    __tablename__ = "scenes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"<Scene id={self.id!r} name={self.name!r}>"
