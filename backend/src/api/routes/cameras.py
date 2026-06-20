from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.camera_manager import CameraManager
from src.schemas.camera import CameraCreate, CameraResponse, CameraUpdate
from src.db.models import User

router = APIRouter(prefix="/cameras", tags=["cameras"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_camera_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> CameraManager:
    return CameraManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[CameraResponse])
async def list_cameras(
    manager: CameraManager = Depends(get_camera_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_cameras()

@router.get("/{camera_id}", response_model=CameraResponse)
async def get_camera(
    camera_id: int,
    manager: CameraManager = Depends(get_camera_manager),
    current_user: User = Depends(get_current_user)
):
    cam = await manager.get_camera(camera_id)
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")
    return cam

@router.post("/", response_model=CameraResponse)
async def create_camera(
    camera_in: CameraCreate,
    manager: CameraManager = Depends(get_camera_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_camera(
        name=camera_in.name,
        cam_type=camera_in.type,
        description=camera_in.description
    )

@router.patch("/{camera_id}", response_model=CameraResponse)
async def update_camera(
    camera_id: int,
    obj_update: CameraUpdate,
    manager: CameraManager = Depends(get_camera_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_camera(camera_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{camera_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_camera(
    camera_id: int,
    manager: CameraManager = Depends(get_camera_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_camera(camera_id)
    if not success:
        raise HTTPException(status_code=404, detail="Camera not found")
    return None
