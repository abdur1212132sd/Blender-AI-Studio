from pydantic import BaseModel
from typing import Optional

class GeometryNodeBase(BaseModel):
    name: str
    description: Optional[str] = None

class GeometryNodeCreate(GeometryNodeBase):
    pass

class GeometryNodeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class GeometryNodeResponse(GeometryNodeBase):
    id: int

    class Config:
        from_attributes = True
