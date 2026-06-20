import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Collection
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class CollectionManager(BaseManager):
    """Manage Blender collections using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_collections(self) -> List[Collection]:
        """Return a list of all collections from DB."""
        logger.info({"manager": "CollectionManager", "operation": "list_collections", "msg": "Listing collections"})
        def _list():
            return self.db.query(Collection).all()
        return await self.run_in_thread(_list)

    async def get_collection(self, collection_id: int) -> Optional[Collection]:
        """Retrieve a single collection by ID."""
        logger.info({"manager": "CollectionManager", "operation": "get_collection", "collection_id": collection_id})
        def _get():
            return self.db.query(Collection).filter(Collection.id == collection_id).first()
        return await self.run_in_thread(_get)

    async def create_collection(self, name: str, description: Optional[str] = None) -> Collection:
        """Create a new collection in DB and Blender."""
        logger.info({"manager": "CollectionManager", "operation": "create_collection", "name": name})
        
        # Create in DB
        def _create_db():
            new_coll = Collection(name=name, description=description)
            self.db.add(new_coll)
            self.db.commit()
            self.db.refresh(new_coll)
            return new_coll
            
        new_coll = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        # Note: In Blender, new collections are typically linked to the scene collection.
        code = f"""import bpy
new_coll = bpy.data.collections.new(name='{name}')
bpy.context.scene.collection.children.link(new_coll)
"""
        await self.blender.execute(code)
        
        return new_coll

    async def update_collection(self, collection_id: int, **kwargs) -> Optional[Collection]:
        logger.info({"manager": "CollectionManager", "operation": "update_collection", "collection_id": collection_id})
        obj = await self.get_collection(collection_id)
        if not obj:
            return None

        def _update_db():
            for key, value in kwargs.items():
                if value is not None and hasattr(obj, key):
                    setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
            return obj

        return await self.run_in_thread(_update_db)

    async def delete_collection(self, collection_id: int) -> bool:
        """Delete a collection by ID from DB and Blender."""
        logger.info({"manager": "CollectionManager", "operation": "delete_collection", "collection_id": collection_id})
        coll = await self.get_collection(collection_id)
        if not coll:
            return False

        coll_name = coll.name

        def _delete_db():
            self.db.delete(coll)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
coll = bpy.data.collections.get('{coll_name}')
if coll:
    for parent in list(coll.users):
        if hasattr(parent, 'collections'):
            parent.collections.unlink(coll)
    bpy.data.collections.remove(coll)
"""
        await self.blender.execute(code)
        return True
