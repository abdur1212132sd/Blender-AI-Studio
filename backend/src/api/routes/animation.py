from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.animation_manager import AnimationManager
from src.schemas.animation import AnimationCreate, AnimationResponse, AnimationUpdate
from src.db.models import User

router = APIRouter(prefix="/animations", tags=["animations"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_animation_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> AnimationManager:
    return AnimationManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[AnimationResponse])
async def list_animations(
    manager: AnimationManager = Depends(get_animation_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_animations()

@router.get("/{animation_id}", response_model=AnimationResponse)
async def get_animation(
    animation_id: int,
    manager: AnimationManager = Depends(get_animation_manager),
    current_user: User = Depends(get_current_user)
):
    anim = await manager.get_animation(animation_id)
    if not anim:
        raise HTTPException(status_code=404, detail="Animation not found")
    return anim

@router.post("/", response_model=AnimationResponse)
async def create_animation(
    anim_in: AnimationCreate,
    manager: AnimationManager = Depends(get_animation_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_animation(
        name=anim_in.name,
        frames=anim_in.frames,
        description=anim_in.description
    )

@router.patch("/{animation_id}", response_model=AnimationResponse)
async def update_animation(
    animation_id: int,
    obj_update: AnimationUpdate,
    manager: AnimationManager = Depends(get_animation_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_animation(animation_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{animation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_animation(
    animation_id: int,
    manager: AnimationManager = Depends(get_animation_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_animation(animation_id)
    if not success:
        raise HTTPException(status_code=404, detail="Animation not found")
    return None
