import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Modifier
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class ModifierManager(BaseManager):
    """Manage Blender modifiers using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_modifiers(self) -> List[Modifier]:
        """Return a list of all modifiers from DB."""
        logger.info({"manager": "ModifierManager", "operation": "list_modifiers", "msg": "Listing modifiers"})
        def _list():
            return self.db.query(Modifier).all()
        return await self.run_in_thread(_list)

    async def get_modifier(self, modifier_id: int) -> Optional[Modifier]:
        """Retrieve a single modifier by ID."""
        logger.info({"manager": "ModifierManager", "operation": "get_modifier", "modifier_id": modifier_id})
        def _get():
            return self.db.query(Modifier).filter(Modifier.id == modifier_id).first()
        return await self.run_in_thread(_get)

    async def create_modifier(self, name: str, mod_type: str = "SUBSURF", description: Optional[str] = None) -> Modifier:
        """Create a new modifier in DB and Blender."""
        logger.info({"manager": "ModifierManager", "operation": "create_modifier", "name": name, "type": mod_type})
        
        # Create in DB
        def _create_db():
            new_mod = Modifier(name=name, type=mod_type, description=description)
            self.db.add(new_mod)
            self.db.commit()
            self.db.refresh(new_mod)
            return new_mod
            
        new_mod = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        # Note: Requires an active object to add a modifier to. For demonstration, adds to active object.
        code = f"""import bpy
if bpy.context.active_object:
    bpy.context.active_object.modifiers.new(name='{name}', type='{mod_type}')
"""
        await self.blender.execute(code)
        
        return new_mod

    async def update_modifier(self, modifier_id: int, **kwargs) -> Optional[Modifier]:
        logger.info({"manager": "ModifierManager", "operation": "update_modifier", "modifier_id": modifier_id})
        obj = await self.get_modifier(modifier_id)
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

    async def delete_modifier(self, modifier_id: int) -> bool:
        """Delete a modifier by ID from DB and Blender."""
        logger.info({"manager": "ModifierManager", "operation": "delete_modifier", "modifier_id": modifier_id})
        mod = await self.get_modifier(modifier_id)
        if not mod:
            return False

        mod_name = mod.name

        def _delete_db():
            self.db.delete(mod)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
if bpy.context.active_object:
    m = bpy.context.active_object.modifiers.get('{mod_name}')
    if m:
        bpy.context.active_object.modifiers.remove(m)
"""
        await self.blender.execute(code)
        return True
