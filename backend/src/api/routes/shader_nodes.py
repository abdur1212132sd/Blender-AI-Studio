from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.shader_nodes_manager import ShaderNodesManager
from src.schemas.shader_nodes import ShaderNodeCreate, ShaderNodeResponse, ShaderNodeUpdate
from src.db.models import User

router = APIRouter(prefix="/shader-nodes", tags=["shader_nodes"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_shader_nodes_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> ShaderNodesManager:
    return ShaderNodesManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[ShaderNodeResponse])
async def list_shader_nodes(
    manager: ShaderNodesManager = Depends(get_shader_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_shader_nodes()

@router.get("/{node_id}", response_model=ShaderNodeResponse)
async def get_shader_node(
    node_id: int,
    manager: ShaderNodesManager = Depends(get_shader_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    node = await manager.get_shader_node(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Shader Node not found")
    return node

@router.post("/", response_model=ShaderNodeResponse)
async def create_shader_node(
    node_in: ShaderNodeCreate,
    manager: ShaderNodesManager = Depends(get_shader_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_shader_node(
        name=node_in.name,
        description=node_in.description
    )

@router.patch("/{node_id}", response_model=ShaderNodeResponse)
async def update_node(
    node_id: int,
    obj_update: ShaderNodeUpdate,
    manager: ShaderNodesManager = Depends(get_shader_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_node(node_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{node_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_shader_node(
    node_id: int,
    manager: ShaderNodesManager = Depends(get_shader_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_shader_node(node_id)
    if not success:
        raise HTTPException(status_code=404, detail="Shader Node not found")
    return None
