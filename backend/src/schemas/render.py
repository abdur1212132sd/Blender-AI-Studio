from pydantic import BaseModel
from typing import Optional

class RenderSettingBase(BaseModel):
    name: str
    resolution_x: int = 1920
    resolution_y: int = 1080
    engine: str = "CYCLES"

class RenderSettingCreate(RenderSettingBase):
    pass

class RenderSettingUpdate(BaseModel):
    name: Optional[str] = None
    resolution_x: Optional[int] = None
    resolution_y: Optional[int] = None
    engine: Optional[str] = None

class RenderSettingResponse(RenderSettingBase):
    id: int

    class Config:
        from_attributes = True
