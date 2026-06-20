import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Material
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class MaterialManager(BaseManager):
    """Manage Blender materials using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_materials(self) -> List[Material]:
        """Return a list of all materials from DB."""
        logger.info({"manager": "MaterialManager", "operation": "list_materials", "msg": "Listing materials"})
        def _list():
            return self.db.query(Material).all()
        return await self.run_in_thread(_list)

    async def get_material(self, material_id: int) -> Optional[Material]:
        """Retrieve a single material by ID."""
        logger.info({"manager": "MaterialManager", "operation": "get_material", "material_id": material_id})
        def _get():
            return self.db.query(Material).filter(Material.id == material_id).first()
        return await self.run_in_thread(_get)

    async def create_material(self, name: str, description: Optional[str] = None) -> Material:
        """Create a new material in DB and Blender."""
        logger.info({"manager": "MaterialManager", "operation": "create_material", "name": name})
        
        # Create in DB
        def _create_db():
            new_mat = Material(name=name, description=description)
            self.db.add(new_mat)
            self.db.commit()
            self.db.refresh(new_mat)
            return new_mat
            
        new_mat = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        code = f"""import bpy
new_mat = bpy.data.materials.new(name='{name}')
new_mat.use_nodes = True
"""
        await self.blender.execute(code)
        
        return new_mat

    async def update_material(self, material_id: int, **kwargs) -> Optional[Material]:
        logger.info({"manager": "MaterialManager", "operation": "update_material", "material_id": material_id})
        obj = await self.get_material(material_id)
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

    async def delete_material(self, material_id: int) -> bool:
        """Delete a material by ID from DB and Blender."""
        logger.info({"manager": "MaterialManager", "operation": "delete_material", "material_id": material_id})
        mat = await self.get_material(material_id)
        if not mat:
            return False

        mat_name = mat.name

        def _delete_db():
            self.db.delete(mat)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
mat = bpy.data.materials.get('{mat_name}')
if mat:
    bpy.data.materials.remove(mat)
"""
        await self.blender.execute(code)
        return True
