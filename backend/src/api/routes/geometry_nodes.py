from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.geometry_nodes_manager import GeometryNodesManager
from src.schemas.geometry_nodes import GeometryNodeCreate, GeometryNodeResponse, GeometryNodeUpdate
from src.db.models import User

router = APIRouter(prefix="/geometry-nodes", tags=["geometry_nodes"])

def get_blender_context() -> BlenderContext:
    return BlenderContext()

def get_geometry_nodes_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> GeometryNodesManager:
    return GeometryNodesManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[GeometryNodeResponse])
async def list_geometry_nodes(
    manager: GeometryNodesManager = Depends(get_geometry_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_geometry_nodes()

@router.get("/{node_id}", response_model=GeometryNodeResponse)
async def get_geometry_node(
    node_id: int,
    manager: GeometryNodesManager = Depends(get_geometry_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    node = await manager.get_geometry_node(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Geometry Node not found")
    return node

@router.post("/", response_model=GeometryNodeResponse)
async def create_geometry_node(
    node_in: GeometryNodeCreate,
    manager: GeometryNodesManager = Depends(get_geometry_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_geometry_node(
        name=node_in.name,
        description=node_in.description
    )

@router.patch("/{node_id}", response_model=GeometryNodeResponse)
async def update_node(
    node_id: int,
    obj_update: GeometryNodeUpdate,
    manager: GeometryNodesManager = Depends(get_geometry_nodes_manager),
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
async def delete_geometry_node(
    node_id: int,
    manager: GeometryNodesManager = Depends(get_geometry_nodes_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_geometry_node(node_id)
    if not success:
        raise HTTPException(status_code=404, detail="Geometry Node not found")
    return None
