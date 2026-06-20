from pydantic import BaseModel
from typing import Optional

class LightBase(BaseModel):
    name: str
    type: str = "POINT"
    description: Optional[str] = None

class LightCreate(LightBase):
    pass

class LightUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None

class LightResponse(LightBase):
    id: int

    class Config:
        from_attributes = True
