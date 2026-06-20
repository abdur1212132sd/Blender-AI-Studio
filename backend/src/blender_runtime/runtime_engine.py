import asyncio
from .scene_manager import SceneManager
from .collection_manager import CollectionManager
from .object_manager import ObjectManager
from .camera_manager import CameraManager
from .light_manager import LightManager
from .material_manager import MaterialManager
from .modifier_manager import ModifierManager
from .geometry_nodes_manager import GeometryNodesManager
from .shader_nodes_manager import ShaderNodesManager
from .compositor_manager import CompositorManager
from .animation_manager import AnimationManager
from .render_manager import RenderManager
from .asset_manager import AssetManager

class RuntimeEngine:
    """Core runtime engine coordinating scene updates, commands, and synchronization."""

    def __init__(self, mcp_client=None, connector_sdk=None, db_session=None, blender_context=None):
        self.mcp_client = mcp_client
        self.connector_sdk = connector_sdk
        self.db_session = db_session
        self.blender_context = blender_context
        
        kwargs = {"db_session": db_session, "blender_context": blender_context}
        self.scene_manager = SceneManager(**kwargs)
        self.collection_manager = CollectionManager(**kwargs)
        self.object_manager = ObjectManager(**kwargs)
        self.camera_manager = CameraManager(**kwargs)
        self.light_manager = LightManager(**kwargs)
        self.material_manager = MaterialManager(**kwargs)
        self.modifier_manager = ModifierManager(**kwargs)
        self.geometry_nodes_manager = GeometryNodesManager(**kwargs)
        self.shader_nodes_manager = ShaderNodesManager(**kwargs)
        self.compositor_manager = CompositorManager(**kwargs)
        self.animation_manager = AnimationManager(**kwargs)
        self.render_manager = RenderManager(**kwargs)
        self.asset_manager = AssetManager(**kwargs)
        
        self._running = False

    async def start(self):
        self._running = True
        # Initialize connections, subscriptions, etc.
        await self.connector_sdk.connect()
        await self.mcp_client.connect()
        # Start background tasks (e.g., live sync)
        asyncio.create_task(self._live_sync_loop())

    async def stop(self):
        self._running = False
        await self.connector_sdk.disconnect()
        await self.mcp_client.disconnect()

    async def _live_sync_loop(self):
        while self._running:
            # Pull updates from Blender and push to MCP
            await asyncio.sleep(0.1)

    # Example command execution entry point
    async def execute_command(self, command: dict):
        # Dispatch to appropriate manager based on command type
        cmd_type = command.get("type")
        managers = {
            "scene": self.scene_manager,
            "collection": self.collection_manager,
            "object": self.object_manager,
            "camera": self.camera_manager,
            "light": self.light_manager,
            "material": self.material_manager,
            "modifier": self.modifier_manager,
            "geometry_nodes": self.geometry_nodes_manager,
            "shader_nodes": self.shader_nodes_manager,
            "compositor": self.compositor_manager,
            "animation": self.animation_manager,
            "render": self.render_manager,
            "asset": self.asset_manager,
        }
        manager = managers.get(cmd_type)
        if manager and hasattr(manager, "handle_command"):
            await manager.handle_command(command)
        return {"status": "ok"}
