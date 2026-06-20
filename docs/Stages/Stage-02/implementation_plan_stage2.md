# Implementation Plan – Blender AI Studio v1.0 – Phase 0 / Stage 2 (Core Foundation)

## Goal
Convert the Phase 0 Stage 1 architectural blueprint into a **production‑grade monorepo** containing a clean‑architecture frontend, backend, shared libraries, configuration, storage, logging, security, testing, and documentation. No AI, Blender, or MCP code is introduced.

## Success Criteria
- All modules listed in the Stage 2 specification are present as code skeletons or concrete implementations.
- The repository builds and runs locally in **development** mode and can be built for **production**.
- Database migrations are runnable and the DB schema matches the design.
- Authentication, API routing, WebSocket, file upload, storage, logging, and security middleware are functional.
- Automated tests (unit, integration, API) run with `npm test` (frontend) and `go test`/`pytest` etc. (backend).
- Documentation generated and placed under `docs/`.
- No references to AI agents, Blender, or MCP.

## Artifacts to Produce
| # | Artifact | Description |
|---|----------|-------------|
| 1 | `README.md` | High‑level project overview, how to run dev/prod, folder layout.
| 2 | Monorepo root `package.json` (or `pnpm-workspace.yaml`) defining workspaces for `frontend`, `backend`, `shared`, `config`.
| 3 | `frontend/` – React (Vite) application with shell UI, routing, theme, global state, component library, auth layout, dashboard shell, notification system, modals, sidebar, top‑nav, error/loading pages.
| 4 | `backend/` – Node/Express (or FastAPI) server with REST, WebSocket, middleware stack, auth, file upload, logging, validation, versioning.
| 5 | `shared/` – Types/interfaces, utility functions, constants used by both sides.
| 6 | `config/` – Configuration loader (dotenv, schema validation with `zod`/`pydantic`).
| 7 | `database/` – Prisma/Migrations (or Sequelize/TypeORM) schema files for all tables (Projects, Users, Settings, Logs, Tasks, Assets, Memory, Files, Uploads, Sessions, Notifications, AuditLogs).
| 8 | `auth/` – JWT based login/register, refresh token flow, role‑based access control.
| 9 | `storage/` – Local filesystem abstraction with future cloud adapters, bucket layout.
|10| `logging/` – Winston (backend) and `loglevel` (frontend) with structured JSON, rotating files.
|11| `security/` – Rate limiting, CORS, CSRF, input sanitization, helmet, secure cookies.
|12| `websocket/` – Socket.io (or ws) server with reconnection logic, event contracts.
|13| `uploads/` – Multer (backend) setup, validation, virus‑scan placeholder.
|14| `state/` – Redux Toolkit (frontend) store slices for user, project, theme, notifications, task progress.
|15| `error/` – Global error handler middleware (backend) and ErrorBoundary (frontend).
|16| `performance/` – Lazy loading routes, code splitting, caching utilities.
|17| `tests/` – Jest + React Testing Library for frontend, Supertest for API, integration tests with a test DB.
|18| `dev-tools/` – ESLint, Prettier, TypeScript strict mode, Git hooks.
|19| `dashboard/` – Empty pages (Dashboard, Projects, Chat, Assets, Uploads, Logs, Settings, Profile, Help) with layout components only.
|20| `docs/` – Architecture docs, API spec (OpenAPI), DB schema diagram (Mermaid), contribution guide.

## Work Breakdown (Task List)
1. **Initialize Monorepo** – workspace config, root scripts (`dev`, `build`, `lint`).
2. **Create Shared Package** – Types for API contracts, DB models, auth payloads.
3. **Setup Configuration System** – env loading, schema validation, default values.
4. **Backend Skeleton** – Express/FastAPI app, versioned router, health endpoint.
5. **Middleware Stack** – logging, error handling, security (rate‑limit, helmet, CORS).
6. **Authentication Module** – JWT, refresh, role middleware, password hashing.
7. **Database Integration** – Prisma schema, migration scripts, seed data.
8. **REST API Endpoints** – CRUD for Projects, Users, Settings, Files, Logs (stub implementations).
9. **WebSocket Server** – connection handling, broadcast helpers, reconnection.
10. **File Upload Service** – Multer config, validation, storage abstraction.
11. **Logging Infrastructure** – Winston transports, request/response loggers.
12. **Frontend Skeleton** – Vite + React TS, root layout, router, theme provider.
13. **Global State Store** – Redux Toolkit slices for auth, project, UI.
14. **Component Library Scaffold** – atoms, molecules, organims directories.
15. **Auth Layout & Protected Routes** – login page, guard HOC.
16. **Dashboard Shell Pages** – empty page components with layout wrappers.
17. **Notification & Modal System** – context + provider.
18. **Sidebar & Top Navigation** – reusable navigation components.
19. **Error & Loading UI** – generic pages and React ErrorBoundary.
20. **Security Frontend** – CSRF token handling, secure cookie setup.
21. **Performance Optimizations** – lazy route loading, code splitting.
22. **Testing Setup** – Jest config, Supertest for backend, CI script.
23. **Documentation Generation** – MkDocs or Docsify, populate with markdown files.
24. **CI/CD Pipeline Stubs** – GitHub Actions workflow files for lint, test, build.
25. **Final Review & Cleanup** – ensure no AI/Blender/MCP references remain.

## Verification Plan
- **Build Tests** – `npm run build` (frontend) and `npm run build` (backend) must succeed.
- **Run Dev Servers** – `npm run dev` starts both services; API reachable at `http://localhost:4000/api/v1`.
- **Auth Flow** – Register → login → receive JWT, access protected endpoint.
- **File Upload** – POST multipart, receive stored path, validation errors on bad files.
- **WebSocket** – Client can connect, receive `ping/pong` and custom events.
- **Logging** – Logs written to `logs/` with JSON structure; request IDs propagated.
- **Security Checks** – Rate limit header, CORS config, CSRF token present.
- **Tests** – `npm test` runs >80% coverage, integration test hits DB.
- **Documentation** – `npm run docs` builds site without errors.

## Deliverables
- Complete monorepo on disk under `C:/Users/servi/.gemini/antigravity-ide/scratch/blender-ai-studio` (or similar).
- All source files, configs, scripts, and documentation.
- `task_stage2.md` checklist tracking progress.
- Updated `implementation_plan_stage2.md` (this file) awaiting final user approval.

---
*When you approve this plan, I will create the `task_stage2.md` checklist and begin implementing the first foundational step (monorepo initialization).*
