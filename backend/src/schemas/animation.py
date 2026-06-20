from pydantic import BaseModel
from typing import Optional

class AnimationBase(BaseModel):
    name: str
    frames: int = 250
    description: Optional[str] = None

class AnimationCreate(AnimationBase):
    pass

class AnimationUpdate(BaseModel):
    name: Optional[str] = None
    frames: Optional[int] = None
    description: Optional[str] = None

class AnimationResponse(AnimationBase):
    id: int

    class Config:
        from_attributes = True
