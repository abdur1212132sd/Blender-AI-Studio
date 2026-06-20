from pydantic import BaseModel
from typing import Optional

class ModifierBase(BaseModel):
    name: str
    type: str = "SUBSURF"
    description: Optional[str] = None

class ModifierCreate(ModifierBase):
    pass

class ModifierUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None

class ModifierResponse(ModifierBase):
    id: int

    class Config:
        from_attributes = True
