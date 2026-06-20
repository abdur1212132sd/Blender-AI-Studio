from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.object_manager import ObjectManager
from src.schemas.object import ObjectCreate, ObjectResponse, ObjectUpdate
from src.db.models import User

router = APIRouter(prefix="/objects", tags=["objects"])

def get_blender_context() -> BlenderContext:
    # In a real app this might be a singleton or injected properly
    return BlenderContext()

def get_object_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> ObjectManager:
    return ObjectManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[ObjectResponse])
async def list_objects(
    manager: ObjectManager = Depends(get_object_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_objects()

@router.get("/{object_id}", response_model=ObjectResponse)
async def get_object(
    object_id: int,
    manager: ObjectManager = Depends(get_object_manager),
    current_user: User = Depends(get_current_user)
):
    obj = await manager.get_object(object_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Object not found")
    return obj

@router.post("/", response_model=ObjectResponse)
async def create_object(
    object_in: ObjectCreate,
    manager: ObjectManager = Depends(get_object_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_object(
        name=object_in.name,
        obj_type=object_in.type,
        description=object_in.description
    )

@router.patch("/{object_id}", response_model=ObjectResponse)
async def update_object(
    object_id: int,
    obj_update: ObjectUpdate,
    manager: ObjectManager = Depends(get_object_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_object(object_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{object_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_object(
    object_id: int,
    manager: ObjectManager = Depends(get_object_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_object(object_id)
    if not success:
        raise HTTPException(status_code=404, detail="Object not found")
    return None
