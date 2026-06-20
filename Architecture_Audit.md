# Architecture Audit Report

## 1. Project Structure Consistency
- **Severity:** CRITICAL
- **File:** `D:\Blender-AI-Studio\src` vs `D:\Blender-AI-Studio\backend\src`
- **Reason:** The entire source code directory has been duplicated at the repository root (`src`) and inside the `backend` folder (`backend/src`). This breaks modularity, creates diverging codebases, and confuses Python's `PYTHONPATH` resolution. 
- **Recommended Fix:** Delete the root `D:\Blender-AI-Studio\src` directory entirely and standardize on `D:\Blender-AI-Studio\backend\src`.

## 2. Duplicate DB/Database Directories
- **Severity:** HIGH
- **File:** `backend/src/db` and `backend/src/database`
- **Reason:** There are competing directories for SQLAlchemy models. `backend/src/database/models/` contains duplicate definitions of `Scene` and `Collection` that conflict with the centralized `backend/src/db/models.py`. Furthermore, `backend/src/db/models/collection.py` exists as a third duplicate!
- **Recommended Fix:** Delete `backend/src/database` and `backend/src/db/models/`. Keep only `backend/src/db/models.py` and `backend/src/db/session.py`.

## 3. RuntimeEngine Incompleteness
- **Severity:** HIGH
- **File:** `backend/src/blender_runtime/runtime_engine.py`
- **Line:** 10
- **Reason:** `RuntimeEngine` only instantiates `SceneManager`. The other 12 newly developed managers (`CollectionManager`, `ObjectManager`, etc.) are entirely ignored and not initialized by the core engine.
- **Recommended Fix:** Import and instantiate all 13 managers inside `RuntimeEngine.__init__`.

## 4. API Routes Not Registered
- **Severity:** CRITICAL
- **File:** `backend/src/main.py`
- **Line:** 37-44
- **Reason:** Only 5 routers are included in the FastAPI app (`health`, `auth`, `websockets`, `projects`, `collections`). The 12 other runtime API routers (e.g., `/scenes`, `/objects`, `/animations`) are never registered, making them completely inaccessible.
- **Recommended Fix:** Import and call `app.include_router()` for all runtime API routes in `main.py`.

## 5. Dependency Injection - BlenderContext Singleton Violation
- **Severity:** CRITICAL
- **File:** `backend/src/api/routes/*.py`
- **Line:** ~12 (in every route file)
- **Reason:** The `get_blender_context` dependency returns `BlenderContext()` directly, creating a **new connection instance** on every single HTTP request. This will overwhelm the IPC bridge and memory.
- **Recommended Fix:** Initialize a single global instance of `BlenderContext` during app startup and yield it in the dependency.
