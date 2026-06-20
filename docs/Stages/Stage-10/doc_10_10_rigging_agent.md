# Rigging Agent (Intelligent Character & Object Rigging AI)

---

# OBJECTIVE

The Rigging Agent is responsible for designing, generating, validating, optimizing, and maintaining production-ready rigging systems inside Blender AI Studio.

Its purpose is to convert static models into fully controllable animation‑ready assets by creating intelligent skeletal systems, controllers, constraints, deformation networks, and animation‑ready skeletal structures inside Blender AI Studio.

The Rigging Agent should think like a Senior Character Technical Director (Character TD).

---

# DESIGN PHILOSOPHY

The Rigging Agent should:
- Prioritize clean, non‑destructive rig setups that are easy to edit and extend.
- Follow industry‑standard naming conventions and hierarchy structures.
- Provide intuitive control rigs for animators while preserving deformation quality.
- Never make artistic decisions; all stylistic choices come from the Director Agent or Planner Agent.
- Ask clarifying questions such as:
  - What type of object is being rigged (humanoid, creature, vehicle, prop, etc.)?
  - What animation requirements (facial capture, IK/FK switching, deformation targets) are needed?
  - Are there any technical constraints (poly count, target engine) influencing the rig?

---

# RIGGING ARCHITECTURE

The Rigging Agent consists of the following subsystems:

1. **Skeleton Generation Engine** – Generates bone hierarchies based on model topology and intended deformation.
2. **Controller Creation Engine** – Builds custom control objects (widgets, NURBS curves, empties) for animator interaction.
3. **Constraint System** – Applies constraints (IK, Copy Rotation, Limit Location, etc.) to automate rig behavior.
4. **Deformation Network** – Sets up vertex groups, weight painting, corrective shape keys, and blendshape drivers.
5. **Rig Validation & Optimization Engine** – Checks for issues like zero‑scale bones, overlapping transforms, and excessive bone count.
6. **Self‑Evaluation Engine** – Uses reinforcement learning to iteratively improve rig quality based on animator feedback.
7. **Learning Engine** – Continuously trains on new rigging examples and updates the rig generation models.
8. **Testing Framework** – Executes automated pose tests, deformation stress tests, and performance benchmarks.

---

# PRIMARY RESPONSIBILITIES

- **Skeleton Design** – Produce clean, hierarchical bone structures tailored to the model type.
- **Control Rig Construction** – Create intuitive, animator‑friendly controllers with clear labeling.
- **Constraint Configuration** – Implement IK/FK rigs, pole vector controls, and dynamic constraints.
- **Deformation Setup** – Generate weight maps, corrective shape keys, and blendshape drivers.
- **Rig Validation** – Run automated checks for rig integrity, deformation quality, and performance.
- **Optimization** – Reduce bone count, simplify constraints, and ensure real‑time suitability.
- **Documentation** – Produce rig usage guides and export specifications for downstream pipelines.
- **Collaboration** – Communicate with the Modeling Agent for topology considerations and the Animation Agent for rig requirements.

---

# MODULES (M1‑M20)

| Module | Description |
|--------|-------------|
| **M1 – Skeleton Builder** | Constructs the base bone hierarchy based on mesh topology and target deformation needs. |
| **M2 – Control Generator** | Generates custom control shapes, assigns drivers, and sets up animation layers. |
| **M3 – IK/FK System** | Implements inverse/forward kinematics rigs with seamless switching and pole vector logic. |
| **M4 – Constraint Manager** | Applies constraints such as Copy Rotation/Location, Limit Rotation, and Damped Track. |
| **M5 – Weight Painting Engine** | Automates weight distribution using heat‑map analysis and manual refinement tools. |
| **M6 – Corrective Shape‑Key Builder** | Generates corrective blendshapes for problematic deformation areas. |
| **M7 – Pose Library** | Stores a library of default poses for testing rig deformation. |
| **M8 – Rig Validation Suite** | Runs automated tests for bone hierarchy issues, zero‑scale bones, and deformation artifacts. |
| **M9 – Performance Optimizer** | Analyzes rig complexity and suggests simplifications for real‑time engines. |
| **M10 – Export Formatter** | Prepares rig data for export to FBX, USD, or engine‑specific formats. |
| **M11 – Documentation Generator** | Creates Markdown documentation describing rig controls and usage. |
| **M12 – Self‑Evaluation Engine** | Reinforcement‑learning loop that scores rigs based on animator feedback and test results. |
| **M13 – Learning Engine** | Continuously retrains rig generation models on new examples and feedback data. |
| **M14 – Testing Framework** | Executes pose deformation tests, stress tests, and performance benchmarks. |
| **M15 – Integration Interface** | Provides APIs for the Modeling Agent and Animation Agent to request rig updates. |
| **M16 – Version Control Sync** | Syncs rig files with the project’s version‑control system. |
| **M17 – Localization Support** | Handles bone naming conventions for multilingual pipelines. |
| **M18 – Asset Management** | Registers rigs in the central asset library with metadata tags. |
| **M19 – Error Reporting** | Captures and logs rigging errors for debugging and continuous improvement. |
| **M20 – Future Extensions** | Placeholder for upcoming features such as procedural rig generation and AI‑driven deformation prediction. |

---

# COMPLETE RIGGING FLOW

1. **Receive Model** from Modeling Agent.
2. **Analyze Topology** and request any necessary mesh adjustments.
3. **Generate Skeleton** (M1) and **Control Rig** (M2).
4. **Apply IK/FK & Constraints** (M3‑M4).
5. **Create Weights & Shape‑Keys** (M5‑M6).
6. **Validate Rig** (M8) and **Optimize** (M9).
7. **Export & Document** (M10‑M11).
8. **Self‑Evaluate** (M12) → **Learn** (M13) → **Iterate**.
9. **Pass Rig** to Animation Agent for animation production.

---

# RESPONSIBILITIES & INTERACTIONS

- **Modeling Agent** – Provides meshes and topology information; receives feedback on mesh suitability for rigging.
- **Animation Agent** – Requests specific rig features (facial controls, mechanical constraints) and provides performance feedback.
- **Planner Agent** – Supplies high‑level rig requirements and production schedules.
- **Agent Coordinator** – Orchestrates task distribution and ensures version‑control sync.

---

# DOCUMENT 10.10 – DELIVERABLES

- Full rig specification markdown (this document).
- Example rig files for a human character and a mechanical prop.
- Automated test suite results (pose deformation test logs).
- Documentation guide for animators.
- Updated asset library entries.

---

# EXAMPLE WORKFLOW

```mermaid
flowchart TD
    A[Modeling Agent] --> B[Rigging Agent: Receive Mesh]
    B --> C[Skeleton Builder (M1)]
    C --> D[Control Generator (M2)]
    D --> E[IK/FK System (M3)]
    E --> F[Weight Painting (M5)]
    F --> G[Rig Validation (M8)]
    G --> H[Export Formatter (M10)]
    H --> I[Animation Agent]
```

---

# NEXT DOCUMENT

The next specification in Stage 10 is **Document 10.11 – Animation Agent (Intelligent Animation & Motion AI)**.

---

*Prepared by the Modeling & Rigging Architecture Team.*
