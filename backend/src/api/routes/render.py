from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.render_manager import RenderManager
from src.schemas.render import RenderSettingCreate, RenderSettingResponse, RenderSettingUpdate
from src.db.models import User

router = APIRouter(prefix="/renders", tags=["renders"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_render_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> RenderManager:
    return RenderManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[RenderSettingResponse])
async def list_settings(
    manager: RenderManager = Depends(get_render_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_settings()

@router.get("/{setting_id}", response_model=RenderSettingResponse)
async def get_setting(
    setting_id: int,
    manager: RenderManager = Depends(get_render_manager),
    current_user: User = Depends(get_current_user)
):
    setting = await manager.get_setting(setting_id)
    if not setting:
        raise HTTPException(status_code=404, detail="Render Setting not found")
    return setting

@router.post("/", response_model=RenderSettingResponse)
async def create_setting(
    setting_in: RenderSettingCreate,
    manager: RenderManager = Depends(get_render_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_setting(
        name=setting_in.name,
        res_x=setting_in.resolution_x,
        res_y=setting_in.resolution_y,
        engine=setting_in.engine
    )

@router.patch("/{setting_id}", response_model=RenderSettingResponse)
async def update_setting(
    setting_id: int,
    obj_update: RenderSettingUpdate,
    manager: RenderManager = Depends(get_render_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_setting(setting_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{setting_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_setting(
    setting_id: int,
    manager: RenderManager = Depends(get_render_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_setting(setting_id)
    if not success:
        raise HTTPException(status_code=404, detail="Render Setting not found")
    return None
