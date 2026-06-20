# Vision Engine – Part 3 Design Specification

## 1. Purpose
Part 3 finalises the Vision Engine by defining **how the analysis results are persisted**, **how they are exposed to other system components**, and **how the implementation will be verified**. This bridges the perception layer (Parts 1‑2) with the broader platform (Memory Engine, AI Brain, Dashboard).

## 2. Persistence Model
| Entity | Storage | Primary Key | Retention |
|--------|---------|-------------|-----------|
| `ImageMeta` | Relational table (`vision_images`) in the **Project Database** (PostgreSQL/MySQL) | `image_id` (UUID) | Lifetime of the project |
| `AnalysisPayload` | JSONB column in `vision_images` (or a separate `vision_analysis` table) | `image_id` | Same as `ImageMeta` |
| `AssetMasks` | Object storage bucket (local `storage/vision/masks/` or cloud bucket) | `mask_id` (UUID) linked to `image_id` | Auto‑purge after 30 days unless referenced |
| `FeatureVector` (optional) | Vector index (FAISS/PGVector) for similarity search | `image_id` | Same as `ImageMeta` |

The `ImageMeta` table stores original upload metadata (filename, size, uploader, timestamps). The `AnalysisPayload` column contains the full JSON defined in Parts 1‑2. Indexes on `style`, `palette.primary`, and `objects.type` enable fast lookup for the **Similarity Engine**.

## 3. API Contract (Vision Service)
The Vision Engine is exposed as a **RESTful micro‑service** (or gRPC). Endpoints:
- `POST /v1/analysis` – Accepts multipart form data (`image`, `mode`, optional `metadata`). Returns the JSON payload and `image_id`.
- `GET /v1/analysis/{image_id}` – Retrieves stored analysis.
- `GET /v1/similarity/{image_id}?top=5` – Returns similar assets from the Asset Library.
- `DELETE /v1/analysis/{image_id}` – Soft‑delete (marks for purge).

All responses include `version` and `generated_at` fields for backward compatibility.

## 4. Integration with Memory Engine
1. **Write‑through** – Upon successful analysis, the Vision Service invokes the **Memory Engine API** (`POST /memory/vision`) with the JSON payload. The Memory Engine stores it under the current **Conversation** and **Project** context.
2. **Event Bus** – The Vision Service publishes an `vision.analysis.completed` event (Kafka/RabbitMQ). Subscribers include:
   - **AI Brain** – to trigger planning.
   - **Dashboard** – to update UI in real‑time.
3. **Query API** – The Memory Engine provides `GET /memory/vision/{project_id}` to fetch all analyses for a project, enabling the Planner to construct a holistic project brief.

## 5. Testing & Validation Strategy
### 5.1 Unit Tests
- Each module (Object Detection, Style Detection, etc.) has a pure‑function interface receiving a feature vector and returning a deterministic JSON fragment.
- Mock the underlying ML models with deterministic stubs to verify schema compliance.
### 5.2 Integration Tests
- End‑to‑end test: upload a fixture image, assert that the full JSON payload matches a golden snapshot (excluding UUIDs).
- Validate that the payload is persisted in the database and that the Memory Engine receives the correct event.
### 5.3 Performance Benchmarks
- Measure latency for a single image (CPU‑only) – target ≤ 300 ms total.
- Run load test: 100 concurrent requests, ensure 95th‑percentile latency ≤ 500 ms.
### 5.4 Security Tests
- Verify file‑type validation rejects non‑image MIME types.
- Enforce size limit (≤ 20 MB) and scan for malicious payloads (placeholder).
### 5.5 Regression Guardrails
- Store JSON schema version; on schema change, run compatibility tests ensuring older payloads can still be read.

## 6. Observability & Logging
- Structured logs per module: `{ "module": "style_detection", "duration_ms": 42, "status": "ok" }`.
- Metrics exposed via Prometheus: `vision_request_total`, `vision_request_duration_seconds`, `vision_error_total`.
- Correlate logs with `image_id` for end‑to‑end tracing.

## 7. Deployment Considerations
- Containerise as `vision-engine:1.0` (Dockerfile with CPU‑only base; optional GPU variant).
- Stateless – can be scaled behind a load balancer.
- Configuration via environment variables (`VISION_MODELS_PATH`, `STORAGE_ROOT`).

---
*With Part 3 complete, the Vision Engine specification now covers perception, high‑level semantics, persistence, integration, and validation, ready for implementation.*
