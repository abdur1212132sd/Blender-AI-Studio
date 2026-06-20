# Document 9.2 – Part 2
# MCP Communication Layer (Execution, Streaming, Security & System Reliability)

---

## 1. Objective
Transform the **MCP Communication Layer** from a basic request/response protocol into a **production‑grade communication subsystem** capable of:
- Handling long‑running Blender operations.
- Streaming live progress, logs, and scene updates.
- Securing every message.
- Recovering automatically from network or service failures.
- Monitoring health, performance, and compatibility.

---

## 2. Design Goals
| Goal | Success Criteria |
|------|------------------|
| Live Communication | UI shows sub‑second progress updates for any Blender task. |
| Streaming Responses | Incremental payloads delivered via WebSocket frames, no blocking wait. |
| Long‑Running Tasks | Support tasks up to several minutes, with keep‑alive heart‑beats. |
| Secure Sessions | TLS 1.3, JWT‑based authentication, replay protection. |
| Automatic Recovery | Failures auto‑retry (configurable) without losing state. |
| Retry System | Exponential back‑off, max‑attempts, per‑request idempotency token. |
| Health Monitoring | Latency < 200 ms, CPU/Memory thresholds, alert generation. |
| Real‑Time Events | Event stream delivered to Dashboard within 100 ms of occurrence. |
| Performance Optimisation | Message compression (gzip), request batching, connection pooling. |
| Logging | Structured JSON logs with correlation IDs. |
| Testing | Unit, integration, stress, and fault‑injection suites. |
| Future Compatibility | Version negotiation, deprecation policy. |

---

## 3. Module Extensions (16‑29)
### 3.1 Streaming Engine (Module 16)
* **Transport** – Uses the same underlying WebSocket connection, but enables *binary frames* for low‑latency chunks.
* **Message Types** – `PROGRESS`, `LOG`, `SCENE_UPDATE`, `RENDER_UPDATE`, `STATUS`.
* **Chunk Format** (JSON):
```json
{ "request_id": "...", "type": "PROGRESS", "percent": 42, "timestamp": "2026‑06‑18T14:00:00Z" }
```
* **Back‑pressure** – Client may send `PAUSE` / `RESUME` control frames to throttle heavy logs.
* **Sequence Numbers** – Guarantees ordering; missing packets trigger a *re‑request*.

---

### 3.2 Event Stream Manager (Module 17)
* Central Pub/Sub hub inside the MCP Manager.
* Events are emitted as **CloudEvents‑compatible** JSON:
```json
{ "event_id": "e-12345", "source": "mcp_manager", "type": "TASK_STARTED", "timestamp": "...", "severity": "info", "metadata": { "project_id": "p-01", "session_id": "s-01", "task_id": "t-01" } }
```
* Subscribers: Dashboard UI, Logging Engine, Monitoring Service.
* Guarantees *at‑least‑once* delivery via in‑memory queue with optional persistence.

---

### 3.3 Context Manager (Module 18)
* Stores the **current execution context** in an in‑memory object graph keyed by `session_id`.
* Persists a snapshot to the **Memory Engine** after each `TASK_UPDATED` event (so a recovery can reload).
* Context fields (Project, Scene, Task, Tool, Object, Collection, Mode, Selected Objects, Execution State).
* Provides `get_context(session_id)` API for other modules.

---

### 3.4 Retry Engine (Module 19)
* **Retry Policy** configurable per‑request (`max_attempts`, `initial_delay_ms`, `backoff_factor`).
* Generates an **idempotency token** (UUID) attached to each request; the server must recognise repeats and return the original result.
* Stores a *deduplication cache* for the last N request IDs (default 1000).
* On permanent failure, moves the request to a **Dead‑Letter Queue** and emits `REQUEST_FAILURE` event.

---

### 3.5 Error Recovery Engine (Module 20)\n* **Failure Detection** – monitors WebSocket close codes, heartbeat timeouts, and server error responses.
* **Recovery Flow**:
  1. Detect error → classify (network, server, plugin, session).
  2. If recoverable, invoke **Retry Engine** or **Session Re‑establishment**.
  3. Reload latest **Context Snapshot** from Memory Engine.
  4. Re‑issue pending requests with the same idempotency token.
  5. Emit `RECOVERY_COMPLETE` or `RECOVERY_FAILED` event.
* **Manual Recovery** – Dashboard can trigger `RECOVER_SESSION` via an admin API.

---

### 3.6 Health Monitor (Module 21)
* Periodic probes (every `heartbeat_interval_ms`) to:
  - Measure round‑trip latency.
  - Check CPU/Memory usage of the MCP process (exposed via `/metrics`).
* **Thresholds** – configurable alerts (e.g., latency > 500 ms, memory > 80%).
* Emits `HEALTH_WARN`, `HEALTH_ERROR` events and optionally sends telemetry to a central monitoring service.

---

### 3.7 Security Layer (Module 22)
| Aspect | Implementation |
|--------|----------------|
| Encrypted Communication | TLS 1.3 on the WebSocket (`wss://`). |
| Session Authentication | JWT signed with server‑side RSA‑256; includes `session_id`, `exp`, `iat`. |
| Request Authentication | Each request carries the JWT in the `Authorization: Bearer <token>` header. |
| Response Validation | Server signs the response payload (HMAC‑SHA256) using a per‑session secret. |
| Permission Verification | Tool Registry lists required permissions; MCP validates against the session’s permission set before forwarding. |
| API Key Protection | Optional API‑Key header for service‑to‑service calls (e.g., CI/CD). |
| Replay Protection | Include a monotonically increasing `nonce` in every message; server rejects duplicates. |
| Message Integrity | SHA‑256 hash field in each frame, verified on receipt. |
| Plugin Verification | Add‑on sends its signed manifest (`plugin_manifest.json`) during handshake; MCP validates the signature. |
| Secure Handshake | 1️⃣ TLS handshake → 2️⃣ Server sends `SERVER_HELLO` with supported protocol version. 3️⃣ Client replies with `CLIENT_AUTH` containing JWT. 4️⃣ Mutual verification completes the session. |

---

### 3.8 Performance Manager (Module 23)
* **Compression** – `gzip` optional per‑message (`Content-Encoding` header). |
* **Streaming Optimisation** – Batch small log lines into a single frame when throughput > 500 msg/s. |
* **Request Batching** – When multiple independent commands target the same tool, combine into a single RPC (`batch: true`). |
* **Response Caching** – For idempotent *read* commands, cache results in an in‑process LRU (max 256 entries). |
* **Connection Reuse** – Persistent WebSocket per session; reused across tasks. |
* **Lazy Loading** – Defer loading heavy tool descriptors until the first request for that tool. |
* **Background Workers** – Dedicated thread‑pool for encoding/decoding and compression to keep the I/O thread responsive. |
* **Large Scene Optimisation** – For massive scene updates, send *delta* patches (JSON‑Patch RFC 6902) rather than full scene snapshots.

---

### 3.9 Logging System (Module 24)
* **Structured JSON** log entries with fields: `timestamp`, `level`, `component`, `session_id`, `request_id`, `message`, `correlation_id`.
* **Integration** – Forward logs to the global Logging Engine via the existing **log_sink** endpoint.
* **Log Rotation** – Size‑based (10 MiB) and time‑based (daily) rotation inside `logs/mcp/`.
* **Audit Trail** – Separate immutable audit log (`audit.log`) for security‑relevant events (auth, permission checks, tool execution).

---

### 3.10 Debug Mode (Module 25)
* Activated via `DEBUG=1` environment variable or config flag.
* Exposes:
  - Raw WebSocket frames (hex dump).
  - Full request/response bodies before validation.
  - Execution timeline chart (Gantt‑style) printed to console.
* Debug output is **never** persisted to production logs and is disabled in `PRODUCTION` builds.

---

### 3.11 Compatibility Manager (Module 26)
* Stores **protocol version matrix** (client ↔ server).
* During handshake, selects the highest mutually supported version.
* Maintains a **deprecation registry** – each feature flagged with `deprecated_in` and `removed_in` versions.
* Provides `compatibility_check(feature, client_version)` API; emits `DEPRECATION_WARNING` when a client uses a soon‑to‑be‑removed feature.

---

### 3.12 Failsafe Manager (Module 27)
* On a *critical* error (e.g., unrecoverable plugin crash):
  1. Pause intake of new requests.
  2. Serialize **all pending queues** and current **Context Snapshot** to a durable file `failsafe_state_<session>.json`.
  3. Emit `FAILSAFE_ENGAGED` event.
  4. Wait for operator intervention or automatic restart.
  5. Upon restart, reload the persisted state and replay queued requests.
* Guarantees **zero‑loss** of work; all completed tasks remain marked as finished.

---

### 3.13 Testing Framework (Module 28)
* **Unit Tests** – each module’s pure functions (e.g., retry back‑off calculation, event schema validation).
* **Integration Tests** – spin up a mock MCP Server (Docker container) and run end‑to‑end request/stream sequences.
* **Stress Tests** – simulate 100 concurrent sessions, each with long‑running renders, measuring latency and memory.
* **Fault‑Injection** – network drops, malformed frames, permission mismatches to verify recovery.
* **CI Pipeline** – `npm run test` (or `pytest`) executed on every PR, with coverage threshold >= 90 %.

---

### 3.14 Deployment Requirements (Module 29)
| Environment | Details |
|-------------|---------|
| Development | Run MCP Manager locally (`npm run dev` / `python -m mcp_manager`). Uses self‑signed TLS certificates. |
| Testing | Docker compose with `mcp_server`, `blender_addon_mock`, and a mock database. |
| Production | Deploy as a **Kubernetes Deployment** with side‑car `mcp_server`. TLS certificates managed via **cert‑manager**. Auto‑scaling based on CPU usage. |
| Configuration Profiles | `config/dev.json`, `config/staging.json`, `config/prod.json`. |
| Automatic Updates | Container image tag `latest` pulled via rolling update; health probes ensure zero‑downtime. |
| Version Rollback | Kubernetes rollout rollback or Docker image tag revert. |

---

## 4. Complete MCP Workflow (Enhanced)
```
User → Dashboard → Execution Engine → Connector Layer → MCP Manager → Authentication → Session Manager → Tool Discovery → Tool Registry → Request Builder → Protocol Validator → **Streaming Engine** → MCP Server → Blender Add‑on → Blender API → Blender Execution → **Streaming Updates** → Response Parser → Connector Layer → Dashboard → Memory Engine → Execution History
```
All intermediate steps now generate **events**, **logs**, and **health metrics** that the Dashboard can consume in real time.

---

## 5. Deliverables (Part 2)
- **Streaming Engine** implementation skeleton.
- **Event Stream Manager** with CloudEvents schema.
- **Context Manager** data model and persistence hook.
- **Retry Engine** with idempotency handling.
- **Error Recovery Engine** and manual recovery API.
- **Health Monitor** service exposing `/metrics`.
- **Security Layer** specification (TLS, JWT, signatures).
- **Performance Manager** config (compression, batching).
- **Logging System** integration.
- **Debug Mode** toggle.
- **Compatibility Manager** version negotiation.
- **Failsafe Manager** state‑dump/recovery routine.
- **Automated Testing Framework** (unit, integration, stress, fault‑injection).
- **Deployment Architecture** (Docker/K8s profiles, CI/CD pipeline).

---

## 6. Next Document
The subsequent step is **Stage 9 – Document 9.3 (Blender Add‑on)**, which details the in‑Blender component that receives MCP requests, executes `bpy` commands, monitors the scene, and streams results back to the MCP Layer.

---

*Prepared by Antigravity – 2026‑06‑18*
