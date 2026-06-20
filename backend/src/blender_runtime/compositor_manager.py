import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import CompositorNode
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class CompositorManager(BaseManager):
    """Manage Blender Compositor Nodes using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_nodes(self) -> List[CompositorNode]:
        logger.info({"manager": "CompositorManager", "operation": "list_nodes"})
        def _list():
            return self.db.query(CompositorNode).all()
        return await self.run_in_thread(_list)

    async def get_node(self, node_id: int) -> Optional[CompositorNode]:
        logger.info({"manager": "CompositorManager", "operation": "get_node", "node_id": node_id})
        def _get():
            return self.db.query(CompositorNode).filter(CompositorNode.id == node_id).first()
        return await self.run_in_thread(_get)

    async def create_node(self, name: str, description: Optional[str] = None) -> CompositorNode:
        logger.info({"manager": "CompositorManager", "operation": "create_node", "name": name})
        
        def _create_db():
            new_node = CompositorNode(name=name, description=description)
            self.db.add(new_node)
            self.db.commit()
            self.db.refresh(new_node)
            return new_node
            
        new_node = await self.run_in_thread(_create_db)
        
        # Create in Blender
        code = f"""import bpy
bpy.context.scene.use_nodes = True
bpy.context.scene.node_tree.nodes.new(type='CompositorNodeComposite')
# Simplistic representation of adding a node
"""
        await self.blender.execute(code)
        
        return new_node

    async def update_node(self, node_id: int, **kwargs) -> Optional[CompositorNode]:
        logger.info({"manager": "CompositorManager", "operation": "update_node", "node_id": node_id})
        obj = await self.get_node(node_id)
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

    async def delete_node(self, node_id: int) -> bool:
        logger.info({"manager": "CompositorManager", "operation": "delete_node", "node_id": node_id})
        node = await self.get_node(node_id)
        if not node:
            return False

        def _delete_db():
            self.db.delete(node)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender
        code = f"""import bpy
# Placeholder for node deletion logic
pass
"""
        await self.blender.execute(code)
        return True
