import glob
import os
import re

manager_files = glob.glob("backend/src/blender_runtime/*_manager.py")
for file in manager_files:
    if "base_manager.py" in file:
        continue
    
    with open(file, "r") as f:
        content = f.read()
    
    # We want to add update_X method before delete_X
    # Let's find the class name and the entity name
    basename = os.path.basename(file).replace("_manager.py", "")
    entity_name = basename # e.g., 'scene', 'object'
    class_name = "".join(x.capitalize() for x in basename.split("_")) + "Manager"
    model_name = class_name.replace("Manager", "")
    if basename == "geometry_nodes": model_name = "GeometryNode"
    if basename == "shader_nodes": model_name = "ShaderNode"
    if basename == "compositor": model_name = "CompositorNode"
    if basename == "render": model_name = "RenderSetting"
    
    # Find delete_ method
    delete_pattern = re.search(r'(    async def delete_'+entity_name+r'\(.*?\).*?:)', content)
    if not delete_pattern:
        # maybe it's nodes or something, compositor
        delete_pattern = re.search(r'(    async def delete_.*?\().*?:', content)
        if delete_pattern:
            method_name = delete_pattern.group(0).split("(")[0].split("def ")[1]
            obj_name = method_name.replace("delete_", "")
        else:
            print("No delete found in", file)
            continue
    else:
        obj_name = entity_name
    
    # Let's write the update method
    update_method = f"""
    async def update_{obj_name}(self, {obj_name}_id: int, **kwargs) -> Optional[{model_name}]:
        logger.info({{"manager": "{class_name}", "operation": "update_{obj_name}", "{obj_name}_id": {obj_name}_id}})
        obj = await self.get_{obj_name}({obj_name}_id)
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
"""
    
    # Check if already present
    if f"def update_{obj_name}" not in content:
        # Insert before delete
        content = content.replace(delete_pattern.group(1), update_method.strip("\n") + "\n\n" + delete_pattern.group(1))
        with open(file, "w") as f:
            f.write(content)

# Now update routes
route_files = glob.glob("backend/src/api/routes/*.py")
for file in route_files:
    if os.path.basename(file) in ["health.py", "auth.py", "websockets.py", "projects.py"]:
        continue
    
    with open(file, "r") as f:
        content = f.read()
    
    basename = os.path.basename(file).replace(".py", "")
    
    # We need to find the update schema to import
    # Usually it's imported like: from src.schemas.scene import SceneCreate, SceneResponse
    schema_import = re.search(r'from src\.schemas\.[a-z_]+ import (.*)', content)
    if schema_import and "Update" not in schema_import.group(1):
        # Let's find the Update schema name based on the Response schema name
        response_schema = re.search(r'([A-Za-z]+)Response', schema_import.group(1))
        if response_schema:
            prefix = response_schema.group(1)
            update_schema = prefix + "Update"
            # Add to import
            content = content.replace(schema_import.group(1), schema_import.group(1) + f", {update_schema}")
        else:
            continue
    else:
        # Maybe it's already there or multiline, skip complex parses, just regex search Response and replace
        response_schema = re.search(r'([A-Za-z]+)Response', content)
        if response_schema:
            prefix = response_schema.group(1)
            update_schema = prefix + "Update"
            if update_schema not in content:
                content = re.sub(r'([A-Za-z]+)Response', lambda m: m.group(0) + f", {update_schema}", content, count=1)
        
    # Find delete endpoint
    delete_router = re.search(r'(@router\.delete\(".*?\{([a-z_]+_id)\}"\))', content)
    if delete_router:
        obj_id = delete_router.group(2)
        obj_name = obj_id.replace("_id", "")
        # The manager parameter might be named 'manager' or something else
        manager_param_match = re.search(r'([a-z_]+):\s*[A-Za-z]+Manager\s*=\s*Depends', content)
        manager_param = manager_param_match.group(1) if manager_param_match else "manager"
        
        # update_schema is defined above
        patch_endpoint = f"""
@router.patch("/{{{obj_id}}}", response_model={prefix}Response)
async def update_{obj_name}(
    {obj_id}: int,
    obj_update: {update_schema},
    {manager_param}: {prefix}Manager = Depends(get_{prefix.lower()}_manager if '{prefix.lower()}' != 'geometrynode' else get_geometry_nodes_manager), # simplified
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await {manager_param}.update_{obj_name}({obj_id}, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated
"""
        # We need a proper manager getter name
        getter_name = re.search(r'Depends\((get_.*?manager)\)', content).group(1)
        patch_endpoint = f"""
@router.patch("/{{{obj_id}}}", response_model={prefix}Response)
async def update_{obj_name}(
    {obj_id}: int,
    obj_update: {update_schema},
    {manager_param}: {prefix}Manager = Depends({getter_name}),
    current_user: User = Depends(get_current_user)
):
    try:
        kwargs = obj_update.model_dump(exclude_unset=True)
    except AttributeError:
        kwargs = obj_update.dict(exclude_unset=True) # fallback for pydantic v1
    updated = await {manager_param}.update_{obj_name}({obj_id}, **kwargs)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated
"""
        
        if f"def update_{obj_name}" not in content:
            content = content.replace(delete_router.group(1), patch_endpoint.strip("\n") + "\n\n" + delete_router.group(1))
            with open(file, "w") as f:
                f.write(content)
