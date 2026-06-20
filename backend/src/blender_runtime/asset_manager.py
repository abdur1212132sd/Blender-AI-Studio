import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Asset
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class AssetManager(BaseManager):
    """Manage Blender Assets using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_assets(self) -> List[Asset]:
        logger.info({"manager": "AssetManager", "operation": "list_assets"})
        def _list():
            return self.db.query(Asset).all()
        return await self.run_in_thread(_list)

    async def get_asset(self, asset_id: int) -> Optional[Asset]:
        logger.info({"manager": "AssetManager", "operation": "get_asset", "asset_id": asset_id})
        def _get():
            return self.db.query(Asset).filter(Asset.id == asset_id).first()
        return await self.run_in_thread(_get)

    async def create_asset(self, name: str, path: str, description: Optional[str] = None) -> Asset:
        logger.info({"manager": "AssetManager", "operation": "create_asset", "name": name})
        
        def _create_db():
            new_asset = Asset(name=name, path=path, description=description)
            self.db.add(new_asset)
            self.db.commit()
            self.db.refresh(new_asset)
            return new_asset
            
        new_asset = await self.run_in_thread(_create_db)
        
        code = f"""import bpy
# Placeholder logic for importing an asset or marking object as asset
pass
"""
        await self.blender.execute(code)
        return new_asset

    async def update_asset(self, asset_id: int, **kwargs) -> Optional[Asset]:
        logger.info({"manager": "AssetManager", "operation": "update_asset", "asset_id": asset_id})
        obj = await self.get_asset(asset_id)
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

    async def delete_asset(self, asset_id: int) -> bool:
        logger.info({"manager": "AssetManager", "operation": "delete_asset", "asset_id": asset_id})
        asset = await self.get_asset(asset_id)
        if not asset:
            return False

        def _delete_db():
            self.db.delete(asset)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        return True
