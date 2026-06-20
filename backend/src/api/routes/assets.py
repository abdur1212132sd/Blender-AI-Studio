from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.asset_manager import AssetManager
from src.schemas.asset import AssetCreate, AssetResponse, AssetUpdate
from src.db.models import User

router = APIRouter(prefix="/assets", tags=["assets"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_asset_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> AssetManager:
    return AssetManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[AssetResponse])
async def list_assets(
    manager: AssetManager = Depends(get_asset_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_assets()

@router.get("/{asset_id}", response_model=AssetResponse)
async def get_asset(
    asset_id: int,
    manager: AssetManager = Depends(get_asset_manager),
    current_user: User = Depends(get_current_user)
):
    asset = await manager.get_asset(asset_id)
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    return asset

@router.post("/", response_model=AssetResponse)
async def create_asset(
    asset_in: AssetCreate,
    manager: AssetManager = Depends(get_asset_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_asset(
        name=asset_in.name,
        path=asset_in.path,
        description=asset_in.description
    )

@router.patch("/{asset_id}", response_model=AssetResponse)
async def update_asset(
    asset_id: int,
    obj_update: AssetUpdate,
    manager: AssetManager = Depends(get_asset_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_asset(asset_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_asset(
    asset_id: int,
    manager: AssetManager = Depends(get_asset_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_asset(asset_id)
    if not success:
        raise HTTPException(status_code=404, detail="Asset not found")
    return None
