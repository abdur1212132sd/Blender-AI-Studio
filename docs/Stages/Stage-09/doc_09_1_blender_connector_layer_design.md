# Document 9.1 – Blender Connector Layer (Enterprise Communication Architecture)

---

## 1. Overview
The **Blender Connector Layer** (BCL) is the *operating‑system‑driver‑like* bridge that isolates the **Dashboard / Execution Orchestrator** from Blender’s internal `bpy` API.  It provides **secure, asynchronous, stateless‑where‑possible** communication, validation, and synchronization.  All commands flow **through** this layer; no other component may directly address the Blender process.

---

## 2. Core Principles
| Principle | What it Means |
|-----------|---------------|
| **Stateless (where possible)** | Requests contain all context needed; the BCL stores only session metadata.
| **Session‑aware** | Every active Blender instance has a unique `session_id` that scopes all traffic.
| **Fault‑tolerant** | Automatic reconnection, queue replay, and graceful degradation.
| **Secure** | Mutual TLS, API‑key / JWT authentication, permission scopes per session.
| **Modular & Event‑driven** | Each module publishes typed events consumed by the Dashboard or Execution Engine.
| **Asynchronous** | Non‑blocking I/O using WebSocket / gRPC streams.
| **Scalable** | Supports multiple concurrent Blender instances (future) via a connection pool.
| **Recoverable** | State snapshots persisted to the Memory Engine to resume after crashes.
| **Version‑independent** | Protocol version negotiation isolates the BCL from Blender version changes.

---

## 3. Architecture Diagram (Mermaid)
```mermaid
flowchart LR
    UI[Dashboard UI] -->|ExecPkg| EO[Execution Orchestrator]
    EO -->|ExecPkg| BCL[Blender Connector Layer]
    BCL -->|MCP Msg| MCP[MCP Communication Layer]
    MCP -->|bpy Cmd| Addon[Blender Add‑on]
    Addon -->|bpy API| Blender[Blender Engine]
    Blender -->|Result| Addon
    Addon -->|MCP Resp| MCP
    MCP -->|Resp| BCL
    BCL -->|Result| EO
    EO -->|Update| UI
```
---

## 4. Modules & Interfaces

### 4.1 Connection Manager
- **Create / Close**: `POST /connections` → returns `session_id`.
- **Heartbeat**: Ping/Pong every 5 s over WebSocket.
- **Auto‑Reconnect**: Exponential back‑off, max 5 attempts.
- **Metrics**: latency, packet loss, concurrent sessions.

### 4.2 Session Manager
Stores immutable session metadata in the **Memory Engine**:
```json
{
  "session_id": "uuid",
  "project_id": "uuid",
  "user_id": "uuid",
  "blender_version": "3.6",
  "plugin_version": "1.0",
  "status": "connected|idle|busy|error",
  "created_at": "ISO8601",
  "last_activity": "ISO8601"
}
```

### 4.3 Command Router
- Receives an **Execution Package** (`exec_pkg`) from the Orchestrator.
- Validates `command_type` and forwards to the **MCP Layer**.
- Maintains a **command‑id ↔ response** map for correlation.

### 4.4 Request Validator
Runs **schema validation** (JSON‑Schema) + **policy checks** before routing:
- Project existence
- Session active
- Asset availability (via Memory Engine)
- Permissions (role‑scoped JWT claims)
- Command format & size limits

### 4.5 Response Manager
- Accepts MCP responses, validates payload integrity, attaches **metadata** (`session_id`, `task_id`, timestamps).
- Updates **Progress Tracker** and surfaces a normalized JSON response to the Orchestrator.

### 4.6 Event Manager
Publishes **typed events** over a Pub/Sub channel (e.g., Redis Streams or internal Node EventEmitter):
- `connection_established`
- `connection_lost`
- `task_started`
- `task_completed`
- `render_started`
- `render_finished`
- `file_transferred`
- `error_occurred`

### 4.7 Status Monitor
Continuously queries the Add‑on for **state snapshots** (`GET /status`).  Emits `status_update` events.

### 4.8 Command Queue Interface
- **Enqueue**: `POST /queue` (idempotent).
- **Dequeue**: internal pull by BCL, respecting priority.
- **Peek** / **Reorder**: admin endpoints for debugging.

### 4.9 File Transfer Interface
Defines a **two‑phase commit** protocol:
1. **Initiate** – `POST /files/init` returns upload URL + token.
2. **Chunked Upload** – HTTP PUT/POST with resumable chunks.
3. **Finalize** – checksum verification, `POST /files/commit`.
*All transfers are encrypted (TLS) and integrity‑checked (SHA‑256).

### 4.10 Heartbeat System
- **Ping**: `{ "session_id": "...", "ts": "..." }`
- **Pong**: echo with server time and latency metric.
- Missed > 3 beats → **auto‑reconnect**.

### 4.11 Security Layer
| Aspect | Mechanism |
|--------|-----------|
| Authentication | JWT signed with RSA‑256; short‑lived (15 min) access token + refresh token.
| Authorization | Scopes: `blender:read`, `blender:write`, `blender:file`.
| Encryption | TLS 1.3 mutual authentication; optional end‑to‑end payload encryption (AES‑GCM).
| Replay Protection | Nonce + timestamp validated ≤ 5 s window.
| API‑Key Validation | For third‑party plugins, HMAC‑signed keys.
| Permission Verification | Cross‑checked against Memory Engine user‑role matrix.

### 4.12 Error Handler
- **Classification**: `connection`, `validation`, `permission`, `timeout`, `unknown`.
- **Payload**: `{ code, message, details, retryable, severity }`.
- **Reporting**: Sends to **Logging System** and emits `error_occurred` event.

### 4.13 Logger
Structured JSON logs stored in `logs/bcl/`. Example entry:
```json
{"timestamp":"2026-06-18T15:12:34Z","module":"connection_manager","level":"info","session_id":"...","msg":"heartbeat_success","latency_ms":12}
```
Log levels: `debug`, `info`, `warn`, `error`.

### 4.14 Performance Manager
- **Batching**: Group small commands (< 64 B) into a single MCP packet.
- **Compression**: Brotli on payloads > 1 KB.
- **Connection Pooling**: Re‑use a single WebSocket per session; multiplex commands via IDs.
- **Caching**: Frequently used static assets (e.g., default HDRIs) cached client‑side with ETag validation.

### 4.15 Version Manager
Negotiates **protocol_version** during handshake.  Maintains a compatibility matrix:
```json
{"supported": ["1.0", "1.1"], "min_blender": "3.5", "max_blender": "3.7"}
```
Warnings emitted if mismatched.

### 4.16 Health Check Engine
Periodically runs self‑diagnostics:
- Socket health
- Add‑on heartbeat
- Memory usage
- Version compatibility
Generates a `/health` JSON report consumed by the Dashboard.

### 4.17 Recovery Engine
On failure it performs:
1. Detect cause (network, crash, version mismatch).
2. Re‑establish WebSocket.
3. Re‑hydrate session from **Memory Engine** snapshot.
4. Replay **in‑flight** commands using stored command‑id map.
5. Emit `recovery_complete` event.

---

## 5. Interaction Flow (Step‑by‑Step)
1. **Dashboard** sends `POST /connections` → BCL creates session.
2. **Orchestrator** constructs an **Execution Package** and posts to `POST /queue`.
3. BCL **Command Router** picks the package, runs **Request Validator**.
4. Validated command is forwarded to **MCP Layer**.
5. **MCP** forwards to **Blender Add‑on**, which executes using `bpy`.
6. Result (or error) travels back through MCP → BCL **Response Manager**.
7. BCL updates **Progress Tracker**, persists result to **Memory Engine**, emits an event.
8. **Dashboard** receives the event and updates UI.

---

## 6. Non‑Functional Requirements
| Requirement | Target |
|-------------|--------|
| **Latency** (command‑to‑response) | ≤ 200 ms for simple commands, ≤ 1 s for heavy file transfers.
| **Throughput** | ≥ 500 commands/s per session (burst), sustained 200 cps.
| **Availability** | 99.9 % uptime (automatic reconnections).
| **Scalability** | Horizontal scale via stateless BCL instances behind a load balancer.
| **Security** | TLS 1.3, JWT‑based auth, audit logging.
| **Observability** | Structured logs, metrics (Prometheus), distributed tracing (OpenTelemetry).
| **Compatibility** | Supports Blender 3.5‑3.7, future forward‑compatible.

---

## 7. Testing Strategy (Outline)
- **Unit Tests** for each module (validation schemas, command routing).
- **Integration Tests** using a mock MCP server that echoes commands.
- **Load Tests** – simulate 100 concurrent sessions, measure latency.
- **Security Tests** – token expiration, replay attacks, permission denial.
- **Failure Injection** – drop packets, kill WebSocket, verify reconnection.
- **End‑to‑End Smoke Test** – full round‑trip from Dashboard → BCL → Mock Add‑on → back.

---

## 8. Deliverables
1. **Design Specification** – this document.
2. **API Contracts** – OpenAPI spec (`bcl_api.yaml`).
3. **Mermaid Architecture Diagram** (included).
4. **Security Checklist**.
5. **Testing Plan** (section 7).
6. **Version Compatibility Matrix**.

---

## 9. Next Document
The subsequent document (**Document 9.2 – MCP Communication Layer**) will detail the protocol, message formats, and handshake between the BCL and the MCP server.

---

*All references to Blender control, AI reasoning, or planning are intentionally excluded.*
