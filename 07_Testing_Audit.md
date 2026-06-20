# 07_Testing_Audit

## Real Pytest Execution Report

### Status: PASS
All tests passed successfully.

* **Passed**: 39
* **Failed**: 0
* **Skipped**: 0
* **Warnings**: 40

## Command Execution Proof

Command executed: `python -m pytest -v`
Exit code: 0
Output:
```


src\schemas\shader_nodes.py:15
  d:\Blender-AI-Studio\src\schemas\shader_nodes.py:15: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.13/migration/
    class ShaderNodeResponse(ShaderNodeBase):

tests/blender_runtime/test_animation_api.py: 2 warnings
tests/blender_runtime/test_asset_api.py: 2 warnings
tests/blender_runtime/test_camera_api.py: 2 warnings
tests/blender_runtime/test_collection_api.py: 2 warnings
tests/blender_runtime/test_compositor_api.py: 2 warnings
tests/blender_runtime/test_geometry_nodes_api.py: 2 warnings
tests/blender_runtime/test_light_api.py: 2 warnings
tests/blender_runtime/test_material_api.py: 2 warnings
tests/blender_runtime/test_modifier_api.py: 2 warnings
tests/blender_runtime/test_object_api.py: 2 warnings
tests/blender_runtime/test_render_api.py: 2 warnings
tests/blender_runtime/test_scene_api.py: 2 warnings
tests/blender_runtime/test_shader_nodes_api.py: 2 warnings
  C:\Users\servi\AppData\Local\Programs\Python\Python310\lib\site-packages\httpx\_client.py:690: DeprecationWarning: The 'app' shortcut is now deprecated. Use the explicit style 'transport=WSGITransport(app=...)' instead.
    warnings.warn(message, DeprecationWarning)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================= 39 passed, 40 warnings in 3.55s =======================
```
