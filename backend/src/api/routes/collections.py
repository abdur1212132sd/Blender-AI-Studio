from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.deps import get_db, get_current_user
from src.context.blender_context import BlenderContext
from src.blender_runtime.collection_manager import CollectionManager
from src.schemas.collection import CollectionCreate, CollectionResponse, CollectionUpdate
from src.db.models import User

router = APIRouter(prefix="/collections", tags=["collections"])

def get_blender_context() -> BlenderContext:
    # In a real app this might be a singleton or injected properly
    return BlenderContext()

def get_collection_manager(
    db: Session = Depends(get_db), 
    blender: BlenderContext = Depends(get_blender_context)
) -> CollectionManager:
    return CollectionManager(db_session=db, blender_context=blender)

@router.get("/", response_model=list[CollectionResponse])
async def list_collections(
    manager: CollectionManager = Depends(get_collection_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.list_collections()

@router.get("/{collection_id}", response_model=CollectionResponse)
async def get_collection(
    collection_id: int,
    manager: CollectionManager = Depends(get_collection_manager),
    current_user: User = Depends(get_current_user)
):
    coll = await manager.get_collection(collection_id)
    if not coll:
        raise HTTPException(status_code=404, detail="Collection not found")
    return coll

@router.post("/", response_model=CollectionResponse)
async def create_collection(
    collection_in: CollectionCreate,
    manager: CollectionManager = Depends(get_collection_manager),
    current_user: User = Depends(get_current_user)
):
    return await manager.create_collection(
        name=collection_in.name,
        description=collection_in.description
    )

@router.patch("/{collection_id}", response_model=CollectionResponse)
async def update_collection(
    collection_id: int,
    obj_update: CollectionUpdate,
    manager: CollectionManager = Depends(get_collection_manager),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await manager.update_collection(collection_id, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated

@router.delete("/{collection_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_collection(
    collection_id: int,
    manager: CollectionManager = Depends(get_collection_manager),
    current_user: User = Depends(get_current_user)
):
    success = await manager.delete_collection(collection_id)
    if not success:
        raise HTTPException(status_code=404, detail="Collection not found")
    return None
