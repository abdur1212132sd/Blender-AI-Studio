# Blender Add‑on – Live Monitoring, Screenshot Engine & Asset Synchronization (Part 2A)

---

## OBJECTIVE
Extend the Blender Add‑on to provide **real‑time monitoring**, **automatic screenshot generation**, **render tracking**, **file & asset synchronization**, **auto‑save**, and **background health monitoring**. The goal is to give the Dashboard a continuous, up‑to‑date view of everything happening inside Blender without interrupting the user’s workflow.

---

## DESIGN GOALS
| Goal | Success Criteria |
|------|------------------|
| Live Scene Monitoring | Scene, object, material, texture changes are streamed to the Dashboard within 200 ms of occurrence. |
| Screenshot Capture | Viewport, camera, wireframe, material, geometry‑node, collection, and object previews are generated automatically on demand or on schedule and delivered as compressed PNG/JPEG. |
| Viewport Streaming | Continuous low‑latency viewport image stream ( adjustable frame‑rate, adaptive quality) visible in the Dashboard. |
| Render Monitoring | Real‑time render progress, pass information and resource usage reported live. |
| File & Asset Sync | All blend files, external assets, textures, models, HDRIs, brushes, node groups, etc., are synchronized to the project storage and reflected in the Dashboard. |
| Auto‑Save | Periodic auto‑save with version history, recovery files, and instant Dashboard notification. |
| Background Monitoring | CPU/Memory/GPU usage, scene complexity, active operators, and job queues are sampled without degrading Blender performance. |
| Event Streaming & Progress Reporting | Every significant operation emits a structured event that the MCP Layer forwards instantly. |
| Resource Analysis | Periodic aggregation of object counts, vertex/polygon totals, material/texture numbers, and render statistics for planner optimisation. |

---

## ADVANCED ARCHITECTURE
```
Dashboard → Connector Layer → MCP Layer → Blender Add‑on →
  Monitoring Engine → Screenshot Engine → Render Monitor →
  Asset Manager → File Synchronizer → Blender Engine
```
Each engine runs as a **lightweight, non‑blocking background task** within the Add‑on, using Blender’s `bpy.app.timers` and `modal` operators where appropriate.

---

## MODULE SPECIFICATIONS

### 19 – Screenshot Engine
- **Supported Modes**: Viewport, Camera, Wireframe, Material Preview, Rendered Preview, Geometry Nodes Preview, Collection, Scene, Object.
- **Metadata per Capture**: `project_id`, `scene_name`, `timestamp`, `camera_name` (if applicable), `resolution`, `view_mode`.
- **Pipeline**:
  1. Request arrives via MCP (or internal schedule).
  2. Engine selects target, sets up off‑screen render (`bpy.ops.render.opengl` for viewport, `bpy.ops.render.render` for full render).
  3. Image is saved to an in‑memory buffer, compressed (`gzip` optional), encoded as Base64, and sent back as a `SCREENSHOT` event.
- **Rate Limiting**: Max one screenshot per 500 ms unless explicitly requested.

### 20 – Live Viewport Stream
- **Implementation**: Modal operator that captures the OpenGL buffer at a configurable frame‑rate (default 10 fps).
- **Adaptive Quality**: Dynamically reduces resolution (e.g., 1920×1080 → 960×540) when average frame time > 100 ms.
- **Compression**: JPEG with quality 75 %; optional WebP for newer Blender builds.
- **Control API**: `START_STREAM`, `PAUSE_STREAM`, `RESUME_STREAM`, `SET_FPS`, `SET_QUALITY`.
- **Back‑pressure**: If the MCP queue is full, the engine auto‑pauses until cleared.

### 21 – Scene Synchronization
- **Hooks**: Register to `bpy.app.handlers.scene_update_post` (or newer `depsgraph_update_post`).
- **Events Emitted**: `SCENE_CREATED`, `SCENE_DELETED`, `SCENE_RENAMED`, `SCENE_SWITCHED`, `SCENE_SAVED`.
- **Payload**: `{ "scene_id": <uuid>, "name": <string>, "action": <enum>, "timestamp": <ISO> }`.
- **Diff Algorithm**: Only send changed properties (e.g., world settings, render engine) to minimise traffic.

### 22 – Object Synchronization
- **Monitored Attributes**: Creation, deletion, rename, transform (location/rotation/scale), visibility, collection membership, modifiers, custom properties, selection, parent/child hierarchy.
- **Change Detection**: Leverage `depsgraph` updates; maintain a hash map of object IDs to last‑known state.
- **Batching**: Group up to 50 object changes into a single `OBJECT_BATCH_UPDATE` event.
- **Reference IDs**: Use persistent UUIDs stored in object custom property `blender_addon_uuid`.

### 23 – Material Synchronization
- **Tracked Changes**: Material creation/deletion, node‑tree edits, texture assignments, shader changes, renames, preview image updates.
- **Node‑Tree Diff**: Serialize node tree to a minimal JSON representation; send only changed nodes.
- **Material Preview**: Generate a 256×256 thumbnail using `bpy.ops.render.preview` and attach to the `MATERIAL_UPDATED` event.

### 24 – Texture Synchronization
- **Monitored Events**: Texture added/removed/updated, missing texture detection, resolution changes, file‑path updates.
- **Automatic Refresh**: When a texture file changes on disk, the engine reloads it (`bpy.data.images.load`) and emits `TEXTURE_REFRESHED`.
- **Metadata**: `{ "texture_id": <uuid>, "path": <string>, "resolution": [w,h], "status": "loaded|missing" }`.

### 25 – Render Monitor
- **Hooks**: Use `bpy.app.handlers.render_pre`, `render_post`, `render_cancel`, `render_stats`.
- **Progress Reporting**: For Blender’s internal render engine, read `bpy.context.scene.render.progress` (or via `bpy.app.timers` polling).
- **Metrics Collected**: `pass_name`, `samples_done`, `samples_total`, `elapsed_time`, `estimated_remaining`, `memory_usage`, `tiles_completed`.
- **Event Types**: `RENDER_STARTED`, `RENDER_PROGRESS`, `RENDER_FINISHED`, `RENDER_FAILED`, `RENDER_CANCELLED`.

### 26 – Render Result Manager
- **Outputs Handled**: Still image preview, final image, animation frame sequence, video files, EXR multilayer outputs.
- **Post‑Processing**: Generate a low‑resolution thumbnail (128×128) for each result, compute SHA‑256 hash, collect EXIF/metadata.
- **Delivery**: The manager emits `RENDER_RESULT` containing URLs (local or cloud) and metadata (`path`, `type`, `frame_range`, `size_bytes`).

### 27 – File Synchronization Engine
- **Scope**: `.blend` files, auto‑save temporary files, cache files, external asset files located under the project root.
- **Change Detection**: File‑system watchdog (`watchdog` Python lib) with debouncing (300 ms).
- **Sync Policy**: Upload changed files to the configured storage backend (local folder, cloud bucket).
- **Events**: `FILE_CREATED`, `FILE_UPDATED`, `FILE_DELETED`, `FILE_RENAMED`.
- **Conflict Resolution**: Timestamp‑based; newer file wins, older version stored as `*.conflict.<timestamp>`.

### 28 – Asset Synchronization
- **Asset Types**: Meshes, materials, textures, HDRIs, brushes, node groups, collections, animation clips, reference images.
- **Metadata Model**:
```json
{ "asset_id": "uuid", "type": "mesh|material|texture|...", "name": "string", "size_bytes": 12345, "hash": "sha256", "created_at": "ISO", "updated_at": "ISO", "dependencies": ["asset_id"] }
```
- **Export**: Asset bundles are packaged as zip archives when requested by the Dashboard.
- **Event**: `ASSET_SYNCED` with the metadata payload.

### 29 – Import Monitor
- **Supported Formats**: FBX, OBJ, GLB, USD, Alembic, images, videos (future audio).
- **Detection**: Hook into `bpy.ops.import_...` operators; wrapper functions fire `IMPORT_STARTED` and `IMPORT_COMPLETED` events.
- **Result Payload**: List of imported object IDs, file path, format, import settings.

### 30 – Export Monitor
- **Supported Formats**: FBX, OBJ, GLB, USD, Alembic, Blend, PNG, EXR, MP4, MOV.
- **Detection**: Wrap `bpy.ops.export_...` similarly to import monitor.
- **History Store**: Append each export entry to a JSON log `export_history.json` inside the project folder.
- **Event**: `EXPORT_COMPLETED` with destination path and format.

### 31 – Auto‑Save Manager
- **Periodic Saves**: Interval configurable (default 5 min). Uses `bpy.ops.wm.save_as_mainfile` with a temporary suffix `.autosave_<timestamp>.blend`.
- **Recovery File**: On crash, the latest auto‑save is loaded automatically on next Blender start; the Add‑on notifies Dashboard via `AUTOSAVE_RECOVERY`.
- **Version History**: Retains last N auto‑saves (configurable, default 10).
- **Notifications**: Emits `AUTOSAVE_COMPLETED` and `AUTOSAVE_DETECTED` events.

### 32 – Background Monitor
- **Metrics Collected**: CPU% (via `psutil`), RAM usage, GPU usage placeholder (future), project folder size, active scene object count, average poly count, running operators/jobs.
- **Sampling Rate**: Every 2 seconds (adjustable).
- **Impact**: Runs in a low‑priority thread; data is cached and only sent when changed beyond a threshold.
- **Event**: `SYSTEM_HEALTH` with a JSON payload.

### 33 – Progress Reporter
- **Unified API**: `report_progress(task_id, percent, message, warnings=[])`.
- **Integration**: Called by long‑running modules (render monitor, file sync, auto‑save, import/export).
- **Message Format**:
```json
{ "task_id": "uuid", "status": "in_progress|completed|failed", "percent": 0‑100, "message": "string", "warnings": ["..."], "timestamp": "ISO" }
```
- **Delivery**: Sent as `PROGRESS_UPDATE` event.

### 34 – Event Streamer
- **Core Function**: Centralised publisher used by all modules.
- **Transport**: Pushes events into the MCP Layer via the existing event queue (see Document 9.2 Part 1). Guarantees ordering and at‑least‑once delivery.
- **Schema**: CloudEvents‑compatible; each event includes `id`, `source`, `type`, `time`, `datacontenttype`, `data`.
- **Reliability**: If the MCP queue is unavailable, events are buffered locally (max 10 MB) and flushed once connectivity is restored.

### 35 – Resource Analyzer
- **Scheduled Runs**: Every 30 seconds or on explicit request.
- **Collected Data**: Object count, total vertices, total polygons, material count, texture count, collection count, animation count, render statistics (samples, tiles, time).
- **Output**: `RESOURCE_ANALYSIS` event containing a summary JSON.
- **Use‑Case**: Planner uses this data to suggest optimisation strategies (e.g., reduce poly count, merge materials).

---

## MONITORING FLOW
```
Dashboard → Connector Layer → MCP Layer → Blender Add‑on →
  Scene Monitor → Object Monitor → Render Monitor → Screenshot Engine →
  Progress Reporter → Dashboard
```
All modules emit events into the **Event Streamer**, ensuring the Dashboard maintains a live, authoritative view of Blender.

---

## DELIVERABLES (Part 2A)
- Screenshot Engine
- Live Viewport Stream
- Scene Synchronization
- Object Synchronization
- Material Synchronization
- Texture Synchronization
- Render Monitor
- Render Result Manager
- File Synchronization Engine
- Asset Synchronization
- Import Monitor
- Export Monitor
- Auto‑Save Manager
- Background Monitor
- Progress Reporter
- Event Streamer
- Resource Analyzer

The design completes **Stage 9 – Document 9.3 (Part 2A)**. Later work (Part 2B) will address security hardening, crash recovery, deployment, testing, and production‑grade performance tuning.

---

*Prepared by Antigravity – 2026‑06‑18*
