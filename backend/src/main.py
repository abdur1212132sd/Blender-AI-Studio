import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from src.core.config import settings
from src.api.routes import (
    health, auth, websockets, projects, collections,
    scene, objects, cameras, lights, materials,
    modifiers, geometry_nodes, shader_nodes,
    compositor, animation, render, assets
)
# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    openapi_url="/openapi.json"
)

# Set all CORS enabled origins
if settings.CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Global Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"message": "An internal server error occurred.", "details": str(exc)},
    )

# Include Routers
app.include_router(health.router, tags=["health"])
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(websockets.router, tags=["websockets"])
app.include_router(projects.router, prefix=f"{settings.API_V1_STR}/projects", tags=["projects"])
app.include_router(collections.router, prefix=f"{settings.API_V1_STR}/collections", tags=["collections"])
app.include_router(scene.router, prefix=f"{settings.API_V1_STR}/scenes", tags=["scenes"])
app.include_router(objects.router, prefix=f"{settings.API_V1_STR}/objects", tags=["objects"])
app.include_router(cameras.router, prefix=f"{settings.API_V1_STR}/cameras", tags=["cameras"])
app.include_router(lights.router, prefix=f"{settings.API_V1_STR}/lights", tags=["lights"])
app.include_router(materials.router, prefix=f"{settings.API_V1_STR}/materials", tags=["materials"])
app.include_router(modifiers.router, prefix=f"{settings.API_V1_STR}/modifiers", tags=["modifiers"])
app.include_router(geometry_nodes.router, prefix=f"{settings.API_V1_STR}/geometry_nodes", tags=["geometry_nodes"])
app.include_router(shader_nodes.router, prefix=f"{settings.API_V1_STR}/shader_nodes", tags=["shader_nodes"])
app.include_router(compositor.router, prefix=f"{settings.API_V1_STR}/compositor", tags=["compositor"])
app.include_router(animation.router, prefix=f"{settings.API_V1_STR}/animation", tags=["animation"])
app.include_router(render.router, prefix=f"{settings.API_V1_STR}/render", tags=["render"])
app.include_router(assets.router, prefix=f"{settings.API_V1_STR}/assets", tags=["assets"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
