# Blender AI Studio v1.0

# Stage 13 – Document 13.4

# Execution Scheduler (Enterprise AI Task Scheduling, Dependency Resolution & Runtime Queue Management Framework)

---

# OBJECTIVE

The Execution Scheduler is responsible for intelligently scheduling every Blender execution task before runtime.

Its purpose is to organize execution order, resolve dependencies, balance system resources, support parallel execution where safe, manage runtime queues, monitor scheduling decisions, and ensure efficient project execution.

The Execution Scheduler never executes Blender commands.

Its responsibility is deciding when, where, and how tasks should be executed.

---

# DESIGN PHILOSOPHY

Correct execution depends on correct scheduling.

No task should execute before its dependencies are complete.

No task should waste system resources.

Every task should execute at the correct time.

Scheduling must prioritize:
- Safety
- Efficiency
- Reliability
- Scalability
- Production Quality

---

# ARCHITECTURE OVERVIEW

The Execution Scheduler consists of the following core components:

1. **Task Queue Manager** – Maintains a priority queue of pending execution tasks, supporting dynamic insertion, removal, and reordering.
2. **Dependency Resolver** – Analyzes task DAGs to compute topological order, detect cycles, and enforce dependency constraints.
3. **Resource Allocator** – Tracks CPU/GPU/memory usage, predicts resource footprints of tasks, and assigns execution slots to avoid contention.
4. **Parallel Executor** – Dispatches independent tasks to worker threads/processes, respecting resource limits and ensuring deterministic ordering where required.
5. **Scheduler Policy Engine** – Implements configurable policies (e.g., FIFO, priority‑based, deadline‑aware) and can be extended with custom heuristics.
6. **Monitoring & Feedback Loop** – Receives task completion/failure events, updates task states, and triggers retries or fallback strategies.
7. **Persistence Layer** – Stores task metadata, queue state, and execution logs for auditability and crash recovery.

---

# COMPONENT DETAILS

## 1. Task Queue Manager
- API: `enqueue(task)`, `dequeue()`, `peek()`, `remove(task_id)`
- Supports priority levels (high, normal, low) and optional timestamps for delayed execution.
- Persists queue to a JSON file under `runtime/state/queue.json`.

## 2. Dependency Resolver
- Accepts a list of task definitions each with a `depends_on` array of task IDs.
- Performs a topological sort; if a cycle is detected, raises `DependencyCycleError` with diagnostic information.
- Provides `ready_tasks()` to return tasks whose dependencies are satisfied.

## 3. Resource Allocator
- Maintains a real‑time snapshot of available resources (CPU cores, GPU memory, RAM).
- Each task declares `resource_requirements` (e.g., `cpu:2`, `gpu:1`, `memory:4GB`).
- Uses a bin‑packing algorithm to allocate resources, returning a boolean indicating fit.
- Updates resource view on task start/completion events.

## 4. Parallel Executor
- Spawns a configurable worker pool (default: `max_workers = os.cpu_count()`).
- Executes tasks via `concurrent.futures.ThreadPoolExecutor` for CPU‑bound work or `ProcessPoolExecutor` for isolation.
- Provides `execute(task)` which runs the task's `command` or callable and captures stdout/stderr.
- Handles cancellation requests and propagates exceptions to the Monitoring Loop.

## 5. Scheduler Policy Engine
- Built‑in policies:
  - **FIFO** – Simple first‑in, first‑out.
  - **Priority** – Higher priority tasks pre‑empt lower ones when resources free.
  - **Deadline** – Tasks with earlier deadlines are scheduled first.
- Policy can be swapped at runtime via `set_policy(policy_name)`.
- Supports custom Python plugins that implement a `select_next(ready_tasks, resources)` interface.

## 6. Monitoring & Feedback Loop
- Listens for `task_completed`, `task_failed`, and `task_cancelled` events.
- Updates task status in the Persistence Layer.
- On failure, consults a `RetryStrategy` (exponential backoff, max retries).
- Emits metrics to a Prometheus endpoint for external dashboards.

## 7. Persistence Layer
- Stores `tasks.yaml` (static task definitions) and `queue_state.json` (dynamic queue).
- Uses atomic writes to prevent corruption on crash.
- Provides `load_state()` on scheduler start to resume from the last checkpoint.

---

# WORKFLOW

1. **Task Definition** – Upstream modules (e.g., Command Generation Engine) emit task JSON objects with fields:
   - `id` – Unique identifier.
   - `command` – Callable or script path.
   - `depends_on` – List of task IDs.
   - `resource_requirements` – CPU/GPU/memory spec.
   - `priority` – Integer (higher = more important).
   - `metadata` – Arbitrary key/value pairs (e.g., `stage: geometry`).
2. **Enqueue** – Scheduler receives tasks via `enqueue(task)` API.
3. **Resolve Dependencies** – Dependency Resolver updates internal DAG.
4. **Select Ready Tasks** – `ready_tasks()` returns tasks with no pending dependencies.
5. **Allocate Resources** – Resource Allocator checks each ready task; those that fit are handed to Parallel Executor.
6. **Execute** – Parallel Executor runs tasks, streams logs to the Persistence Layer.
7. **Monitor** – Upon completion/failure, Monitoring Loop updates status, releases resources, and triggers dependent tasks.
8. **Persist** – Queue and task states are saved after each state transition.
9. **Shutdown / Recovery** – On graceful shutdown, scheduler writes final state. On restart, `load_state()` restores pending tasks and resumes execution.

---

# DELIVERABLES
- **Scheduler Core Library** (`scheduler/` Python package) implementing all components.
- **Configuration File** (`scheduler/config.yaml`) exposing tunable parameters (worker count, default policy, resource caps).
- **CLI Wrapper** (`blender_scheduler_cli.py`) for starting the scheduler as a background service.
- **REST API** (`scheduler/api.py`) exposing endpoints:
  - `POST /tasks` – Submit new tasks.
  - `GET /tasks/{id}` – Query task status.
  - `GET /queue` – Inspect current queue.
- **Unit Test Suite** (`tests/`) covering DAG validation, resource allocation edge cases, and failure recovery.
- **Documentation** (`docs/`) with architecture diagram, usage guide, and policy plugin tutorial.

---

# EXAMPLE WORKFLOW
```json
{
  "id": "task_001",
  "command": "python generate_assets.py",
  "depends_on": [],
  "resource_requirements": {"cpu": 4, "gpu": 1, "memory": "8GB"},
  "priority": 10,
  "metadata": {"stage": "object_creation"}
}
```
```json
{
  "id": "task_002",
  "command": "python apply_modifiers.py",
  "depends_on": ["task_001"],
  "resource_requirements": {"cpu": 2, "gpu": 0, "memory": "4GB"},
  "priority": 8,
  "metadata": {"stage": "modifier_execution"}
}
```
When both tasks are submitted, the Scheduler will:
1. Enqueue `task_001` (no dependencies) and `task_002` (depends on `task_001`).
2. Resolve DAG – `task_001` is ready, `task_002` is pending.
3. Allocate resources – if CPU/GPU slots are available, dispatch `task_001`.
4. Upon `task_001` completion, release resources, mark it completed.
5. `task_002` becomes ready; scheduler allocates resources and executes it.
6. All status updates are persisted and exposed via the REST API.
```
---

# NEXT STEPS
1. **Integrate with Command Generation Engine** – Ensure task objects emitted by the CGE conform to the Scheduler’s schema.
2. **Implement Policy Plugins** – Provide sample plugins for
   - *Render‑First*: Prioritize tasks flagged with `metadata.stage == "render"`.
   - *Low‑Priority Background*: Defer non‑critical tasks to idle cycles.
3. **Performance Benchmarking** – Run synthetic workloads to fine‑tune the Resource Allocator thresholds.
4. **Documentation Review** – Add Mermaid diagram illustrating the Scheduler’s data flow (Task → Queue → Resolver → Allocator → Executor → Monitor).
5. **User Acceptance Testing** – Verify that the Scheduler correctly handles edge cases such as circular dependencies, resource starvation, and abrupt worker crashes.
---

# VERIFICATION PLAN
- **Unit Tests** covering DAG cycles, resource allocation failures, and policy decisions.
- **Integration Tests** deploying the Scheduler with a mock Command Generation Engine and simulating a full Blender production pipeline.
- **Load Tests** using 100 concurrent tasks to assess scalability and stability.
- **Manual Review** – Run the Scheduler in a development Blender session, observe task ordering, and confirm that no task starts before its dependencies.
---

# CONCLUSION
The Execution Scheduler is the linchpin that transforms abstract production plans into a reliable, efficient, and safe execution timeline. By enforcing dependency correctness, optimizing resource usage, and providing extensible scheduling policies, it guarantees that Blender AI Studio can operate autonomously at production scale while maintaining the highest standards of quality and reliability.
