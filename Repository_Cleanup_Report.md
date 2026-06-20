# Repository Cleanup Report

## 1. Alembic Revision Chain Broken
- **Severity:** CRITICAL
- **File:** `backend/alembic/versions/202309010001_create_collections_table.py`
- **Line:** 13
- **Reason:** There is a severe `IndentationError` in the migration file (`down_revision` is indented incorrectly). This prevents any migrations from running, executing `alembic heads`, or `alembic current`.
- **Recommended Fix:** Fix the indentation in `202309010001_create_collections_table.py`.

## 2. Missing Database Migrations
- **Severity:** HIGH
- **File:** `backend/alembic/versions/`
- **Reason:** You have created 13 SQLAlchemy models in `db/models.py` (Animation, CompositorNode, RenderSetting, Asset, etc.), but NO matching Alembic migration scripts exist to actually build these tables in the database.
- **Recommended Fix:** Run `alembic revision --autogenerate -m "Add runtime managers"` once the Alembic chain indentation is fixed.

## 3. Root vs Backend Duplicate Source
- **Severity:** HIGH
- **File:** `/src` vs `/backend/src`
- **Reason:** Redundant source code copies exist.
- **Recommended Fix:** `rm -rf D:\Blender-AI-Studio\src`.

## 4. Unused Models and Fake Directories
- **Severity:** MEDIUM
- **File:** `backend/src/database/models/` and `backend/src/db/models/`
- **Reason:** These directories contain older, unused duplicates of the `Scene` and `Collection` models.
- **Recommended Fix:** Delete both directories permanently to avoid module resolution conflicts.

## 5. Unimplemented AI/MCP Directories
- **Severity:** LOW
- **File:** `ai_runtime`, `prompt`, `memory`, `vision`, `orchestrator`
- **Reason:** Skeletons filled with `NotImplementedError`.
- **Recommended Fix:** Wipe these directories clean from the `main` branch until the frontend and core components are fully stable.
