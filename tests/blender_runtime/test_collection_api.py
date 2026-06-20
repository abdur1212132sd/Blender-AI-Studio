import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI
from unittest.mock import AsyncMock, MagicMock
from src.api.routes.collections import router, get_collection_manager
from src.api.deps import get_current_user
from src.db.models import User
from src.blender_runtime.collection_manager import CollectionManager
from src.schemas.collection import CollectionResponse

app = FastAPI()
app.include_router(router)


@pytest.fixture
def client(db_session, mock_blender):
    from src.api.deps import get_db
    try:
        from src.api.routes.collection import get_blender_context
    except ImportError:
        get_blender_context = None

    def override_get_db():
        yield db_session
    def override_get_current_user():
        return User(id=1, username="testuser", email="test@test.com", is_active=True)
    def override_get_blender_context():
        return mock_blender

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = override_get_current_user
    if get_blender_context:
        app.dependency_overrides[get_blender_context] = override_get_blender_context
    
    yield TestClient(app)
    app.dependency_overrides.clear()

def test_list_collections(client):
    response = client.get("/collections/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_collection(client):
    response = client.post("/collections/", json={"name": "TestCollection", "description": "Test description"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "TestCollection"
    assert data["id"] == 1
