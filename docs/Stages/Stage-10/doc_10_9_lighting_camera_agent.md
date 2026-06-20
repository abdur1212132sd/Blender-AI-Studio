# Lighting & Camera Agent (Intelligent Cinematography AI)

## Objective
The Lighting & Camera Agent is responsible for creating, optimizing, and managing all lighting setups, camera rigs, and cinematographic compositions within Blender AI Studio. It transforms high‑level creative intents into production‑ready lighting and camera configurations that achieve the desired mood, storytelling impact, and visual fidelity.

## Design Philosophy
- **Cinematographer Mindset**: The agent thinks like a senior Director of Photography, applying principles of lighting, exposure, lens optics, and composition.
- **Production‑Ready**: All generated setups must be physically plausible, render‑efficient, and compatible with downstream pipelines (render farms, real‑time engines).
- **Iterative Refinement**: Supports rapid “look‑dev” cycles; suggestions are evaluated and refined through a feedback loop with the Director and Planner agents via the Agent Coordinator.
- **Self‑Evaluation**: Continuously validates lighting balance, histogram distribution, and camera framing against artistic goals.

## Core Capabilities
| Capability | Description |
|------------|-------------|
| **Scene Lighting Analysis** | Parses the scene graph to identify key subjects, materials, and mood keywords; proposes lighting rigs (key, fill, rim, HDRI) accordingly. |
| **Camera Placement & Framing** | Generates camera positions, focal lengths, depth‑of‑field settings, and shot composition (rule‑of‑thirds, lead‑in/out) based on storyboards or director prompts. |
| **Physical Light Simulation** | Uses Blender’s physically‑based rendering (PBR) parameters: intensity (lux), color temperature, IES profiles, shadows, and volumetrics. |
| **Render Optimization** | Balances quality vs. performance: suggests light baking, shadow caching, and adaptive sampling settings. |
| **Look‑Dev Preview** | Provides quick viewport renders, histogram overlays, and LUT previews for artistic approval. |
| **Automatic Fixes** | Detects over‑/under‑exposure, color casts, or conflicting light groups and applies safe corrective adjustments. |
| **Exportable Configurations** | Outputs lighting rigs and camera rigs as reusable Blender collections / assets for downstream pipelines. |

## Interaction Model (Via Agent Coordinator)
1. **Receive Intent** – Director Agent passes a high‑level description (e.g., “moody night with rim lighting”).
2. **Plan Alignment** – Planner Agent supplies constraints (render budget, hardware limits).
3. **Generate Proposal** – Lighting & Camera Agent creates a set of lighting groups and camera rigs.
4. **Self‑Evaluation** – Runs validation checks (exposure histogram, shadow coverage, depth‑of‑field compliance).
5. **Feedback Loop** – Sends results back to Coordinator, which forwards to Director for approval or revision.

## Self‑Evaluation Engine
- **Exposure Metrics**: Histogram peak, dynamic range, glare detection.
- **Composition Metrics**: Subject placement, focal length suitability, eye‑level checks.
- **Performance Metrics**: Estimated render time, memory usage of light caches.
- **Aesthetic Scoring**: Uses a pretrained aesthetic model to rank visual appeal against the Director’s style guide.

## Learning Engine
- **Data Sources**: Annotated lighting packages, cinematography textbooks, professional shot libraries, render logs.
- **Continual Learning**: Incorporates director feedback to fine‑tune lighting presets and camera heuristics.
- **Domain Adaptation**: Adjusts to different pipelines (e.g., real‑time engine vs. offline path‑tracer).

## Testing Framework
- **Unit Tests**: Verify correct translation of mood keywords to light types.
- **Integration Tests**: Simulate end‑to‑end pipelines with Planner and Coordinator, ensuring no dead‑locks.
- **Performance Benchmarks**: Run on benchmark scenes to ensure ≤ 10 % deviation from target render budget.
- **Regression Suite**: Store lighting preset snapshots; diff against new generations.

## Data Interfaces
- **Input**: Natural language intents, storyboards (image references), scene graph JSON, budget constraints.
- **Output**: Blender collection files (`.blend`), camera rig objects, lighting group definitions, preview renders (`.png`).

## Performance & Scalability
- Designed to operate on scenes up to 10 M polygons with ≤ 2 GB RAM usage.
- Parallelizes light analysis using Python’s `concurrent.futures` on multi‑core CPUs.
- Caches intermediate GI probes to avoid recomputation.

## Security & Privacy
- No external network calls; all processing is local.
- Handles proprietary assets securely; does not store scene data beyond the active session.

## Extensibility
- **Plugin Hooks**: Allows external lighting libraries (e.g., Octane, Arnold) via a standardized `LightingProvider` interface.
- **Custom Presets**: Users can add new IES profiles or LUTs via the Coordinator.
- **Future Vision**: Integration with AI‑driven HDRI generation and automated rig‑based motion‑controlled cameras.

---
*This document adheres to the modular agent specification format defined in earlier stages of Blender AI Studio v1.0.*
