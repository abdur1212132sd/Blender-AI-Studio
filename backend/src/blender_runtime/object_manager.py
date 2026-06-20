import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Object
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class ObjectManager(BaseManager):
    """Manage Blender objects using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_objects(self) -> List[Object]:
        """Return a list of all objects from DB."""
        logger.info({"manager": "ObjectManager", "operation": "list_objects", "msg": "Listing objects"})
        def _list():
            return self.db.query(Object).all()
        return await self.run_in_thread(_list)

    async def get_object(self, object_id: int) -> Optional[Object]:
        """Retrieve a single object by ID."""
        logger.info({"manager": "ObjectManager", "operation": "get_object", "object_id": object_id})
        def _get():
            return self.db.query(Object).filter(Object.id == object_id).first()
        return await self.run_in_thread(_get)

    async def create_object(self, name: str, obj_type: str = "MESH", description: Optional[str] = None) -> Object:
        """Create a new object in DB and Blender."""
        logger.info({"manager": "ObjectManager", "operation": "create_object", "name": name, "type": obj_type})
        
        # Create in DB
        def _create_db():
            new_obj = Object(name=name, type=obj_type, description=description)
            self.db.add(new_obj)
            self.db.commit()
            self.db.refresh(new_obj)
            return new_obj
            
        new_obj = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        code = f"""import bpy
mesh = bpy.data.meshes.new(name='{name}_mesh')
new_obj = bpy.data.objects.new(name='{name}', object_data=mesh)
bpy.context.scene.collection.children[0].objects.link(new_obj) if bpy.context.scene.collection.children else bpy.context.scene.collection.objects.link(new_obj)
"""
        await self.blender.execute(code)
        
        return new_obj

    async def update_object(self, object_id: int, **kwargs) -> Optional[Object]:
        logger.info({"manager": "ObjectManager", "operation": "update_object", "object_id": object_id})
        obj = await self.get_object(object_id)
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

    async def delete_object(self, object_id: int) -> bool:
        """Delete an object by ID from DB and Blender."""
        logger.info({"manager": "ObjectManager", "operation": "delete_object", "object_id": object_id})
        obj = await self.get_object(object_id)
        if not obj:
            return False

        obj_name = obj.name

        def _delete_db():
            self.db.delete(obj)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
obj = bpy.data.objects.get('{obj_name}')
if obj:
    bpy.data.objects.remove(obj)
"""
        await self.blender.execute(code)
        return True
