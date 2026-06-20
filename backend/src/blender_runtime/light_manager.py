import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Light
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class LightManager(BaseManager):
    """Manage Blender lights using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_lights(self) -> List[Light]:
        """Return a list of all lights from DB."""
        logger.info({"manager": "LightManager", "operation": "list_lights", "msg": "Listing lights"})
        def _list():
            return self.db.query(Light).all()
        return await self.run_in_thread(_list)

    async def get_light(self, light_id: int) -> Optional[Light]:
        """Retrieve a single light by ID."""
        logger.info({"manager": "LightManager", "operation": "get_light", "light_id": light_id})
        def _get():
            return self.db.query(Light).filter(Light.id == light_id).first()
        return await self.run_in_thread(_get)

    async def create_light(self, name: str, light_type: str = "POINT", description: Optional[str] = None) -> Light:
        """Create a new light in DB and Blender."""
        logger.info({"manager": "LightManager", "operation": "create_light", "name": name, "type": light_type})
        
        # Create in DB
        def _create_db():
            new_light = Light(name=name, type=light_type, description=description)
            self.db.add(new_light)
            self.db.commit()
            self.db.refresh(new_light)
            return new_light
            
        new_light = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        code = f"""import bpy
light_data = bpy.data.lights.new(name='{name}_data', type='{light_type}')
new_light = bpy.data.objects.new(name='{name}', object_data=light_data)
bpy.context.scene.collection.children[0].objects.link(new_light) if bpy.context.scene.collection.children else bpy.context.scene.collection.objects.link(new_light)
"""
        await self.blender.execute(code)
        
        return new_light

    async def update_light(self, light_id: int, **kwargs) -> Optional[Light]:
        logger.info({"manager": "LightManager", "operation": "update_light", "light_id": light_id})
        obj = await self.get_light(light_id)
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

    async def delete_light(self, light_id: int) -> bool:
        """Delete a light by ID from DB and Blender."""
        logger.info({"manager": "LightManager", "operation": "delete_light", "light_id": light_id})
        light = await self.get_light(light_id)
        if not light:
            return False

        light_name = light.name

        def _delete_db():
            self.db.delete(light)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
light = bpy.data.objects.get('{light_name}')
if light:
    bpy.data.objects.remove(light)
"""
        await self.blender.execute(code)
        return True
