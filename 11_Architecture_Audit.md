# 11_Architecture_Audit

## Code Quality & Architecture Audit

### Code Annotations (TODO/FIXME/HACK)
* **File**: `11_Architecture_Audit.md` (line 5) [TODO]: `### Code Annotations (TODO/FIXME/HACK)`
* **File**: `11_Architecture_Audit.md` (line 5) [FIXME]: `### Code Annotations (TODO/FIXME/HACK)`
* **File**: `11_Architecture_Audit.md` (line 5) [HACK]: `### Code Annotations (TODO/FIXME/HACK)`
* **File**: `11_Architecture_Audit.md` (line 6) [TODO]: `* **File**: `Code_Quality_Report.md` (line 34) [TODO]: `- **Reason:** Widespread use of `pass`, `TODO: real implementation`, and `raise NotImplementedError`. Entire subsystems exist as empty folders with broken stubs.``
* **File**: `11_Architecture_Audit.md` (line 7) [TODO]: `* **File**: `Master_Repository_Audit.md` (line 213) [TODO]: `* TODO/FIXME: **WARNING** (Some TODOs left in codebase)``
* **File**: `11_Architecture_Audit.md` (line 7) [FIXME]: `* **File**: `Master_Repository_Audit.md` (line 213) [TODO]: `* TODO/FIXME: **WARNING** (Some TODOs left in codebase)``
* **File**: `11_Architecture_Audit.md` (line 8) [TODO]: `* **File**: `Master_Repository_Audit.md` (line 213) [FIXME]: `* TODO/FIXME: **WARNING** (Some TODOs left in codebase)``
* **File**: `11_Architecture_Audit.md` (line 8) [FIXME]: `* **File**: `Master_Repository_Audit.md` (line 213) [FIXME]: `* TODO/FIXME: **WARNING** (Some TODOs left in codebase)``
* **File**: `11_Architecture_Audit.md` (line 9) [TODO]: `* **File**: `Master_Repository_Audit.md` (line 262) [TODO]: `* **High priority:** Clean up TODOs, address async blocking calls.``
* **File**: `11_Architecture_Audit.md` (line 10) [TODO]: `* **File**: `Missing_Modules_Report.md` (line 67) [TODO]: `## Placeholder / TODO Items``
* **File**: `11_Architecture_Audit.md` (line 11) [TODO]: `* **File**: `Missing_Modules_Report.md` (line 69) [TODO]: `No placeholder comments (`TODO`, `FIXME`, `pass`, `NotImplementedError`) were found in the inspected files.``
* **File**: `11_Architecture_Audit.md` (line 11) [FIXME]: `* **File**: `Missing_Modules_Report.md` (line 69) [TODO]: `No placeholder comments (`TODO`, `FIXME`, `pass`, `NotImplementedError`) were found in the inspected files.``
* **File**: `11_Architecture_Audit.md` (line 12) [TODO]: `* **File**: `Missing_Modules_Report.md` (line 69) [FIXME]: `No placeholder comments (`TODO`, `FIXME`, `pass`, `NotImplementedError`) were found in the inspected files.``
* **File**: `11_Architecture_Audit.md` (line 12) [FIXME]: `* **File**: `Missing_Modules_Report.md` (line 69) [FIXME]: `No placeholder comments (`TODO`, `FIXME`, `pass`, `NotImplementedError`) were found in the inspected files.``
* **File**: `11_Architecture_Audit.md` (line 13) [TODO]: `* **File**: `Phase8_Verification_Report.md` (line 9) [TODO]: `- **Details:** Found files like `providers/gemini_provider.py` and `vision/engine.py` containing `TODO: real implementation` and `NotImplementedError("Gemini embeddings not implemented")`. These layers are physically present but functionally void.``
* **File**: `11_Architecture_Audit.md` (line 14) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2449) [TODO]: `## Placeholder / TODO Issues``
* **File**: `11_Architecture_Audit.md` (line 15) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2451) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\typing_extensions.py:[(321, 'pass'), (402, 'pass'), (481, 'pass'), (619, 'pass'), (623, 'pass'), (672, 'pass'), (888, 'pass'), (897, 'pass'), (906, 'pass'), (915, 'pass'), (923, 'pass'), (934, 'pass'), (945, 'pass'), (1930, 'pass'), (1973, 'pass'), (2355, 'pass'), (2847, 'pass'), (2872, 'pass'), (2893, 'pass'), (2897, 'pass'), (3249, 'pass'), (3319, '# TODO: Use inspect.VALUE here, and make the annotations lazily evaluated'), (3354, 'pass'), (3885, 'pass'), (4052, 'pass')]``
* **File**: `11_Architecture_Audit.md` (line 16) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2453) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\autogenerate\render.py:[(769, '# TODO: for non-ascii colname, assign a "key"')]``
* **File**: `11_Architecture_Audit.md` (line 17) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2455) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\autogenerate\compare\constraints.py:[(99, 'pass'), (104, 'pass'), (123, 'pass'), (406, "# TODO: for plugins, let's do is_index_sig / is_uq_sig")]``
* **File**: `11_Architecture_Audit.md` (line 18) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2458) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\ddl\mssql.py:[(163, "# TODO: see why these two alter_columns can't be called"), (399, '# TODO: there can also be a named constraint')]``
* **File**: `11_Architecture_Audit.md` (line 19) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2459) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\ddl\mysql.py:[(230, '# TODO: this is not really covered anymore ?'), (294, '# TODO: if SQLA 1.0, make use of "duplicates_index"'), (401, 'pass')]``
* **File**: `11_Architecture_Audit.md` (line 20) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2460) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\ddl\postgresql.py:[(152, "# TODO: this seems quite a bad idea for a default that's a SQL")]``
* **File**: `11_Architecture_Audit.md` (line 21) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2462) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\operations\batch.py:[(271, '# TODO: we are skipping unnamed reflected CheckConstraint'), (274, 'pass')]``
* **File**: `11_Architecture_Audit.md` (line 22) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2463) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\operations\ops.py:[(123, 'pass'), (1833, '# TODO: make this a little simpler')]``
* **File**: `11_Architecture_Audit.md` (line 23) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2464) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\operations\schemaobj.py:[(140, '# TODO: need event tests to ensure the event')]``
* **File**: `11_Architecture_Audit.md` (line 24) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2466) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\runtime\migration.py:[(1314, '# TODO: we probably need to look for self.to_ inside of heads,')]``
* **File**: `11_Architecture_Audit.md` (line 25) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2469) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\testing\fixtures.py:[(145, 'pass'), (253, 'pass'), (265, '# TODO: make this more flexible about'), (358, '# TODO: conditional comment support')]``
* **File**: `11_Architecture_Audit.md` (line 26) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2471) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\testing\schemacompare.py:[(25, '# TODO: compare constraints, indexes'), (40, '# TODO: datatypes etc')]``
* **File**: `11_Architecture_Audit.md` (line 27) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2472) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\testing\util.py:[(97, '# TODO:')]``
* **File**: `11_Architecture_Audit.md` (line 28) [TODO]: `* **File**: `Repository_Audit_Report.md` (line 2476) [TODO]: `D:\Blender-AI-Studio\backend\.venv\Lib\site-packages\alembic\util\pyfiles.py:[(62, '# TODO: there seem to be zero tests for the package resource codepath')]``
* ... and 540 more comments.

### Duplicate Classes & Code Quality
* Duplicate model class `Collection` exists in both `src/db/models/collection.py` and `src/database/models/collection.py`.
