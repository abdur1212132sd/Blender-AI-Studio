# 06_API_Audit

## API Router Registration

### Status: PASS
Verified by loading `src.main.app` object and extracting routes.

| Method | Path | Handlers & Dependencies |
| --- | --- | --- |
| HEAD, GET | /openapi.json | `get_db`, `get_current_user` |
| HEAD, GET | /docs | `get_db`, `get_current_user` |
| HEAD, GET | /docs/oauth2-redirect | `get_db`, `get_current_user` |
| HEAD, GET | /redoc | `get_db`, `get_current_user` |
| GET | /health | `get_db`, `get_current_user` |
| POST | /api/v1/auth/login | `get_db`, `get_current_user` |
| POST | /api/v1/auth/register | `get_db`, `get_current_user` |
| GET | /api/v1/auth/me | `get_db`, `get_current_user` |
| GET | /api/v1/projects/ | `get_db`, `get_current_user` |
| POST | /api/v1/projects/ | `get_db`, `get_current_user` |
| GET | /api/v1/collections/collections/ | `get_db`, `get_current_user` |
| GET | /api/v1/collections/collections/{collection_id} | `get_db`, `get_current_user` |
| POST | /api/v1/collections/collections/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/collections/collections/{collection_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/collections/collections/{collection_id} | `get_db`, `get_current_user` |
| GET | /api/v1/scenes/scenes/ | `get_db`, `get_current_user` |
| POST | /api/v1/scenes/scenes/ | `get_db`, `get_current_user` |
| GET | /api/v1/scenes/scenes/{scene_id} | `get_db`, `get_current_user` |
| PATCH | /api/v1/scenes/scenes/{scene_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/scenes/scenes/{scene_id} | `get_db`, `get_current_user` |
| GET | /api/v1/objects/objects/ | `get_db`, `get_current_user` |
| GET | /api/v1/objects/objects/{object_id} | `get_db`, `get_current_user` |
| POST | /api/v1/objects/objects/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/objects/objects/{object_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/objects/objects/{object_id} | `get_db`, `get_current_user` |
| GET | /api/v1/cameras/cameras/ | `get_db`, `get_current_user` |
| GET | /api/v1/cameras/cameras/{camera_id} | `get_db`, `get_current_user` |
| POST | /api/v1/cameras/cameras/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/cameras/cameras/{camera_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/cameras/cameras/{camera_id} | `get_db`, `get_current_user` |
| GET | /api/v1/lights/lights/ | `get_db`, `get_current_user` |
| GET | /api/v1/lights/lights/{light_id} | `get_db`, `get_current_user` |
| POST | /api/v1/lights/lights/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/lights/lights/{light_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/lights/lights/{light_id} | `get_db`, `get_current_user` |
| GET | /api/v1/materials/materials/ | `get_db`, `get_current_user` |
| GET | /api/v1/materials/materials/{material_id} | `get_db`, `get_current_user` |
| POST | /api/v1/materials/materials/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/materials/materials/{material_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/materials/materials/{material_id} | `get_db`, `get_current_user` |
| GET | /api/v1/modifiers/modifiers/ | `get_db`, `get_current_user` |
| GET | /api/v1/modifiers/modifiers/{modifier_id} | `get_db`, `get_current_user` |
| POST | /api/v1/modifiers/modifiers/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/modifiers/modifiers/{modifier_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/modifiers/modifiers/{modifier_id} | `get_db`, `get_current_user` |
| GET | /api/v1/geometry_nodes/geometry-nodes/ | `get_db`, `get_current_user` |
| GET | /api/v1/geometry_nodes/geometry-nodes/{node_id} | `get_db`, `get_current_user` |
| POST | /api/v1/geometry_nodes/geometry-nodes/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/geometry_nodes/geometry-nodes/{node_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/geometry_nodes/geometry-nodes/{node_id} | `get_db`, `get_current_user` |
| GET | /api/v1/shader_nodes/shader-nodes/ | `get_db`, `get_current_user` |
| GET | /api/v1/shader_nodes/shader-nodes/{node_id} | `get_db`, `get_current_user` |
| POST | /api/v1/shader_nodes/shader-nodes/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/shader_nodes/shader-nodes/{node_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/shader_nodes/shader-nodes/{node_id} | `get_db`, `get_current_user` |
| GET | /api/v1/compositor/compositor/ | `get_db`, `get_current_user` |
| GET | /api/v1/compositor/compositor/{node_id} | `get_db`, `get_current_user` |
| POST | /api/v1/compositor/compositor/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/compositor/compositor/{node_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/compositor/compositor/{node_id} | `get_db`, `get_current_user` |
| GET | /api/v1/animation/animations/ | `get_db`, `get_current_user` |
| GET | /api/v1/animation/animations/{animation_id} | `get_db`, `get_current_user` |
| POST | /api/v1/animation/animations/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/animation/animations/{animation_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/animation/animations/{animation_id} | `get_db`, `get_current_user` |
| GET | /api/v1/render/renders/ | `get_db`, `get_current_user` |
| GET | /api/v1/render/renders/{setting_id} | `get_db`, `get_current_user` |
| POST | /api/v1/render/renders/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/render/renders/{setting_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/render/renders/{setting_id} | `get_db`, `get_current_user` |
| GET | /api/v1/assets/assets/ | `get_db`, `get_current_user` |
| GET | /api/v1/assets/assets/{asset_id} | `get_db`, `get_current_user` |
| POST | /api/v1/assets/assets/ | `get_db`, `get_current_user` |
| PATCH | /api/v1/assets/assets/{asset_id} | `get_db`, `get_current_user` |
| DELETE | /api/v1/assets/assets/{asset_id} | `get_db`, `get_current_user` |
