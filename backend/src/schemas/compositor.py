from pydantic import BaseModel
from typing import Optional

class CompositorNodeBase(BaseModel):
    name: str
    description: Optional[str] = None

class CompositorNodeCreate(CompositorNodeBase):
    pass

class CompositorNodeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class CompositorNodeResponse(CompositorNodeBase):
    id: int

    class Config:
        from_attributes = True
