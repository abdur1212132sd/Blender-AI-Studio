from fastapi import APIRouter
from src.core.config import settings

router = APIRouter()

@router.get("/health")
def check_health():
    return {
        "status": "ok",
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT
    }
