import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import RenderSetting
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class RenderManager(BaseManager):
    """Manage Blender Render Settings using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_settings(self) -> List[RenderSetting]:
        logger.info({"manager": "RenderManager", "operation": "list_settings"})
        def _list():
            return self.db.query(RenderSetting).all()
        return await self.run_in_thread(_list)

    async def get_setting(self, setting_id: int) -> Optional[RenderSetting]:
        logger.info({"manager": "RenderManager", "operation": "get_setting", "setting_id": setting_id})
        def _get():
            return self.db.query(RenderSetting).filter(RenderSetting.id == setting_id).first()
        return await self.run_in_thread(_get)

    async def create_setting(self, name: str, res_x: int = 1920, res_y: int = 1080, engine: str = "CYCLES") -> RenderSetting:
        logger.info({"manager": "RenderManager", "operation": "create_setting", "name": name})
        
        def _create_db():
            new_setting = RenderSetting(name=name, resolution_x=res_x, resolution_y=res_y, engine=engine)
            self.db.add(new_setting)
            self.db.commit()
            self.db.refresh(new_setting)
            return new_setting
            
        new_setting = await self.run_in_thread(_create_db)
        
        code = f"""import bpy
bpy.context.scene.render.engine = '{engine}'
bpy.context.scene.render.resolution_x = {res_x}
bpy.context.scene.render.resolution_y = {res_y}
"""
        await self.blender.execute(code)
        return new_setting

    async def update_setting(self, setting_id: int, **kwargs) -> Optional[RenderSetting]:
        logger.info({"manager": "RenderManager", "operation": "update_setting", "setting_id": setting_id})
        obj = await self.get_setting(setting_id)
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

    async def delete_setting(self, setting_id: int) -> bool:
        logger.info({"manager": "RenderManager", "operation": "delete_setting", "setting_id": setting_id})
        setting = await self.get_setting(setting_id)
        if not setting:
            return False

        def _delete_db():
            self.db.delete(setting)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        # Cannot easily "delete" a render setting from blender, just DB clean up.
        return True
