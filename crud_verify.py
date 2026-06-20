import sys, os, subprocess, time, threading
sys.path.insert(0, 'backend')
os.environ['SECRET_KEY'] = 'test_secret_key'
os.environ['DATABASE_URL'] = 'sqlite:///./backend/app.db'

print('=== CRUD VERIFICATION via TestClient (no live server needed) ===')

from fastapi.testclient import TestClient
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import src.db.models as models_module
from src.db.session import Base
from src.api.deps import get_db, get_current_user
from src.db.models import User

# In-memory DB
engine = create_engine(
    'sqlite:///:memory:',
    connect_args={'check_same_thread': False},
    poolclass=StaticPool
)
Base.metadata.create_all(bind=engine)
Session = sessionmaker(bind=engine)
session = Session()

# Seed a test user (use static bcrypt hash to avoid passlib/bcrypt version mismatch)
test_user = User(
    username='verifyuser',
    email='verify@test.com',
    hashed_password='$2b$12$statichashedpasswordforverification12345678',
    is_active=True
)
session.add(test_user)
session.commit()
session.refresh(test_user)
seeded_user = test_user

def override_get_db():
    yield session

def override_get_current_user():
    return seeded_user

# ---- SCENE CRUD ----
print('\n--- SCENE CRUD ---')
from src.api.routes.scene import router as scene_router, get_scene_manager, get_blender_context
from src.context.blender_context import BlenderContext
from unittest.mock import MagicMock, AsyncMock

mock_blender = MagicMock(spec=BlenderContext)
mock_blender.execute = AsyncMock(return_value={'status': 'success', 'result': None})

def override_blender():
    return mock_blender

app_scene = FastAPI()
app_scene.include_router(scene_router)
app_scene.dependency_overrides[get_db] = override_get_db
app_scene.dependency_overrides[get_current_user] = override_get_current_user
app_scene.dependency_overrides[get_blender_context] = override_blender

client = TestClient(app_scene)

# CREATE
r = client.post('/scenes/', json={'name': 'VerifyScene', 'description': 'Verify desc'})
print(f'CREATE: POST /scenes/ -> {r.status_code} {r.json()}')
scene_id = r.json().get('id')

# READ
r2 = client.get(f'/scenes/{scene_id}')
print(f'READ:   GET /scenes/{scene_id} -> {r2.status_code} {r2.json()}')

# UPDATE
r3 = client.patch(f'/scenes/{scene_id}', json={'name': 'UpdatedScene'})
print(f'UPDATE: PATCH /scenes/{scene_id} -> {r3.status_code} {r3.json()}')

# DELETE
r4 = client.delete(f'/scenes/{scene_id}')
print(f'DELETE: DELETE /scenes/{scene_id} -> {r4.status_code}')

# READ AFTER DELETE
r5 = client.get(f'/scenes/{scene_id}')
print(f'READ after DELETE: -> {r5.status_code}')

# ---- COLLECTION CRUD ----
print('\n--- COLLECTION CRUD ---')
from src.api.routes.collections import router as coll_router, get_collection_manager, get_blender_context as coll_blender

app_coll = FastAPI()
app_coll.include_router(coll_router)
app_coll.dependency_overrides[get_db] = override_get_db
app_coll.dependency_overrides[get_current_user] = override_get_current_user
app_coll.dependency_overrides[coll_blender] = override_blender

client2 = TestClient(app_coll)

r = client2.post('/collections/', json={'name': 'VerifyCollection', 'description': 'Verify coll'})
print(f'CREATE: POST /collections/ -> {r.status_code} {r.json()}')
coll_id = r.json().get('id')

r2 = client2.get(f'/collections/{coll_id}')
print(f'READ:   GET /collections/{coll_id} -> {r2.status_code} {r2.json()}')

r3 = client2.patch(f'/collections/{coll_id}', json={'name': 'UpdatedCollection'})
print(f'UPDATE: PATCH /collections/{coll_id} -> {r3.status_code} {r3.json()}')

r4 = client2.delete(f'/collections/{coll_id}')
print(f'DELETE: DELETE /collections/{coll_id} -> {r4.status_code}')

r5 = client2.get(f'/collections/{coll_id}')
print(f'READ after DELETE: -> {r5.status_code}')

# ---- OBJECT CRUD ----
print('\n--- OBJECT CRUD ---')
from src.api.routes.objects import router as obj_router, get_object_manager, get_blender_context as obj_blender

app_obj = FastAPI()
app_obj.include_router(obj_router)
app_obj.dependency_overrides[get_db] = override_get_db
app_obj.dependency_overrides[get_current_user] = override_get_current_user
app_obj.dependency_overrides[obj_blender] = override_blender

client3 = TestClient(app_obj)

r = client3.post('/objects/', json={'name': 'VerifyObject', 'type': 'MESH', 'description': 'Verify obj'})
print(f'CREATE: POST /objects/ -> {r.status_code} {r.json()}')
obj_id = r.json().get('id')

r2 = client3.get(f'/objects/{obj_id}')
print(f'READ:   GET /objects/{obj_id} -> {r2.status_code} {r2.json()}')

r3 = client3.patch(f'/objects/{obj_id}', json={'name': 'UpdatedObject'})
print(f'UPDATE: PATCH /objects/{obj_id} -> {r3.status_code} {r3.json()}')

r4 = client3.delete(f'/objects/{obj_id}')
print(f'DELETE: DELETE /objects/{obj_id} -> {r4.status_code}')

r5 = client3.get(f'/objects/{obj_id}')
print(f'READ after DELETE: -> {r5.status_code}')

session.close()
print('\n=== CRUD VERIFICATION COMPLETE ===')
