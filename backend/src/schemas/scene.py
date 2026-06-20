from pydantic import BaseModel
from typing import Optional

class SceneBase(BaseModel):
    name: str
    description: Optional[str] = None

class SceneCreate(SceneBase):
    pass

class SceneUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class SceneResponse(SceneBase):
    id: int

    class Config:
        from_attributes = True
