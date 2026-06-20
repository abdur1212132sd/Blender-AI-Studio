from pydantic import BaseModel
from typing import Optional

class AssetBase(BaseModel):
    name: str
    path: str
    description: Optional[str] = None

class AssetCreate(AssetBase):
    pass

class AssetUpdate(BaseModel):
    name: Optional[str] = None
    path: Optional[str] = None
    description: Optional[str] = None

class AssetResponse(AssetBase):
    id: int

    class Config:
        from_attributes = True
