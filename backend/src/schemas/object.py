from pydantic import BaseModel
from typing import Optional

class ObjectBase(BaseModel):
    name: str
    type: str = "MESH"
    description: Optional[str] = None

class ObjectCreate(ObjectBase):
    pass

class ObjectUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None

class ObjectResponse(ObjectBase):
    id: int

    class Config:
        from_attributes = True
