from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.material_manager import MaterialManager
from src.schemas.material import MaterialCreate, MaterialResponse, MaterialUpdate
from src.db.models import User

router = APIRouter(prefix="/materials", tags=["materials"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_material_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> MaterialManager:
    return MaterialManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[MaterialResponse])
async def list_materials(
    manager: MaterialManager = Depends(get_material_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_materials()

@router.get("/{material_id}", response_model=MaterialResponse)
async def get_material(
    material_id: int,
    manager: MaterialManager = Depends(get_material_manager),
    current_user: User = Depends(get_current_user)
):
    mat = await manager.get_material(material_id)
    if not mat:
        raise HTTPException(status_code=404, detail="Material not found")
    return mat

@router.post("/", response_model=MaterialResponse)
async def create_material(
    material_in: MaterialCreate,
    manager: MaterialManager = Depends(get_material_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_material(
        name=material_in.name,
        description=material_in.description
    )

@router.patch("/{material_id}", response_model=MaterialResponse)
async def update_material(
    material_id: int,
    obj_update: MaterialUpdate,
    manager: MaterialManager = Depends(get_material_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_material(material_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{material_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_material(
    material_id: int,
    manager: MaterialManager = Depends(get_material_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_material(material_id)
    if not success:
        raise HTTPException(status_code=404, detail="Material not found")
    return None
