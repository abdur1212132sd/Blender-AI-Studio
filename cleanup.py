import os
import json

docs_dir = r"D:\Blender-AI-Studio\docs"
valid_folders = ["Stages", "Implementation", "Tasks_and_Plans"]

stats = {"deleted": 0, "deleted_files": []}

for root, dirs, files in os.walk(docs_dir):
    rel_path = os.path.relpath(root, docs_dir)
    if rel_path == ".":
        continue
        
    is_valid = any(rel_path.startswith(v) for v in valid_folders)
    
    if not is_valid:
        # Delete files in this invalid folder
        for f in files:
            file_path = os.path.join(root, f)
            os.remove(file_path)
            stats["deleted"] += 1
            stats["deleted_files"].append(file_path)

print(json.dumps(stats, indent=2))
