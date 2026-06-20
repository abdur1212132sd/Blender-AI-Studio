# Document 1 – System Overview

## 1. High‑Level Description
The Blender AI Studio is an end‑to‑end platform that lets a user create, edit, and render complex 3‑D scenes **without ever touching Blender directly**.  Interaction occurs through a web‑based dashboard where the user can:
- Write free‑form textual prompts.
- Upload reference images, concept art, sketches, or existing `.blend` files.
- Manage project assets (textures, models, rigs, etc.).

The system acts as a **virtual Blender artist**.  It interprets the user's intent, plans the creation pipeline, and autonomously drives Blender to produce the final scene and rendered images/videos.

## 2. End‑to‑End Flow
```
User (Dashboard) → AI Front‑End → Vision Engine → Planner Engine → Task Queue →
Execution Orchestrator → Connector Layer → MCP Layer → Blender Add‑on (bpy) →
Blender Engine → Screenshot / Render Output → QA Agent → Planner → … (repeat) →
Final .blend + Rendered assets → Dashboard (User)
```

### 2.1 Communication Paths
| Stage | Component | Communication Mechanism |
|-------|-----------|------------------------|
| UI → AI | **Presentation Layer** (React/Vite) | HTTPS `POST /chat` (JSON) |
| AI → Vision | **Vision Agent** (Python) | Internal in‑process call, shared memory store |
| Planner → Queue | **Planner Agent** → **Task Queue** | In‑memory task objects, persisted to DB |
| Orchestrator → Connector | **Execution Orchestrator** → **Connector Layer** | gRPC / HTTP over MCP protocol |
| Connector → MCP | **Connector** → **MCP Server** | Secure TCP with mutual TLS |
| MCP → Blender | **MCP** → **Blender Add‑on** | Serialized command payload (JSON) over WebSocket |
| Blender → Add‑on | **bpy** actions ↔ **Add‑on** | Callback events, progress packets |
| Add‑on → Orchestrator | **Add‑on** sends status, screenshots, logs | WebSocket messages |
| QA Agent ↔ Planner | Evaluation of outputs, feedback loop | Shared datastore / message queue |

## 3. Layered Architecture
1. **Presentation Layer** – Dashboard UI, authentication, file upload UI.  Emits high‑level intents.
2. **Business Logic Layer** – Handles request routing, session management, permission checks.
3. **AI Layer** – Core LLM, prompt engineering, response generation.
4. **Vision Layer** – Image analysis, feature extraction, style detection.
5. **Memory Layer** – Persistent project‑wide and session‑wide memory (vector store, relational DB).
6. **Planning Layer** – Transforms intent + vision insights into a **plan** (task graph).
7. **Execution Layer** – Orchestrates task execution, retries, and error handling.
8. **Connector Layer** – Validates and translates generic task commands into concrete MCP calls.
9. **MCP Layer** – Manages secure communication with external tooling (Blender Add‑on).
10. **Blender Layer** – The actual Blender process running the **Blender Add‑on** that executes `bpy` commands.

## 4. Data Flow Details
1. **User Request** – JSON payload containing prompt and optional media URLs.
2. **AI Understanding** – LLM produces a structured *Intent* object (type, target assets, style hints).
3. **Vision Enrichment** – Uploaded images are processed; results (detected objects, lighting, camera settings) are merged into the Intent.
4. **Planning** – Planner creates a directed acyclic graph (DAG) of **Task** objects (e.g., *Create Base Mesh → Apply Modifier → Assign Material → Render*), each with priority and dependencies.
5. **Queue Insertion** – Tasks are persisted to the **Task Queue** table and marked `PENDING`.
6. **Orchestration** – Orchestrator pulls tasks, selects the appropriate **Connector Command** (e.g., `CreateObject`, `SetMaterial`).
7. **MCP Transmission** – Connector serialises the command, signs it, sends over TCP to the MCP server running inside the Blender environment.
8. **Add‑on Execution** – The Blender Add‑on receives the command, translates to `bpy` calls, executes, and streams back a **TaskResult** (status, logs, optional screenshot).
9. **Result Integration** – Orchestrator records the result, updates task status, and informs the Planner.
10. **QA Loop** – QA Agent inspects the visual output (via image analysis) and may request plan modifications (e.g., *increase lighting*).
11. **Completion** – When the DAG drains, the final `.blend` file and rendered assets are stored and a download link is returned to the dashboard.

## 5. Architectural Diagrams (described textually)
- **Fig 1 – Global System Diagram**
  - Boxes: *User Dashboard*, *AI Service*, *Vision Service*, *Planner Service*, *Task Queue DB*, *Orchestrator*, *Connector*, *MCP Server*, *Blender + Add‑on*.
  - Arrows showing request flow as described in Section 2.1.
- **Fig 2 – Layer Stack**
  - Vertical stack from top (Presentation) to bottom (Blender) with labelled interfaces.
- **Fig 3 – Task DAG Example**
  - Nodes: `Create Ground Plane`, `Add Tree Model`, `Apply Tree Texture`, `Setup Sun Light`, `Render Preview`.
  - Directed edges showing dependencies.

---
**Key Non‑Functional Requirements**
- **Scalability** – Planner and Orchestrator can run in stateless containers; multiple Blender workers can be added behind a load balancer.
- **Reliability** – Task queue supports persistence, retries, and dead‑letter handling.
- **Security** – All MCP traffic is mutually‑TLS authenticated; commands are signed with HMAC.
- **Observability** – Logs, metrics, and per‑task screenshots are stored in the `logs/` and `storage/` folders.

---
**Document Status** – Completed.

---
*Next steps:* I will mark Document 1 as completed in `task.md` and proceed to Document 2 (Software Architecture).
