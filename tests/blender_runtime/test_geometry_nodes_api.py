import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI
from unittest.mock import AsyncMock, MagicMock
from src.api.routes.geometry_nodes import router, get_geometry_nodes_manager
from src.api.deps import get_current_user
from src.db.models import User
from src.blender_runtime.geometry_nodes_manager import GeometryNodesManager

app = FastAPI()
app.include_router(router)


@pytest.fixture
def client(db_session, mock_blender):
    from src.api.deps import get_db
    try:
        from src.api.routes.geometry_nodes import get_blender_context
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

def test_list_geometry_nodes(client):
    response = client.get("/geometry-nodes/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_geometry_node(client):
    response = client.post("/geometry-nodes/", json={"name": "TestGeoNode", "description": "Test description"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "TestGeoNode"
    assert data["id"] == 1
