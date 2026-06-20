# Vision Engine – Design Specification

## 1. Overview
The **Vision Engine** is a pure‑analysis subsystem that receives one‑or‑multiple image files from the dashboard, extracts a rich semantic description, and returns **structured JSON** that the **AI Brain / Planner** can consume.  It never sends commands to Blender, invokes the MCP, or runs any `bpy` code – its sole responsibility is **perception → data**.

## 2. Input Contract
| Field | Type | Description |
|------|------|-------------|
| `image_id` | string (UUID) | Unique identifier of the uploaded file (stored in the Storage Engine). |
| `blob_url` | string (URL) | Location of the image (local or future cloud bucket). |
| `mode` | enum | `reference`, `inspired`, `exact`, `texture`, `sketch`, `screenshot`, `default` (default = `default`). |
| `metadata` *(optional)* | object | Extra hints supplied by the user (e.g., “high‑resolution”, “focus on foliage”). |

## 3. Processing Pipeline (internal steps)
1. **Pre‑validation** – file‑type, size, virus‑scan placeholder.
2. **Image Normalisation** – resize to a standard resolution (e.g., 1024 px max side), colour‑space conversion.
3. **Feature Extraction** – call a configurable computer‑vision model (future provider) that returns a dense feature vector.
4. **Semantic Modules** – the feature vector is fed to a cascade of specialised detectors:
   - **Object Detection** – returns list of objects with bounding boxes and confidence scores.
   - **Character Analysis** – if a human/creature is present, extracts facial landmarks, hair style, clothing items, accessories, body proportions.
   - **Environment Analysis** – classifies scene type (forest, desert, interior, etc.) and detects dominant props.
   - **Material Detection** – predicts material categories (wood, metal, glass, fabric …) for each detected surface.
   - **Texture Detection** – identifies recurring texture patterns (brick, concrete, fabric weave, marble). 
   - **Lighting Analysis** – infers lighting time of day, HDRI style, indoor/outdoor, rim‑light presence.
   - **Camera Analysis** – estimates view‑angle, focal length, perspective (front, side, top, wide‑angle, cinematic).
   - **Style Detection** – style taxonomy (Pixar, Anime, Real‑istic, Cyber‑punk, Low‑poly, etc.).
   - **Color Analysis** – dominant palette, secondary/accent colours, saturation, contrast.
   - **Mood Detection** – emotional tone (horror, happy, sci‑fi, fantasy, ...).
5. **Multi‑Image Fusion (optional)** – when `mode` is one of the special modes a second stage merges the results:
   - **Reference Mode** – extracts *exact* geometry/texture cues to be reproduced.
   - **Inspired Mode** – extracts style, colour, lighting and flags “inspired‑by”.
   - **Exact Mode** – produces the most detailed attribute list (all detected fields, high‑confidence scores).
   - **Texture Mode** – outputs material‑specific maps (colour, roughness, normal, height, AO) – placeholders for future texture‑prediction pipelines.
   - **Sketch Mode** – uses line‑art detection, infers 3‑D silhouette and suggests a *realistic* counterpart.
   - **Screenshot Mode** – analyses a Blender render to locate missing assets, lighting mismatches, camera issues.
6. **Post‑Processing** – removes low‑confidence entries, normalises confidence to 0‑1, adds deterministic IDs for each entity.
7. **Output Serialization** – a single JSON payload is returned to the **AI Brain**.

## 4. Output Contract (JSON Schema)
```json
{
  "image_id": "string",
  "analysis": {
    "objects": [
      {"type": "string","bbox": [x,y,w,h],"confidence": 0.0}
    ],
    "characters": [
      {
        "name": "optional",
        "face": {"features": ["eyes","nose","mouth"],"confidence":0.9},
        "hair": {"style":"string","color":"#hex"},
        "body": {"height_cm":180,"proportions":{...}},
        "clothes": [{"type":"jacket","material":"leather","color":"#0011ff"}],
        "accessories": [{"type":"sword","material":"steel"}]
      }
    ],
    "environment": {"type":"forest","props":["tree","rock"]},
    "materials": ["wood","metal"],
    "textures": ["brick","fabric"],
    "lighting": {"time":"sunset","type":"HDRI","indoor":false},
    "camera": {"view":"front","angle":"cinematic","fov":45},
    "style": "realistic",
    "palette": {"primary":"#ff8800","secondary":"#112233","accent":"#00ffcc"},
    "mood": "fantasy",
    "mode": "inspired"
  },
  "version": "1.0",
  "generated_at": "ISO8601 timestamp"
}
```
All fields are **optional** – modules that did not produce a confident result are omitted.

## 5. Integration Points
- **Memory Engine** – stores the JSON payload for later retrieval (conversation memory, project memory).
- **AI Brain / Planner** – consumes `analysis` to enrich intent, create planning goals, and generate execution plans.
- **Dashboard UI** – shows a preview of the parsed data; each section can be toggled/edited by the user before it is sent to the Planner.

## 6. Non‑Functional Requirements
| Requirement | Target |
|-------------|--------|
| Latency | ≤ 300 ms for a single image (CPU‑only prototype) – future GPU‑accelerated inference ≤ 100 ms.
| Scalability | Horizontal scaling via stateless micro‑service; each request is independent.
| Extensibility | New detection modules can be added by plugging in a **module descriptor** (name, model‑uri, confidence‑threshold).
| Security | Input validation, size limits (≤ 20 MB), content‑type whitelist, sandboxed inference containers.
| Privacy | No image data leaves the server; only derived metadata is stored in the Memory Engine.

## 7. Error Handling & Fallbacks
- If a module fails, the engine returns a warning in the `analysis.warnings` array and continues with the remaining modules.
- If **all** modules fail, a generic `{"error":"analysis_failed"}` response is sent; the UI shows *“Unable to understand image – try another file.”*
- Version field allows future backward‑compatible changes.

## 8. Future Enhancements (Roadmap)
1. **Model Provider Plug‑in** – swap OpenAI Vision, Gemini Vision, local YOLO/CLIP models without code changes.
2. **Fine‑grained Texture Maps** – integrate a diffusion‑based texture predictor to output normal/roughness/AO maps.
3. **Active Learning Loop** – UI lets user correct wrong detections, feeding back to improve the model.
4. **Batch Processing** – submit a gallery of images and receive a consolidated project‑level summary.

---
*This specification can be expanded with UML class diagrams or Mermaid flowcharts when needed. The next step is to create the **Vision Engine** micro‑service scaffolding (outside the scope of this document) and register its API contract with the Memory Engine.*
