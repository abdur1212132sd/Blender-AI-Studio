from pydantic import BaseModel
from typing import Optional

class CameraBase(BaseModel):
    name: str
    type: str = "PERSP"
    description: Optional[str] = None

class CameraCreate(CameraBase):
    pass

class CameraUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None

class CameraResponse(CameraBase):
    id: int

    class Config:
        from_attributes = True
