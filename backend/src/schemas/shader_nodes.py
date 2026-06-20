from pydantic import BaseModel
from typing import Optional

class ShaderNodeBase(BaseModel):
    name: str
    description: Optional[str] = None

class ShaderNodeCreate(ShaderNodeBase):
    pass

class ShaderNodeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class ShaderNodeResponse(ShaderNodeBase):
    id: int

    class Config:
        from_attributes = True
