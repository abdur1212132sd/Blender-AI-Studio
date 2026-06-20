import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Animation
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class AnimationManager(BaseManager):
    """Manage Blender Animations using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_animations(self) -> List[Animation]:
        logger.info({"manager": "AnimationManager", "operation": "list_animations"})
        def _list():
            return self.db.query(Animation).all()
        return await self.run_in_thread(_list)

    async def get_animation(self, animation_id: int) -> Optional[Animation]:
        logger.info({"manager": "AnimationManager", "operation": "get_animation", "animation_id": animation_id})
        def _get():
            return self.db.query(Animation).filter(Animation.id == animation_id).first()
        return await self.run_in_thread(_get)

    async def create_animation(self, name: str, frames: int = 250, description: Optional[str] = None) -> Animation:
        logger.info({"manager": "AnimationManager", "operation": "create_animation", "name": name})
        
        def _create_db():
            new_anim = Animation(name=name, frames=frames, description=description)
            self.db.add(new_anim)
            self.db.commit()
            self.db.refresh(new_anim)
            return new_anim
            
        new_anim = await self.run_in_thread(_create_db)
        
        code = f"""import bpy
# Placeholder for animation action creation logic
action = bpy.data.actions.new(name='{name}')
bpy.context.scene.frame_end = {frames}
"""
        await self.blender.execute(code)
        return new_anim

    async def update_animation(self, animation_id: int, **kwargs) -> Optional[Animation]:
        logger.info({"manager": "AnimationManager", "operation": "update_animation", "animation_id": animation_id})
        obj = await self.get_animation(animation_id)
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

    async def delete_animation(self, animation_id: int) -> bool:
        logger.info({"manager": "AnimationManager", "operation": "delete_animation", "animation_id": animation_id})
        anim = await self.get_animation(animation_id)
        if not anim:
            return False

        anim_name = anim.name

        def _delete_db():
            self.db.delete(anim)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        code = f"""import bpy
action = bpy.data.actions.get('{anim_name}')
if action:
    bpy.data.actions.remove(action)
"""
        await self.blender.execute(code)
        return True
