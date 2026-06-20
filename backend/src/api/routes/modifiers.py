from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.modifier_manager import ModifierManager
from src.schemas.modifier import ModifierCreate, ModifierResponse, ModifierUpdate
from src.db.models import User

router = APIRouter(prefix="/modifiers", tags=["modifiers"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_modifier_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> ModifierManager:
    return ModifierManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[ModifierResponse])
async def list_modifiers(
    manager: ModifierManager = Depends(get_modifier_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_modifiers()

@router.get("/{modifier_id}", response_model=ModifierResponse)
async def get_modifier(
    modifier_id: int,
    manager: ModifierManager = Depends(get_modifier_manager),
    current_user: User = Depends(get_current_user)
):
    mod = await manager.get_modifier(modifier_id)
    if not mod:
        raise HTTPException(status_code=404, detail="Modifier not found")
    return mod

@router.post("/", response_model=ModifierResponse)
async def create_modifier(
    modifier_in: ModifierCreate,
    manager: ModifierManager = Depends(get_modifier_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_modifier(
        name=modifier_in.name,
        mod_type=modifier_in.type,
        description=modifier_in.description
    )

@router.patch("/{modifier_id}", response_model=ModifierResponse)
async def update_modifier(
    modifier_id: int,
    obj_update: ModifierUpdate,
    manager: ModifierManager = Depends(get_modifier_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_modifier(modifier_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{modifier_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_modifier(
    modifier_id: int,
    manager: ModifierManager = Depends(get_modifier_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_modifier(modifier_id)
    if not success:
        raise HTTPException(status_code=404, detail="Modifier not found")
    return None
