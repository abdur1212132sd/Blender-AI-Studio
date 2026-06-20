import os
import shutil
import re
import json

def reorganize():
    src_dir = r"D:\Blender-AI-Studio\f259129c-7e07-4d17-8346-fdcccc1dda7d"
    docs_dir = r"D:\Blender-AI-Studio\docs"
    stages_dir = os.path.join(docs_dir, "Stages")
    impl_dir = os.path.join(docs_dir, "Implementation")

    # Ensure directories
    for i in range(1, 16):
        os.makedirs(os.path.join(stages_dir, f"Stage-{i:02d}"), exist_ok=True)
    for p in ["A", "B", "C", "D"]:
        os.makedirs(os.path.join(impl_dir, f"Phase-{p}"), exist_ok=True)
    os.makedirs(os.path.join(docs_dir, "Architecture"), exist_ok=True)
    os.makedirs(os.path.join(docs_dir, "Tasks_and_Plans"), exist_ok=True)

    def get_dest(filename):
        name_lower = filename.lower()
        
        # Check for phases
        match = re.search(r'phase[-_]?([a-d])', name_lower)
        if match:
            return os.path.join(impl_dir, f"Phase-{match.group(1).upper()}")
            
        # Check for doc_XX_ format
        match = re.search(r'^doc_0?(\d+)_', name_lower)
        if match:
            stage_num = int(match.group(1))
            if 1 <= stage_num <= 15:
                return os.path.join(stages_dir, f"Stage-{stage_num:02d}")
                
        # Check for stageX format
        match = re.search(r'stage[-_]?0?(\d+)', name_lower)
        if match:
            stage_num = int(match.group(1))
            if 1 <= stage_num <= 15:
                return os.path.join(stages_dir, f"Stage-{stage_num:02d}")
        
        if "task" in name_lower or "plan" in name_lower:
            return os.path.join(docs_dir, "Tasks_and_Plans")
            
        return os.path.join(docs_dir, "Architecture")

    stats = {
        "total_md": 0, 
        "total_meta": 0, 
        "total_other": 0,
        "moved": 0, 
        "errors": 0,
        "moved_files": []
    }

    if not os.path.exists(src_dir):
        print(json.dumps({"error": f"Source directory {src_dir} not found."}))
        return

    files_to_move = []
    processed = set()

    for file in os.listdir(src_dir):
        if file in processed:
            continue
            
        src_path = os.path.join(src_dir, file)
        if not os.path.isfile(src_path):
            continue

        if file.endswith(".md"):
            stats["total_md"] += 1
            dest_folder = get_dest(file)
            files_to_move.append((src_path, os.path.join(dest_folder, file)))
            processed.add(file)
            
            # Check for metadata
            meta_file = file + ".metadata.json"
            meta_src = os.path.join(src_dir, meta_file)
            if os.path.exists(meta_src):
                stats["total_meta"] += 1
                files_to_move.append((meta_src, os.path.join(dest_folder, meta_file)))
                processed.add(meta_file)

    # Catch any orphans
    for file in os.listdir(src_dir):
        if file not in processed:
            src_path = os.path.join(src_dir, file)
            if os.path.isfile(src_path):
                stats["total_other"] += 1
                # If it's an orphan metadata file, strip the .metadata.json to find its dest
                if file.endswith(".metadata.json"):
                    base = file.replace(".metadata.json", "")
                    dest_folder = get_dest(base)
                else:
                    dest_folder = get_dest(file)
                files_to_move.append((src_path, os.path.join(dest_folder, file)))
                processed.add(file)

    for src, dest in files_to_move:
        try:
            shutil.move(src, dest)
            stats["moved"] += 1
            stats["moved_files"].append(dest)
        except Exception as e:
            stats["errors"] += 1

    remaining = os.listdir(src_dir)
    if not remaining:
        os.rmdir(src_dir)
        stats["removed_source_dir"] = True
    else:
        stats["removed_source_dir"] = False
        stats["remaining_files"] = remaining

    with open(r"D:\Blender-AI-Studio\move_report.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

if __name__ == "__main__":
    reorganize()
