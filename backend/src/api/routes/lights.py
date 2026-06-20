from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.light_manager import LightManager
from src.schemas.light import LightCreate, LightResponse, LightUpdate
from src.db.models import User

router = APIRouter(prefix="/lights", tags=["lights"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_light_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> LightManager:
    return LightManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[LightResponse])
async def list_lights(
    manager: LightManager = Depends(get_light_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_lights()

@router.get("/{light_id}", response_model=LightResponse)
async def get_light(
    light_id: int,
    manager: LightManager = Depends(get_light_manager),
    current_user: User = Depends(get_current_user)
):
    light = await manager.get_light(light_id)
    if not light:
        raise HTTPException(status_code=404, detail="Light not found")
    return light

@router.post("/", response_model=LightResponse)
async def create_light(
    light_in: LightCreate,
    manager: LightManager = Depends(get_light_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_light(
        name=light_in.name,
        light_type=light_in.type,
        description=light_in.description
    )

@router.patch("/{light_id}", response_model=LightResponse)
async def update_light(
    light_id: int,
    obj_update: LightUpdate,
    manager: LightManager = Depends(get_light_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_light(light_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{light_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_light(
    light_id: int,
    manager: LightManager = Depends(get_light_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_light(light_id)
    if not success:
        raise HTTPException(status_code=404, detail="Light not found")
    return None
