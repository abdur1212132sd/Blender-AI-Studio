# Code Quality Report

## 1. Broken Imports
- **Severity:** CRITICAL
- **File:** `backend/src/api/routes/projects.py`
- **Line:** 4
- **Reason:** Fails to import `Project` from `src.db.models` because the `Project` model was never defined in `backend/src/db/models.py`. This currently crashes the FastAPI server on startup.
- **Recommended Fix:** Either define the `Project` SQLAlchemy model in `db/models.py` or remove the route if projects are not yet implemented.

## 2. Duplicate Base Declarations
- **Severity:** MEDIUM
- **File:** `backend/src/db/session.py`, `backend/src/database/models/scene.py`, `backend/src/database/models/collection.py`
- **Line:** Various
- **Reason:** `declarative_base()` is invoked multiple times. Each invocation creates a distinct SQLAlchemy metadata registry. Models inheriting from different bases cannot easily share relationships.
- **Recommended Fix:** Ensure all models import `Base` strictly from `backend/src/db/session.py`.

## 3. Pydantic Compatibility Warnings
- **Severity:** LOW
- **File:** `backend/src/core/config.py`
- **Line:** 19
- **Reason:** Uses `@validator("CORS_ORIGINS", pre=True)`, which is a deprecated Pydantic V1 syntax. Pytest emits `PydanticDeprecatedSince20` warnings.
- **Recommended Fix:** Refactor to use `@field_validator("CORS_ORIGINS", mode="before")` per Pydantic V2 standards.

## 4. Fake Unit Tests & Mock-Only Integration Tests
- **Severity:** HIGH
- **File:** `tests/blender_runtime/test_*.py`
- **Line:** All test functions
- **Reason:** Every unit test and API test heavily utilizes `MagicMock` and `AsyncMock`. The database logic is entirely mocked (`mock_db`), Blender is mocked (`mock_blender.execute`), and the FastAPI tests override dependencies with mock managers. No real database operations or integration mechanics are actually being verified.
- **Recommended Fix:** Setup a Pytest testing database (e.g., SQLite in-memory). Write real API tests that hit the DB endpoints, and optionally create a mock strategy specifically isolated to the IPC connector layer, rather than mocking the entire manager.

## 5. Placeholder Methods & Dead Code
- **Severity:** MEDIUM
- **File:** `backend/src/blender_runtime/compositor_manager.py` (Line 65), `asset_manager.py` (Line 42), and all `backend/src/vision/`, `ai_runtime/`, `orchestrator/` directories.
- **Reason:** Widespread use of `pass`, `TODO: real implementation`, and `raise NotImplementedError`. Entire subsystems exist as empty folders with broken stubs.
- **Recommended Fix:** Delete AI/Vision folders until they are ready to be implemented. Replace `pass` in managers with proper IPC API string commands.

## 6. Leaky Blender Abstractions
- **Severity:** MEDIUM
- **File:** All `backend/src/blender_runtime/*_manager.py`
- **Line:** Execution logic
- **Reason:** While managers avoid importing `bpy` directly into the Python script scope, they manually construct raw Python scripts containing `import bpy; ...` and pass them as strings to `self.blender.execute()`. This spreads stringified Python code across the entire backend instead of containing it within specific connector SDK functions.
- **Recommended Fix:** Abstract these strings into specific methods inside `BlenderContext` or the `Connector SDK`.
