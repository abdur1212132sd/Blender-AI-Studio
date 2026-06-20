import os
import json
from collections import defaultdict
import re

ROOT_DIR = r"D:\Blender-AI-Studio"

def audit_repo():
    stats = {
        "total_folders": 0,
        "total_files": 0,
        "source_files": 0,
        "doc_files": 0,
        "config_files": 0,
        "asset_files": 0,
        "test_files": 0,
        "script_files": 0,
        "other_files": 0,
        "modules": defaultdict(list),
        "stages": defaultdict(int),
        "phases": defaultdict(int),
    }
    
    source_exts = {".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".css", ".sql", ".rs", ".go"}
    doc_exts = {".md", ".txt"}
    config_exts = {".json", ".toml", ".yaml", ".yml", ".ini", ".env", ".gitignore"}
    asset_exts = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".blend"}
    script_exts = {".sh", ".ps1", ".bat"}

    module_dirs = [
        "frontend", "backend", "database", "runtime", "agents", "memory", 
        "planner", "vision", "execution", "mcp", "connector", "blender_addon", 
        "shared", "config", "scripts", "tests"
    ]

    for root, dirs, files in os.walk(ROOT_DIR):
        if ".git" in root:
            continue
            
        stats["total_folders"] += len(dirs)
        stats["total_files"] += len(files)
        
        rel_root = os.path.relpath(root, ROOT_DIR).lower()
        
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in source_exts:
                if "test" in file.lower() or "test" in root.lower():
                    stats["test_files"] += 1
                else:
                    stats["source_files"] += 1
            elif ext in doc_exts:
                stats["doc_files"] += 1
                # Detect Stage
                match_stage = re.search(r'stage[-_]?(\d+)', file.lower())
                if not match_stage:
                    match_stage = re.search(r'stage[-_]?(\d+)', root.lower())
                if match_stage:
                    stats["stages"][f"Stage {int(match_stage.group(1))}"] += 1

                # Detect Phase
                match_phase = re.search(r'phase[-_]?([a-d])', file.lower())
                if not match_phase:
                    match_phase = re.search(r'phase[-_]?([a-d])', root.lower())
                if match_phase:
                    stats["phases"][f"Phase {match_phase.group(1).upper()}"] += 1
            elif ext in config_exts:
                stats["config_files"] += 1
            elif ext in asset_exts:
                stats["asset_files"] += 1
            elif ext in script_exts:
                stats["script_files"] += 1
            else:
                stats["other_files"] += 1
                
            for mod in module_dirs:
                if rel_root.startswith(mod) or (rel_root == "." and mod in root.lower()):
                    stats["modules"][mod].append(os.path.join(rel_root, file))
                    
    with open(os.path.join(ROOT_DIR, "audit_summary.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

if __name__ == "__main__":
    audit_repo()
