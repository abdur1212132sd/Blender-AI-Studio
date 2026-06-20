import os
import glob
import re

test_dir = "tests/blender_runtime"

# Refactor Manager Tests
manager_tests = glob.glob(f"{test_dir}/test_*_manager.py")
for file in manager_tests:
    with open(file, "r") as f:
        content = f.read()

    # Remove mock_db fixture
    content = re.sub(r'@pytest\.fixture\s*\ndef mock_db\(\):\s*db = MagicMock\(\)\s*return db\n*', '', content)
    
    # We replace the manager instantiation parameters from `mock_db` to `db_session`
    content = content.replace("mock_db", "db_session")
    
    # We need to remove assert db_session.add.called
    content = re.sub(r'\s*assert db_session\.add\.called', '', content)
    content = re.sub(r'\s*assert db_session\.commit\.called', '', content)
    
    with open(file, "w") as f:
        f.write(content)

# Refactor API Tests
api_tests = glob.glob(f"{test_dir}/test_*_api.py")
for file in api_tests:
    with open(file, "r") as f:
        content = f.read()
        
    module_name = os.path.basename(file).replace("test_", "").replace("_api.py", "")
    
    # Remove mock manager fixture completely
    content = re.sub(r'@pytest\.fixture\s*\ndef mock_.*?\(\):\s*manager = MagicMock[\s\S]*?return manager\n', '', content)
    
    # We need to rewrite the client fixture
    # We will override get_db and get_blender_context
    # Let's find the def client(mock_..._manager): definition
    
    # We find the get_..._manager import, we don't even need to override it now
    # We just override get_db and maybe get_blender_context
    # Wait, the get_blender_context is in the routes file. We can override it via app.dependency_overrides.
    
    # The current client fixture looks like:
    """
    @pytest.fixture
    def client(mock_scene_manager):
        def override_get_scene_manager():
            return mock_scene_manager

        def override_get_current_user():
            return User(id=1, username="testuser", email="test@test.com", is_active=True)

        app.dependency_overrides[get_scene_manager] = override_get_scene_manager
        app.dependency_overrides[get_current_user] = override_get_current_user
        
        yield TestClient(app)
        app.dependency_overrides.clear()
    """
    
    # We want to replace it with:
    """
    from src.api.deps import get_db
    from src.api.routes.{module_name} import get_blender_context
    
    @pytest.fixture
    def client(db_session, mock_blender):
        def override_get_db():
            yield db_session
        def override_get_current_user():
            return User(id=1, username="testuser", email="test@test.com", is_active=True)
        def override_get_blender_context():
            return mock_blender
            
        app.dependency_overrides[get_db] = override_get_db
        app.dependency_overrides[get_current_user] = override_get_current_user
        app.dependency_overrides[get_blender_context] = override_get_blender_context
        
        yield TestClient(app)
        app.dependency_overrides.clear()
    """
    
    # To do this safely, we can just find the whole @pytest.fixture def client(...) and replace it
    client_fixture_pattern = r'@pytest\.fixture\s*\ndef client\([^)]*\):[\s\S]*?app\.dependency_overrides\.clear\(\)'
    
    new_client_fixture = f"""@pytest.fixture
def client(db_session, mock_blender):
    from src.api.deps import get_db
    try:
        from src.api.routes.{module_name} import get_blender_context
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
    app.dependency_overrides.clear()"""
    
    content = re.sub(client_fixture_pattern, new_client_fixture, content)
    
    # Wait, the tests also check that data["id"] == 1. For SQLite in memory, it will be 1 if it's the first insert.
    # But wait, in test_list_scenes, it expects [] which is true.
    # But wait, create_scene needs the payload. If create_scene needs specific db fields, it should work.
    
    with open(file, "w") as f:
        f.write(content)
