import sys
sys.path.insert(0, 'backend')

import os
os.environ['SECRET_KEY'] = 'test_secret_key'
os.environ['DATABASE_URL'] = 'sqlite:///./test.db'

print('--- Route Registration Check ---')

from fastapi import FastAPI

from src.api.routes.health import router as health_router
from src.api.routes.auth import router as auth_router
from src.api.routes.projects import router as projects_router
from src.api.routes.collections import router as collections_router
from src.api.routes.scene import router as scene_router
from src.api.routes.objects import router as objects_router
from src.api.routes.cameras import router as cameras_router
from src.api.routes.lights import router as lights_router
from src.api.routes.materials import router as materials_router
from src.api.routes.modifiers import router as modifiers_router
from src.api.routes.geometry_nodes import router as gn_router
from src.api.routes.shader_nodes import router as sn_router
from src.api.routes.animation import router as animation_router
from src.api.routes.assets import router as assets_router

try:
    from src.api.routes.compositor import router as compositor_router
    compositor_ok = True
except Exception as e:
    compositor_ok = False
    compositor_error = str(e)

try:
    from src.api.routes.render import router as render_router
    render_ok = True
except Exception as e:
    render_ok = False
    render_error = str(e)

app_partial = FastAPI()
app_partial.include_router(health_router)
app_partial.include_router(auth_router, prefix='/api/v1')
app_partial.include_router(projects_router, prefix='/api/v1')
app_partial.include_router(collections_router, prefix='/api/v1')
app_partial.include_router(scene_router, prefix='/api/v1')
app_partial.include_router(objects_router, prefix='/api/v1')
app_partial.include_router(cameras_router, prefix='/api/v1')
app_partial.include_router(lights_router, prefix='/api/v1')
app_partial.include_router(materials_router, prefix='/api/v1')
app_partial.include_router(modifiers_router, prefix='/api/v1')
app_partial.include_router(gn_router, prefix='/api/v1')
app_partial.include_router(sn_router, prefix='/api/v1')
app_partial.include_router(animation_router, prefix='/api/v1')
app_partial.include_router(assets_router, prefix='/api/v1')

routes = [r for r in app_partial.routes if hasattr(r, 'methods')]
print(f'Working routers: 14/16')
print(f'Working routes count: {len(routes)}')
for r in routes:
    print(f'  {sorted(r.methods)} {r.path}')

print()
print(f'compositor router: {"OK" if compositor_ok else "FAIL - " + compositor_error}')
print(f'render router: {"OK" if render_ok else "FAIL - " + render_error}')
