# Document 9.2 – Part 1
# MCP Communication Layer (Core Architecture & Communication Protocol)

---

## 1. Objective
The **MCP Communication Layer** is a thin, version‑stable protocol that connects the **Blender Connector Layer** with the **Blender MCP Server** (the host of the Blender Add‑on).  It **does not** contain any AI logic, planning, or Blender Python code – its sole responsibility is reliable, secure, and extensible message exchange.

---

## 2. Design Philosophy
The layer must behave like an operating‑system communication stack:
```
Dashboard → Execution Engine → Connector Layer → MCP Manager/Client → MCP Server → Blender Add‑on → Blender API → Blender Engine
```
* **Version stability** – Changing Blender internals only requires updates in the Add‑on; the MCP protocol remains unchanged.
* **Stateless request/response** – Each request carries all context needed (session ID, tool ID, parameters).
* **Bidirectional streaming** – Supports live progress events without blocking the UI.
* **Extensible tool registry** – New tools can be discovered and advertised without code changes.

---

## 3. Primary Responsibilities
| Responsibility | Brief Description |
|----------------|-------------------|
| Manage communication protocol | Encode/decode messages, enforce schema, handle transport (WebSocket/HTTP2). |
| Discover available tools | Query the Add‑on for capabilities and populate the Tool Registry. |
| Register tool capabilities | Store meta‑data (versions, parameters, permissions). |
| Execute tool requests | Forward validated requests to the MCP Server and await responses. |
| Receive execution responses | Parse, normalise, and forward results back to the Connector/Orchestrator. |
| Session lifecycle management | Create, maintain, and terminate per‑project sessions. |
| Secure connections | TLS, token‑based authentication, message signing. |
| Streaming live updates | Push incremental execution logs, progress percentages, and warnings. |
| Error handling & recovery | Detect protocol violations, retry, and surface user‑friendly errors. |
| Compatibility management | Version negotiation and deprecation warnings. |

---

## 4. Architecture Overview
```
User → Dashboard → Execution Orchestrator → Connector Layer → MCP Manager ↔ MCP Client ↔ MCP Server ↔ Blender Add‑on ↔ Blender API ↔ Blender Engine
```
* **MCP Manager** – Central orchestrator, owns the session state and queues.
* **MCP Client** – Low‑level transport (WebSocket/HTTP2) handling reconnection, heart‑beats, and streaming.
* **Session Manager** – Persists session metadata, supports multiple concurrent projects.
* **Tool Discovery Engine** – Scans the Add‑on on start‑up, populates the Registry.
* **Tool Registry** – Global catalogue of every exposed tool.
* **Capability Manager** – Provides fine‑grained capability descriptions per tool.
* **Request Builder** – Constructs validated MCP payloads.
* **Response Parser** – Normalises server responses.
* **Communication State Manager** – Exposes current connection state to the UI.
* **Protocol Validator** – Guarantees message integrity before sending/after receiving.
* **Request / Response Queues** – Guarantees ordering, retries, prioritisation.
* **Event Generator** – Emits high‑level events for logging and UI.
* **Version Manager** – Handles negotiation and compatibility.
* **Configuration Manager** – Runtime‑adjustable protocol knobs (timeouts, retries, compression).

---

## 5. Module Specifications
### 5.1 MCP Manager
* Initialise MCP on application start.
* Create / Close sessions via Session Manager.
* Accept inbound requests from the Connector, forward to Request Queue.
* Listen to Response Queue and dispatch parsed results back.
* Emit events (MCP Started, Connection Created, etc.).

### 5.2 MCP Client
* Transport layer (WebSocket preferred, fallback to HTTP/2 long‑poll).
* Automatic reconnection with exponential back‑off.
* Heart‑beat ping/pong every configurable interval.
* Support binary and JSON payloads.
* Provide streaming callbacks for live execution logs.

### 5.3 Session Manager
* Persist **Session ID**, **Project ID**, **Execution ID**, protocol versions, timestamps.
* Allow lookup by session token for every request/response.
* Expire idle sessions after configurable timeout.

### 5.4 Tool Discovery Engine
* On MCP start, invoke `list_tools` RPC on the Add‑on.
* Populate Tool Registry with returned metadata.
* Refresh on demand (e.g., when a new Add‑on version is installed).

### 5.5 Tool Registry
| Field | Type | Description |
|-------|------|-------------|
| tool_id | string (UUID) | Unique identifier for the tool. |
| name | string | Human‑readable name (e.g., "Mesh Tool"). |
| version | string | SemVer of the tool implementation. |
| category | enum | Mesh, Material, Modifier, … |
| commands | array[string] | Supported command verbs (create, update, delete, read). |
| parameters_schema | JSON Schema | Expected parameter shape per command. |
| permissions | array[string] | Required runtime permissions (file‑write, scene‑write). |
| execution_type | enum | sync, async, streaming |
| speed | enum | fast, normal, heavy |
| dependencies | array[string] | Other tools required before execution. |

### 5.6 Tool Capability Manager
* Reads the **Tool Registry** and exposes a read‑only API `get_capabilities(tool_id)`.
* Guarantees the Planner/Orchestrator never guesses capabilities.

### 5.7 Request Builder
* Input: high‑level request (project, tool, command, params).
* Output: validated MCP JSON payload:
```json
{
  "session_id": "...",
  "request_id": "...",
  "tool_id": "...",
  "command": "create_material",
  "parameters": { … },
  "priority": "normal",
  "timestamp": "2026-06-18T14:00:00Z"
}
```
* Performs **Protocol Validation** before queuing.

### 5.8 Response Parser
* Normalises server responses to a common schema:
```json
{
  "request_id": "...",
  "status": "success|failure",
  "payload": { … },
  "logs": ["…"],
  "execution_time_ms": 123,
  "warnings": [],
  "errors": []
}
```
* Populates **Response Queue** for downstream consumers.

### 5.9 Communication State Manager
* Finite‑state machine with states listed in the specification.
* Exposes `get_state()` for UI bindings.

### 5.10 Protocol Validator
* Checks envelope fields, version compatibility, tool existence, parameter schema.
* Rejects malformed messages with detailed error objects.

### 5.11 Request Queue
* Priority queue (high, normal, low).
* Supports sequential, parallel, delayed, and cancelled sub‑queues.
* Guarantees at‑least‑once delivery; retries on transient network failures.

### 5.12 Response Queue
* Ordered processing; retains failed‑to‑parse responses for later inspection.
* Allows batch UI updates (e.g., progress bar aggregation).

### 5.13 Event Generator
* Emits typed events (`MCP_STARTED`, `TOOL_REGISTERED`, `REQUEST_SENT`, `RESPONSE_RECEIVED`, `EXECUTION_FAILED`, `CONNECTION_CLOSED`).
* Event payload includes timestamps and correlation IDs.

### 5.14 Version Manager
* Negotiates protocol version on the first handshake.
* Stores **Connector**, **Plugin**, **Blender** versions.
* Issues warnings when a tool’s declared version exceeds the negotiated protocol.

### 5.15 Configuration Manager
| Setting | Default | Description |
|---------|---------|-------------|
| timeout_ms | 10000 | Max wait for a response before retry. |
| reconnect_delay_ms | 2000 | Initial reconnection back‑off. |
| heartbeat_interval_ms | 5000 | Ping interval to keep the socket alive. |
| max_retry_attempts | 3 | Number of automatic retries for a request. |
| compression | "gzip" | Enable payload compression. |
| streaming_mode | true | Allow incremental log streaming. |
| debug_level | "info" | Logging verbosity. |
* Configurable via a JSON file (`mcp_config.json`) placed in the workspace root.

---

## 6. Communication Flow (Sequence Overview)
1. **Dashboard** issues a high‑level command (e.g., *Create Material*).
2. **Execution Orchestrator** sends request to **MCP Manager**.
3. **MCP Manager** builds a validated payload via **Request Builder**.
4. Payload is queued in **Request Queue** (priority = normal).
5. **MCP Client** picks the request, opens/maintains a WebSocket to **MCP Server**.
6. **MCP Server** passes the request to the **Blender Add‑on**.
7. Add‑on executes the Blender Python command, streams progress events.
8. Server returns a structured response, which **MCP Client** forwards.
9. **Response Parser** normalises and places it into **Response Queue**.
10. **MCP Manager** consumes the response, updates **Communication State**, and emits an `EXECUTION_FINISHED` event.
11. **Dashboard** receives the event and updates UI accordingly.

---

## 7. Deliverables (Part 1)
* **Enterprise‑grade MCP Architecture diagram** (mermaid flowchart).
* **MCP Manager** implementation skeleton (interface definition).
* **MCP Client** transport abstraction.
* **Session Manager** data model and CRUD API.
* **Tool Discovery Engine** stub with `list_tools` contract.
* **Tool Registry** JSON schema.
* **Tool Capability Manager** read‑only API.
* **Request Builder** with validation logic.
* **Response Parser** normalisation module.
* **Communication State Manager** FSM definition.
* **Protocol Validator** schema‑based validator.
* **Request / Response Queues** (in‑memory priority structures).
* **Event Generator** enumeration of all protocol events.
* **Version Manager** negotiation routine.
* **Configuration Manager** JSON schema and default file.

---

## 8. Next Steps (Stage 9 – Document 9.2 Part 2)
* Implement **execution streaming**, **security (TLS & JWT)**, **health monitoring**, **error recovery**, and **comprehensive unit/integration tests**.
* Add **UML class diagrams** and **sequence diagrams** for each module.
* Define **performance benchmarks** (latency, throughput) and **load‑testing plan**.
* Draft **deployment guide** for the MCP Server (Docker/Kubernetes).

---

*Prepared by Antigravity – 2026‑06‑18*
