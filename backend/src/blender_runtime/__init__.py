# __init__.py
"""Blender Runtime Engine package.

Provides high‑level control over Blender scenes, objects, materials, physics,
rendering, and live synchronization.  All functionality is built on top of the
existing Connector SDK and MCP server.
"""

from .runtime_engine import RuntimeEngine
from .scene_manager import SceneManager
from .object_manager import ObjectManager
from .collection_manager import CollectionManager
from .material_manager import MaterialManager
# from .texture_manager import TextureManager
from .geometry_nodes_manager import GeometryNodesManager
from .modifier_manager import ModifierManager
from .shader_nodes_manager import ShaderNodesManager
from .camera_manager import CameraManager
from .light_manager import LightManager
from .animation_manager import AnimationManager
# from .rig_manager import RigManager
# from .constraint_manager import ConstraintManager
# from .physics_manager import PhysicsManager
# from .simulation_manager import SimulationManager
from .compositor_manager import CompositorManager
from .render_manager import RenderManager
from .asset_manager import AssetManager
# from .node_manager import NodeManager
# from .transaction_manager import TransactionManager
# from .undo_manager import UndoManager
# from .live_sync import LiveSync
# from .command_executor import CommandExecutor
# from .state_manager import StateManager
