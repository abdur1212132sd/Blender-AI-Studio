# Blender Add-on – Core Architecture & Runtime Integration (Part 1)

---

## OBJECTIVE
The **Blender Add‑on** is the software component installed inside Blender. It acts as the execution bridge between Blender AI Studio and the Blender Python API (`bpy`). The Add‑on receives commands from the MCP Communication Layer, validates them, executes Blender operations, monitors the Blender environment, and returns results back to the Dashboard. It must *never* contain AI logic, planning, or creative decision‑making – its responsibility is execution, monitoring, synchronization, and reporting.

---

## DESIGN PHILOSOPHY
The Add‑on behaves like a lightweight operating‑system service running inside Blender. It remains active while Blender is open and continuously listens for incoming requests. Every Blender operation must pass through the Add‑on before reaching the `bpy` API, ensuring consistent validation, security, and telemetry.

---

## PRIMARY RESPONSIBILITIES
- Connect with Blender AI Studio
- Authenticate communication
- Receive MCP requests
- Validate execution requests
- Execute Blender Python commands
- Monitor Blender state and scene changes
- Capture execution results
- Send responses back to the Dashboard
- Report errors
- Maintain synchronization

---

## ADD‑ON ARCHITECTURE
```
Blender AI Studio
   ↓
Connector Layer
   ↓
MCP Communication Layer
   ↓
Blender Add‑on
   ↓
Execution Controller
   ↓
Blender Python API (bpy)
   ↓
Blender Engine
   ↓
Execution Result
   ↓
Dashboard
```

---

## MODULES

### 1. Add‑on Registration System
- Register / Unregister Add‑on with Blender’s Add‑on Manager
- Load preferences, check compatibility, register operators, panels, timers, handlers, background services
- Auto‑start after activation

### 2. Runtime Manager
- Start / Pause / Resume / Restart / Shutdown runtime
- Monitor runtime state, handle unexpected failures, keep service alive for the Blender session

### 3. Connection Manager
- Maintain bidirectional communication with Blender AI Studio
- Connect, disconnect, reconnect, heartbeat, timeout detection, automatic recovery, session verification

### 4. Authentication Manager
- Validate Dashboard identity and MCP session
- Verify plugin & connector versions, validate tokens, reject unauthorized requests

### 5. Session Manager
- Store session metadata: Session ID, Project ID, User ID, Blender version, OS, current file, current scene, connection status, execution status, plugin version

### 6. Command Receiver
- Receive MCP requests, validate format, queue and prioritize commands, forward valid requests, reject malformed ones (no direct bpy calls here)

### 7. Command Validator
- Check required parameters, supported tool, execution permissions, current Blender mode, object/scene availability, version compatibility, reject malformed commands immediately

### 8. Execution Controller
- Sole module allowed to invoke `bpy`
- Read validated commands, prepare execution, select appropriate executor, track execution, return results, handle failures

### 9. bpy Bridge
- Translate validated requests into concrete Blender Python operations
- Create / modify / delete / read objects, manage collections, scenes, cameras, lights, materials, modifiers, animations, render settings
- Expose a clean, modular interface for the Execution Controller

### 10. Scene Monitor
- Continuously observe active scene: name, status, collections, objects, object count, active camera, world settings, frame range, render engine
- Keep Dashboard informed of current scene state

### 11. Object Monitor
- Track object‑level changes: creation, deletion, rename, transform, visibility, parenting, modifiers, collections, selection, active object
- Emit events for each change

### 12. Mode Monitor
- Detect Blender mode changes (Object, Edit, Sculpt, Vertex Paint, Weight Paint, Texture Paint, Pose, Animation)
- Adjust execution behavior based on active mode

### 13. Event Manager
- Generate runtime events (Add‑on started, connection established, scene changed, object created/deleted, execution started/finished/failed, render started/finished)
- Stream events to the MCP Layer

### 14. Status Manager
- Maintain Add‑on status states: Initializing, Connecting, Connected, Waiting, Executing, Paused, Rendering, Recovering, Error, Disconnected, Shutdown
- Dashboard displays exact runtime state

### 15. Health Monitor
- Verify Add‑on running, runtime health, active connection, scene accessibility, Python availability, memory/CPU usage, execution queue health
- Emit warnings before failures

### 16. Logging Engine
- Record runtime start/stop, connections, commands, execution time, warnings, errors, scene/object changes, recovery events
- Integrate with global Logging System

### 17. Error Handler
- Manage execution failures, invalid commands, missing objects/scenes, connection failures, timeouts, unexpected exceptions
- Provide error code, description, severity, suggested recovery actions

### 18. Performance Manager
- Optimize command execution, scene/object queries, memory usage, background processing, caching, event streaming, large‑scene performance
- Ensure lightweight operation even in complex projects

---

## ADD‑ON FLOW
```
Dashboard → Connector Layer → MCP Layer → Blender Add‑on → Authentication → Command Receiver → Command Validator → Execution Controller → bpy Bridge → Blender → Execution Result → Event Manager → Dashboard
```

---

## DELIVERABLES (Part 1)
- Enterprise Blender Add‑on Architecture
- Registration System
- Runtime Manager
- Connection Manager
- Authentication Manager
- Session Manager
- Command Receiver
- Command Validator
- Execution Controller
- bpy Bridge
- Scene Monitor
- Object Monitor
- Mode Monitor
- Event Manager
- Status Manager
- Health Monitor
- Logging Engine
- Error Handler
- Performance Manager

The design above completes **Stage 9 – Document 9.3 (Part 1)**. Subsequent work will cover screenshot capture, render monitoring, file transfer, asset synchronization, security hardening, recovery workflows, testing, and deployment in **Part 2**.
