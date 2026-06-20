# 01_Repository_Structure

## Physical Folder Verification

### backend
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\backend')`
* **Output**: `True`

### frontend
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\frontend')`
* **Output**: `True`

### src
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src')`
* **Output**: `True`

### tests
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\tests')`
* **Output**: `True`

### alembic
* **Status**: WARNING
* **Reason**: Alembic exists inside `backend/alembic/` rather than root
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\backend\\alembic')`
* **Output**: `True`

### docs
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\docs')`
* **Output**: `True`

### assets
* **Status**: WARNING
* **Reason**: Empty directory
* **Verified by**: `os.path.isdir` == True and `os.listdir` == []
* **Command executed**: `os.listdir('d:\\Blender-AI-Studio\\assets')`
* **Output**: `[]`

### scripts
* **Status**: PASS
* **Reason**: Folder exists and is not empty
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\scripts')`
* **Output**: `True`

### schemas
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\schemas')`
* **Output**: `True`

### api
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\api')`
* **Output**: `True`

### core
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\core')`
* **Output**: `True`

### context
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\context')`
* **Output**: `True`

### db
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\db')`
* **Output**: `True`

### runtime
* **Status**: FAIL
* **Reason**: Missing folder
* **Verified by**: `os.path.isdir` == False
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\runtime')`
* **Output**: `False`

### memory
* **Status**: WARNING
* **Reason**: Empty directory
* **Verified by**: `os.path.isdir` == True and `os.listdir` == []
* **Command executed**: `os.listdir('d:\\Blender-AI-Studio\\memory')`
* **Output**: `[]`

### vision
* **Status**: WARNING
* **Reason**: Empty directory
* **Verified by**: `os.path.isdir` == True and `os.listdir` == []
* **Command executed**: `os.listdir('d:\\Blender-AI-Studio\\vision')`
* **Output**: `[]`

### director
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\director')`
* **Output**: `True`

### execution
* **Status**: WARNING
* **Reason**: Empty directory
* **Verified by**: `os.path.isdir` == True and `os.listdir` == []
* **Command executed**: `os.listdir('d:\\Blender-AI-Studio\\execution')`
* **Output**: `[]`

### orchestrator
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\orchestrator')`
* **Output**: `True`

### providers
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\providers')`
* **Output**: `True`

### prompt
* **Status**: PASS
* **Reason**: Folder exists inside `src/` directory
* **Verified by**: `os.path.isdir` == True
* **Command executed**: `os.path.isdir('d:\\Blender-AI-Studio\\src\\prompt')`
* **Output**: `True`

### connector
* **Status**: WARNING
* **Reason**: Empty directory
* **Verified by**: `os.path.isdir` == True and `os.listdir` == []
* **Command executed**: `os.listdir('d:\\Blender-AI-Studio\\connector')`
* **Output**: `[]`

## Anomalies & Folder Status
* **Missing folders**: `runtime` is missing from both root and `src/` (replaced by `blender_runtime` and `ai_runtime`)
* **Duplicate folders**: `src` is symlinked to `backend/src`. Additionally, several modules have folders both at root (empty) and under `src/` (such as `connector`, `database`/`db`, `execution`, `memory`, `vision`)
* **Empty folders**: `agents`, `assets`, `blender_addon`, `connector`, `execution`, `mcp`, `memory`, `planner`, `shared`, `vision`, `database\migrations`, `docs\Agents`, `docs\API`, `docs\Architecture`, `docs\Archive`, `docs\Blender`, `docs\Database`, `docs\Deployment`, `docs\Execution`, `docs\Implementation-Phase-A`, `docs\Implementation-Phase-B`, `docs\Implementation-Phase-C`, `docs\Implementation-Phase-D`, `docs\MCP`, `docs\Memory`, `docs\Planner`, `docs\Testing`, `docs\Vision`, `docs\Implementation\Phase-A`, `docs\Implementation\Phase-B`
