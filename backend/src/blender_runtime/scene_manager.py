import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Scene
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class SceneManager(BaseManager):
    """Manage Blender scenes using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_scenes(self) -> List[Scene]:
        """Return a list of all scenes from DB."""
        logger.info({"manager": "SceneManager", "operation": "list_scenes", "msg": "Listing scenes"})
        def _list():
            return self.db.query(Scene).all()
        return await self.run_in_thread(_list)

    async def get_scene(self, scene_id: int) -> Optional[Scene]:
        """Retrieve a single scene by ID."""
        logger.info({"manager": "SceneManager", "operation": "get_scene", "scene_id": scene_id})
        def _get():
            return self.db.query(Scene).filter(Scene.id == scene_id).first()
        return await self.run_in_thread(_get)

    async def create_scene(self, name: str, description: Optional[str] = None) -> Scene:
        """Create a new scene in DB and Blender."""
        logger.info({"manager": "SceneManager", "operation": "create_scene", "name": name})
        
        # Create in DB
        def _create_db():
            new_scene = Scene(name=name, description=description)
            self.db.add(new_scene)
            self.db.commit()
            self.db.refresh(new_scene)
            return new_scene
            
        new_scene = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        await self.blender.execute(f"import bpy; bpy.data.scenes.new(name='{name}')")
        
        return new_scene

    async def update_scene(self, scene_id: int, **kwargs) -> Optional[Scene]:
        logger.info({"manager": "SceneManager", "operation": "update_scene", "scene_id": scene_id})
        obj = await self.get_scene(scene_id)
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

    async def delete_scene(self, scene_id: int) -> bool:
        """Delete a scene by ID from DB and Blender."""
        logger.info({"manager": "SceneManager", "operation": "delete_scene", "scene_id": scene_id})
        scene = await self.get_scene(scene_id)
        if not scene:
            return False

        scene_name = scene.name

        def _delete_db():
            self.db.delete(scene)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        await self.blender.execute(f"import bpy; scene = bpy.data.scenes.get('{scene_name}'); bpy.data.scenes.remove(scene) if scene else None")
        return True
