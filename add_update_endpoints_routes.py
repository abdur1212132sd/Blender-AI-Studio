import glob
import os
import re

# Now update routes
route_files = glob.glob("backend/src/api/routes/*.py")
for file in route_files:
    if os.path.basename(file) in ["health.py", "auth.py", "websockets.py", "projects.py"]:
        continue
    
    with open(file, "r") as f:
        content = f.read()
    
    basename = os.path.basename(file).replace(".py", "")
    
    # We need to find the update schema to import
    schema_import = re.search(r'from src\.schemas\.[a-z_]+ import (.*)', content)
    if schema_import and "Update" not in schema_import.group(1):
        response_schema = re.search(r'([A-Za-z]+)Response', schema_import.group(1))
        if response_schema:
            prefix = response_schema.group(1)
            update_schema = prefix + "Update"
            content = content.replace(schema_import.group(1), schema_import.group(1) + f", {update_schema}")
        else:
            continue
    else:
        response_schema = re.search(r'([A-Za-z]+)Response', content)
        if response_schema:
            prefix = response_schema.group(1)
            update_schema = prefix + "Update"
            if update_schema not in content:
                content = re.sub(r'([A-Za-z]+)Response', lambda m: m.group(0) + f", {update_schema}", content, count=1)
        else:
            print("No response schema found", file)
            continue
            
    # Find delete endpoint
    delete_router = re.search(r'(@router\.delete\(".*?\{([a-z_]+_id)\}".*?\))', content)
    if delete_router:
        obj_id = delete_router.group(2)
        obj_name = obj_id.replace("_id", "")
        manager_param_match = re.search(r'([a-z_]+):\s*[A-Za-z]+Manager\s*=\s*Depends', content)
        manager_param = manager_param_match.group(1) if manager_param_match else "manager"
        
        getter_name_match = re.search(r'Depends\((get_.*?manager)\)', content)
        if not getter_name_match:
            continue
        getter_name = getter_name_match.group(1)
        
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
    else:
        print("No delete router found", file)
