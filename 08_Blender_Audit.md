# 08_Blender_Audit

## Blender Runtime & IPC Integration Audit

### Status: WARNING
Found direct `bpy` imports. This violates the clean architecture boundary if executed outside of the isolated Blender process.

### Direct `bpy` Import Locations
* **File**: `backend\src\blender_runtime\animation_manager.py` (line 40): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\animation_manager.py` (line 78): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\asset_manager.py` (line 40): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\camera_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\camera_manager.py` (line 87): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\collection_manager.py` (line 46): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\collection_manager.py` (line 86): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\compositor_manager.py` (line 41): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\compositor_manager.py` (line 79): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\geometry_nodes_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\geometry_nodes_manager.py` (line 84): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\light_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\light_manager.py` (line 86): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\material_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\material_manager.py` (line 85): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\modifier_manager.py` (line 46): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\modifier_manager.py` (line 86): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\object_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\object_manager.py` (line 86): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\render_manager.py` (line 40): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\scene_manager.py` (line 45): `await self.blender.execute(f"import bpy; bpy.data.scenes.new(name='{name}')")`
* **File**: `backend\src\blender_runtime\scene_manager.py` (line 81): `await self.blender.execute(f"import bpy; scene = bpy.data.scenes.get('{scene_name}'); bpy.data.scenes.remove(scene) if scene else None")`
* **File**: `backend\src\blender_runtime\shader_nodes_manager.py` (line 45): `code = f"""import bpy`
* **File**: `backend\src\blender_runtime\shader_nodes_manager.py` (line 84): `code = f"""import bpy`
### Blender IPC Check
* **IPC Mechanism**: WebSocket connection between Blender client and Server connector.
* **BlenderContext**: Used for wrapping remote command execution. Avoids import of `bpy` directly on the server.
