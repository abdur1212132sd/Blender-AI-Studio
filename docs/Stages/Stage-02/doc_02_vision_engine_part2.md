# Vision Engine – Part 2 Design Specification

## 1. Overview
The **Part 2** of the Vision Engine expands the analysis beyond basic object detection to capture high‑level artistic attributes and cross‑image intelligence. These modules enable the AI Brain to reason about **style**, **colour palette**, **composition**, and **relationships** between multiple reference images, providing rich context for downstream planning.

## 2. Modules
| Module | Purpose | Key Outputs |
|--------|---------|-------------|
| **Style Detection** | Classifies the visual style (e.g., *Pixar, Anime, Cyber‑punk, Low‑poly, Photorealistic*) using a fine‑tuned classification model. | `style: string`, `style_confidence: number (0‑1)` |
| **Color Analysis** | Extracts dominant, secondary and accent colours, computes saturation, contrast, and colour harmony metrics. | `palette: { primary: "#hex", secondary: "#hex", accent: "#hex" }`, `harmony_score: number` |
| **Composition Analysis** | Evaluates rule‑of‑thirds, symmetry, depth cues, focal points and perspective layout. | `composition: { rule_of_thirds: bool, symmetry: bool, depth: "flat|mid|deep" }` |
| **Multi‑Image Fusion** | When multiple images are supplied (e.g., reference set), merges their attribute sets, resolves conflicts, and produces a consolidated project‑level summary. | `merged_analysis: object` |
| **Similarity Engine** | Computes visual similarity (feature‑vector cosine similarity) between the uploaded image and a searchable asset library, returning top‑N matches with similarity scores. | `similar_assets: [{ id, similarity }]` |
| **Reference Engine** | For *reference* mode, extracts exact geometry‑related cues (shape outlines, key‑point maps) to be used later for reconstruction. | `reference_cues: { edges: ..., keypoints: [...] }` |
| **Sketch Analysis** | Detects line‑art, stroke thickness, and infers underlying 3‑D silhouette; proposes a realistic counterpart sketch‑to‑3D mapping. | `sketch_features: { line_density, curvature, suggested_geometry }` |
| **Screenshot Analysis** | When the image is a render from Blender, identifies mismatched assets (missing textures, lighting discrepancies) and flags them for the Planner. | `issues: [{ type: "missing_texture", details }, ...]` |
| **Asset Intelligence** | Links detected objects/materials to entries in the **Asset Database** (textures, models). Returns asset IDs and similarity scores for reuse. | `assets: [{ type, asset_id, similarity }]` |
| **Scene Intelligence** | Constructs a high‑level scene graph summarising entities, spatial relationships, and hierarchy (e.g., *character standing under tree*). | `scene_graph: { nodes: [], edges: [] }` |

## 3. Processing Flow
1. **Input Validation** – ensure `mode` includes one of the advanced modes (`reference`, `inspired`, `sketch`, `screenshot`).
2. **Feature Extraction** – reuse the vector from Part 1.
3. **Parallel Module Execution** – each module runs concurrently on the shared feature vector.
4. **Conflict Resolution** – Multi‑Image Fusion reconciles differing `style` or `palette` values by weighting confidence scores.
5. **Post‑Processing** – filter low‑confidence entries, normalise numeric ranges, attach deterministic IDs.
6. **Serialization** – augment the original Part 1 JSON payload under `analysis` with new sub‑objects (`style`, `palette`, `composition`, `assets`, `scene_graph`, etc.).

## 4. Output Extension (JSON Schema Snippet)
```json
{
  "analysis": {
    "style": { "type": "string", "confidence": 0.92 },
    "palette": {
      "primary": "#ff8800",
      "secondary": "#112233",
      "accent": "#00ffcc",
      "harmony_score": 0.87
    },
    "composition": {
      "rule_of_thirds": true,
      "symmetry": false,
      "depth": "mid"
    },
    "similar_assets": [ { "id": "tex_123", "similarity": 0.94 } ],
    "assets": [ { "type": "material", "asset_id": "mat_45", "similarity": 0.91 } ],
    "scene_graph": {
      "nodes": [ {"id":"n1","type":"character"}, {"id":"n2","type":"tree"} ],
      "edges": [ {"from":"n1","to":"n2","relation":"standing_under"} ]
    }
  }
}
```
All fields are optional; absent modules are omitted.

## 5. Integration Points
- **Memory Engine** – persist the enriched JSON for project‑level memory and iterative refinement.
- **AI Brain / Planner** – consumes `style`, `palette`, `scene_graph` to generate artistic intent, select appropriate render pipelines, and schedule asset provisioning.
- **Dashboard UI** – presents editable previews of style, colour palette, and similarity suggestions; users can accept/reject before sending to the Planner.

## 6. Non‑Functional Requirements (Addendum)
| Requirement | Target |
|-------------|--------|
| **Latency** | ≤ 200 ms additional processing on top of Part 1 (total ≤ 500 ms for a single image). |
| **Scalability** | Horizontal scaling; each module runs as a stateless micro‑service. |
| **Extensibility** | New style categories or asset sources added via module descriptor JSON. |
| **Security** | No external network calls; asset look‑ups use internal database only. |
| **Privacy** | Only derived metadata stored; original image never leaves the Vision Engine container. |

---
*This Part 2 specification completes the Vision Engine’s high‑level perception capabilities, ready for implementation as a set of independent micro‑services.*
