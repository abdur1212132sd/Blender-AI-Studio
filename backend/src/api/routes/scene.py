from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.scene_manager import SceneManager
from src.schemas.scene import SceneCreate, SceneResponse, SceneUpdate
from src.db.models import User

router = APIRouter(prefix="/scenes", tags=["scenes"])

def get_blender_context() -> BlenderContext:
    # Assuming this provides the singleton or scoped BlenderContext instance
    return BlenderContext()

def get_scene_manager(
    db: Session = Depends(get_db),
    blender: BlenderContext = Depends(get_blender_context)
) -> SceneManager:
    return SceneManager(db_session=db, blender_context=blender)

@router.get("/", response_model=List[SceneResponse])
async def list_scenes(
    manager: SceneManager = Depends(get_scene_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_scenes()

@router.post("/", response_model=SceneResponse)
async def create_scene(
    scene: SceneCreate,
    manager: SceneManager = Depends(get_scene_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_scene(name=scene.name, description=scene.description)

@router.get("/{scene_id}", response_model=SceneResponse)
async def get_scene(
    scene_id: int,
    manager: SceneManager = Depends(get_scene_manager),
    current_user: User = Depends(get_current_user)
):
    scene = await manager.get_scene(scene_id)
    if not scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    return scene

@router.patch("/{scene_id}", response_model=SceneResponse)
async def update_scene(
    scene_id: int,
    obj_update: SceneUpdate,
    manager: SceneManager = Depends(get_scene_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_scene(scene_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{scene_id}")
async def delete_scene(
    scene_id: int,
    manager: SceneManager = Depends(get_scene_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_scene(scene_id)
    if not success:
        raise HTTPException(status_code=404, detail="Scene not found")
    return {"status": "success"}
