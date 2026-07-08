# Phase 3: Import Audit

### add_update_endpoints.py
- glob
- os
- re

### add_update_endpoints_routes.py
- glob
- os
- re

### audit.py
- os
- json
- collections.defaultdict
- re

### check_routes.py
- sys
- os
- fastapi.FastAPI
- src.api.routes.health.router
- src.api.routes.auth.router
- src.api.routes.projects.router
- src.api.routes.collections.router
- src.api.routes.scene.router
- src.api.routes.objects.router
- src.api.routes.cameras.router
- src.api.routes.lights.router
- src.api.routes.materials.router
- src.api.routes.modifiers.router
- src.api.routes.geometry_nodes.router
- src.api.routes.shader_nodes.router
- src.api.routes.animation.router
- src.api.routes.assets.router
- src.api.routes.compositor.router
- src.api.routes.render.router

### cleanup.py
- os
- json

### crud_verify.py
- sys
- os
- subprocess
- time
- threading
- fastapi.testclient.TestClient
- fastapi.FastAPI
- sqlalchemy.create_engine
- sqlalchemy.orm.sessionmaker
- sqlalchemy.pool.StaticPool
- src.db.models
- src.db.session.Base
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.db.models.User
- src.api.routes.scene.router
- src.api.routes.scene.get_scene_manager
- src.api.routes.scene.get_blender_context
- src.context.blender_context.BlenderContext
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.api.routes.collections.router
- src.api.routes.collections.get_collection_manager
- src.api.routes.collections.get_blender_context
- src.api.routes.objects.router
- src.api.routes.objects.get_object_manager
- src.api.routes.objects.get_blender_context

### reorganize_docs.py
- os
- shutil
- re
- json

### rewrite_tests.py
- os
- glob
- re

### backend\alembic\env.py
- logging.config.fileConfig
- sqlalchemy.engine_from_config
- sqlalchemy.pool
- alembic.context
- os
- sys
- src.db.models.Base
- src.core.config.settings

### backend\alembic\versions\04645d0961f1_initial_migration.py
- typing.Sequence
- typing.Union
- alembic.op
- sqlalchemy

### backend\alembic\versions\05befa17859a_add_runtime_models.py
- typing.Sequence
- typing.Union
- alembic.op
- sqlalchemy
- sqlalchemy.dialects.sqlite

### backend\alembic\versions\202309010001_create_collections_table.py
- alembic.op
- sqlalchemy

### backend\src\main.py
- logging
- fastapi.FastAPI
- fastapi.Request
- fastapi.responses.JSONResponse
- fastapi.middleware.cors.CORSMiddleware
- src.core.config.settings
- src.api.routes.health
- src.api.routes.auth
- src.api.routes.websockets
- src.api.routes.projects
- src.api.routes.collections
- src.api.routes.scene
- src.api.routes.objects
- src.api.routes.cameras
- src.api.routes.lights
- src.api.routes.materials
- src.api.routes.modifiers
- src.api.routes.geometry_nodes
- src.api.routes.shader_nodes
- src.api.routes.compositor
- src.api.routes.animation
- src.api.routes.render
- src.api.routes.assets
- uvicorn

### backend\src\ai_runtime\utils\logger.py
- logging

### backend\src\api\deps.py
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- fastapi.security.OAuth2PasswordBearer
- sqlalchemy.orm.Session
- jose.jwt
- jose.JWTError
- src.core.config.settings
- src.core.security.decode_access_token
- src.db.session.get_db
- src.db.models.User

### backend\src\api\routes\animation.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.animation_manager.AnimationManager
- src.schemas.animation.AnimationCreate
- src.schemas.animation.AnimationResponse
- src.schemas.animation.AnimationUpdate
- src.db.models.User

### backend\src\api\routes\assets.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.asset_manager.AssetManager
- src.schemas.asset.AssetCreate
- src.schemas.asset.AssetResponse
- src.schemas.asset.AssetUpdate
- src.db.models.User

### backend\src\api\routes\auth.py
- datetime.timedelta
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- fastapi.security.OAuth2PasswordRequestForm
- sqlalchemy.orm.Session
- src.core.config.settings
- src.core.security.verify_password
- src.core.security.create_access_token
- src.core.security.get_password_hash
- src.db.session.get_db
- src.db.models.User
- src.schemas.token.Token
- src.schemas.user.UserResponse
- src.schemas.user.UserCreate
- src.api.deps.get_current_user

### backend\src\api\routes\cameras.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.camera_manager.CameraManager
- src.schemas.camera.CameraCreate
- src.schemas.camera.CameraResponse
- src.schemas.camera.CameraUpdate
- src.db.models.User

### backend\src\api\routes\collections.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.collection_manager.CollectionManager
- src.schemas.collection.CollectionCreate
- src.schemas.collection.CollectionResponse
- src.schemas.collection.CollectionUpdate
- src.db.models.User

### backend\src\api\routes\compositor.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.compositor_manager.CompositorManager
- src.schemas.compositor.CompositorNodeCreate
- src.schemas.compositor.CompositorNodeResponse
- src.schemas.compositor.CompositorNodeUpdate
- src.db.models.User

### backend\src\api\routes\geometry_nodes.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.geometry_nodes_manager.GeometryNodesManager
- src.schemas.geometry_nodes.GeometryNodeCreate
- src.schemas.geometry_nodes.GeometryNodeResponse
- src.schemas.geometry_nodes.GeometryNodeUpdate
- src.db.models.User

### backend\src\api\routes\health.py
- fastapi.APIRouter
- src.core.config.settings

### backend\src\api\routes\lights.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.light_manager.LightManager
- src.schemas.light.LightCreate
- src.schemas.light.LightResponse
- src.schemas.light.LightUpdate
- src.db.models.User

### backend\src\api\routes\materials.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.material_manager.MaterialManager
- src.schemas.material.MaterialCreate
- src.schemas.material.MaterialResponse
- src.schemas.material.MaterialUpdate
- src.db.models.User

### backend\src\api\routes\modifiers.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.modifier_manager.ModifierManager
- src.schemas.modifier.ModifierCreate
- src.schemas.modifier.ModifierResponse
- src.schemas.modifier.ModifierUpdate
- src.db.models.User

### backend\src\api\routes\objects.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.object_manager.ObjectManager
- src.schemas.object.ObjectCreate
- src.schemas.object.ObjectResponse
- src.schemas.object.ObjectUpdate
- src.db.models.User

### backend\src\api\routes\projects.py
- fastapi.APIRouter
- fastapi.Depends
- sqlalchemy.orm.Session
- src.db.session.get_db
- src.db.models.Project
- src.db.models.User
- src.api.deps.get_current_user

### backend\src\api\routes\render.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.render_manager.RenderManager
- src.schemas.render.RenderSettingCreate
- src.schemas.render.RenderSettingResponse
- src.schemas.render.RenderSettingUpdate
- src.db.models.User

### backend\src\api\routes\scene.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- typing.List
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.scene_manager.SceneManager
- src.schemas.scene.SceneCreate
- src.schemas.scene.SceneResponse
- src.schemas.scene.SceneUpdate
- src.db.models.User

### backend\src\api\routes\shader_nodes.py
- fastapi.APIRouter
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- src.api.deps.get_db
- src.api.deps.get_current_user
- src.context.blender_context.BlenderContext
- src.blender_runtime.shader_nodes_manager.ShaderNodesManager
- src.schemas.shader_nodes.ShaderNodeCreate
- src.schemas.shader_nodes.ShaderNodeResponse
- src.schemas.shader_nodes.ShaderNodeUpdate
- src.db.models.User

### backend\src\api\routes\websockets.py
- fastapi.APIRouter
- fastapi.WebSocket
- fastapi.WebSocketDisconnect
- src.api.websockets.manager.manager

### backend\src\api\websockets\manager.py
- asyncio
- json
- typing.Dict
- typing.List
- fastapi.WebSocket
- fastapi.WebSocketDisconnect

### backend\src\blender_runtime\animation_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Animation
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\asset_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Asset
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\base_manager.py
- asyncio
- typing.Any
- typing.Callable
- sqlalchemy.orm.Session
- sqlalchemy.exc.SQLAlchemyError
- sqlalchemy.exc.IntegrityError
- sqlalchemy.exc.OperationalError
- fastapi.HTTPException
- src.context.blender_context.BlenderContext

### backend\src\blender_runtime\camera_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Camera
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\collection_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Collection
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\compositor_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.CompositorNode
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\geometry_nodes_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.GeometryNode
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\light_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Light
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\material_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Material
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\modifier_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Modifier
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\object_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Object
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\render_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.RenderSetting
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\runtime_engine.py
- asyncio
- scene_manager.SceneManager
- collection_manager.CollectionManager
- object_manager.ObjectManager
- camera_manager.CameraManager
- light_manager.LightManager
- material_manager.MaterialManager
- modifier_manager.ModifierManager
- geometry_nodes_manager.GeometryNodesManager
- shader_nodes_manager.ShaderNodesManager
- compositor_manager.CompositorManager
- animation_manager.AnimationManager
- render_manager.RenderManager
- asset_manager.AssetManager

### backend\src\blender_runtime\scene_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.Scene
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\shader_nodes_manager.py
- logging
- typing.List
- typing.Optional
- sqlalchemy.orm.Session
- src.db.models.ShaderNode
- src.context.blender_context.BlenderContext
- base_manager.BaseManager

### backend\src\blender_runtime\__init__.py
- runtime_engine.RuntimeEngine
- scene_manager.SceneManager
- object_manager.ObjectManager
- collection_manager.CollectionManager
- material_manager.MaterialManager
- geometry_nodes_manager.GeometryNodesManager
- modifier_manager.ModifierManager
- shader_nodes_manager.ShaderNodesManager
- camera_manager.CameraManager
- light_manager.LightManager
- animation_manager.AnimationManager
- compositor_manager.CompositorManager
- render_manager.RenderManager
- asset_manager.AssetManager

### backend\src\connector\blender_connector.py
- asyncio
- json
- uuid
- datetime.datetime
- datetime.timedelta
- typing.Dict
- typing.Any
- typing.Optional
- typing.List
- fastapi.WebSocket
- fastapi.WebSocketDisconnect
- sqlalchemy.orm.Session
- src.connector.connector_models.Connection
- src.connector.connector_models.SessionRecord
- src.connector.connector_models.Heartbeat
- src.connector.connector_models.FileTransferRecord
- src.connector.connector_models.ScreenshotRecord
- src.connector.connector_models.LogRecord
- src.connector.connector_models.EventRecord
- src.db.session.get_db
- src.core.security.create_access_token
- src.core.security.decode_access_token
- src.core.config.settings

### backend\src\connector\connection_manager.py
- asyncio
- json
- logging
- ssl
- typing.Optional
- urllib.parse.urlparse
- websockets
- websockets.WebSocketClientProtocol

### backend\src\connector\connector_manager.py
- asyncio
- logging
- typing.Any
- typing.Dict
- typing.Optional
- connection_manager.ConnectionManager
- heartbeat_manager.HeartbeatManager
- session_manager.SessionManager
- file_transfer.FileTransferService
- screenshot_service.ScreenshotService
- log_service.LogService
- event_manager.EventManager

### backend\src\connector\connector_models.py
- sqlalchemy.Column
- sqlalchemy.Integer
- sqlalchemy.String
- sqlalchemy.DateTime
- sqlalchemy.Boolean
- sqlalchemy.ForeignKey
- sqlalchemy.Text
- sqlalchemy.func
- sqlalchemy.orm.relationship
- datetime.datetime
- src.db.session.Base

### backend\src\connector\heartbeat_manager.py
- asyncio
- logging
- datetime.datetime
- datetime.timedelta
- typing.Callable
- typing.Optional
- connection_manager.ConnectionManager

### backend\src\context\blender_context.py
- asyncio
- logging
- typing.Any
- typing.Dict

### backend\src\context\manager.py
- json
- typing.List
- typing.Dict
- typing.Any
- src.memory.engine.MemoryEngine
- src.vision.engine.VisionEngine
- src.db.models
- src.db.session.get_db

### backend\src\core\config.py
- os
- typing.List
- typing.Union
- pydantic_settings.BaseSettings
- pydantic_settings.SettingsConfigDict
- pydantic.AnyHttpUrl
- pydantic.validator

### backend\src\core\security.py
- datetime.datetime
- datetime.timedelta
- typing.Optional
- jose.JWTError
- jose.jwt
- passlib.context.CryptContext
- src.core.config.settings

### backend\src\database\models\collection.py
- sqlalchemy.Column
- sqlalchemy.Integer
- sqlalchemy.String
- sqlalchemy.Text
- sqlalchemy.orm.declarative_base

### backend\src\database\models\scene.py
- sqlalchemy.Column
- sqlalchemy.Integer
- sqlalchemy.String
- sqlalchemy.Text
- sqlalchemy.orm.declarative_base

### backend\src\db\models.py
- sqlalchemy.Column
- sqlalchemy.Integer
- sqlalchemy.String
- sqlalchemy.Boolean
- sqlalchemy.DateTime
- sqlalchemy.func
- sqlalchemy.ForeignKey
- sqlalchemy.orm.relationship
- src.db.session.Base

### backend\src\db\session.py
- sqlalchemy.create_engine
- sqlalchemy.orm.sessionmaker
- sqlalchemy.orm.declarative_base
- src.core.config.settings

### backend\src\db\models\collection.py
- sqlalchemy.Column
- sqlalchemy.Integer
- sqlalchemy.String
- sqlalchemy.Text
- src.db.session.Base

### backend\src\mcp\protocol.py
- enum.Enum
- typing.Any
- typing.Dict
- typing.List
- typing.Optional
- pydantic.BaseModel
- pydantic.Field

### backend\src\memory\engine.py
- os
- json
- uuid
- typing.List
- typing.Dict
- typing.Any
- typing.Tuple
- faiss
- numpy
- sqlalchemy.orm.Session
- src.db.session.get_db
- src.db.models
- src.providers.manager.ProviderManager
- openai
- anthropic.Anthropic

### backend\src\orchestrator\agent_coordinator.py
- asyncio
- uuid
- datetime.datetime
- typing.Dict
- typing.List
- typing.Any
- sqlalchemy.orm.Session
- orchestrator_models.AgentRegistryModel
- orchestrator_models.WorkflowExecutionModel
- orchestrator_models.AgentTaskModel
- orchestrator_models.AgentMessageModel
- orchestrator_models.AgentEventModel
- orchestrator_models.AgentHealthModel
- decision_engine.DecisionEngine
- event_manager.EventManager
- workflow_manager.WorkflowManager
- communication_bus.CommunicationBus

### backend\src\orchestrator\agent_registry.py
- logging
- typing.List
- typing.Optional
- fastapi.Depends
- fastapi.HTTPException
- fastapi.status
- sqlalchemy.orm.Session
- db.session.get_db
- orchestrator_models.AgentRegistryModel
- orchestrator_models.AgentHealthModel
- orchestrator_models.AgentStatusEnum

### backend\src\orchestrator\agent_router.py
- asyncio
- typing.Dict
- typing.Any
- agent_registry.AgentRegistry

### backend\src\orchestrator\communication_bus.py
- asyncio
- typing.Callable
- typing.Dict
- typing.List
- typing.Any
- collections.defaultdict

### backend\src\orchestrator\orchestrator_models.py
- enum
- datetime.datetime
- typing.Any
- typing.Dict
- typing.List
- typing.Optional
- sqlalchemy.Boolean
- sqlalchemy.Column
- sqlalchemy.DateTime
- sqlalchemy.Enum
- sqlalchemy.ForeignKey
- sqlalchemy.Integer
- sqlalchemy.JSON
- sqlalchemy.String
- sqlalchemy.Text
- sqlalchemy.orm.relationship
- db.session.Base

### backend\src\prompt\engine.py
- os
- json
- typing.Dict
- typing.Any
- jinja2.Environment
- jinja2.FileSystemLoader
- jinja2.select_autoescape
- src.services.token_utils.count_tokens

### backend\src\providers\base.py
- abc.ABC
- abc.abstractmethod
- typing.Any
- typing.Dict
- typing.List

### backend\src\providers\gemini_provider.py
- os
- asyncio
- google.generativeai
- typing.List
- typing.Dict
- typing.Any
- base.BaseProvider

### backend\src\providers\manager.py
- os
- json
- asyncio
- typing.List
- typing.Dict
- typing.Any
- httpx
- base.BaseProvider
- openai_provider.OpenAIProvider
- gemini_provider.GeminiProvider

### backend\src\providers\openai_provider.py
- os
- json
- httpx
- typing.List
- typing.Dict
- typing.Any
- base.BaseProvider

### backend\src\schemas\animation.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\asset.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\camera.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\collection.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\compositor.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\geometry_nodes.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\light.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\material.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\modifier.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\object.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\render.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\scene.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\shader_nodes.py
- pydantic.BaseModel
- typing.Optional

### backend\src\schemas\token.py
- pydantic.BaseModel
- pydantic.EmailStr

### backend\src\schemas\user.py
- pydantic.BaseModel
- pydantic.EmailStr
- datetime.datetime

### backend\src\vision\base.py
- abc.ABC
- abc.abstractmethod
- typing.Dict
- typing.Any

### backend\src\vision\engine.py
- os
- asyncio
- typing.List
- typing.Dict
- typing.Any
- google.generativeai.GenerativeModel

### backend\src\vision\gemini_provider.py
- os
- json
- typing.Dict
- typing.Any
- google.generativeai
- base.VisionProvider

### backend\src\vision\manager.py
- os
- typing.Dict
- typing.Any
- base.VisionProvider
- gemini_provider.GeminiVisionProvider
- mock_provider.MockVisionProvider

### backend\src\vision\mock_provider.py
- os
- json
- typing.Dict
- typing.Any
- base.VisionProvider

### scripts\audit_script.py
- os
- json
- hashlib
- pathlib.Path
- ast
- sys

### tests\blender_runtime\conftest.py
- pytest
- sqlalchemy.create_engine
- sqlalchemy.orm.sessionmaker
- src.db.session.Base
- src.db.models
- src.context.blender_context.BlenderContext
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- sqlalchemy.pool.StaticPool

### tests\blender_runtime\test_animation_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.animation.router
- src.api.routes.animation.get_animation_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.animation_manager.AnimationManager
- src.api.deps.get_db
- src.api.routes.animation.get_blender_context

### tests\blender_runtime\test_animation_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.animation_manager.AnimationManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_asset_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.assets.router
- src.api.routes.assets.get_asset_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.asset_manager.AssetManager
- src.api.deps.get_db
- src.api.routes.asset.get_blender_context

### tests\blender_runtime\test_asset_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.asset_manager.AssetManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_camera_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.cameras.router
- src.api.routes.cameras.get_camera_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.camera_manager.CameraManager
- src.api.deps.get_db
- src.api.routes.camera.get_blender_context

### tests\blender_runtime\test_camera_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.camera_manager.CameraManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_collection_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.collections.router
- src.api.routes.collections.get_collection_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.collection_manager.CollectionManager
- src.schemas.collection.CollectionResponse
- src.api.deps.get_db
- src.api.routes.collection.get_blender_context

### tests\blender_runtime\test_collection_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.collection_manager.CollectionManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_compositor_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.compositor.router
- src.api.routes.compositor.get_compositor_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.compositor_manager.CompositorManager
- src.api.deps.get_db
- src.api.routes.compositor.get_blender_context

### tests\blender_runtime\test_compositor_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.compositor_manager.CompositorManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_geometry_nodes_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.geometry_nodes.router
- src.api.routes.geometry_nodes.get_geometry_nodes_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.geometry_nodes_manager.GeometryNodesManager
- src.api.deps.get_db
- src.api.routes.geometry_nodes.get_blender_context

### tests\blender_runtime\test_geometry_nodes_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.geometry_nodes_manager.GeometryNodesManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_light_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.lights.router
- src.api.routes.lights.get_light_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.light_manager.LightManager
- src.api.deps.get_db
- src.api.routes.light.get_blender_context

### tests\blender_runtime\test_light_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.light_manager.LightManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_material_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.materials.router
- src.api.routes.materials.get_material_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.material_manager.MaterialManager
- src.api.deps.get_db
- src.api.routes.material.get_blender_context

### tests\blender_runtime\test_material_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.material_manager.MaterialManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_modifier_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.modifiers.router
- src.api.routes.modifiers.get_modifier_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.modifier_manager.ModifierManager
- src.api.deps.get_db
- src.api.routes.modifier.get_blender_context

### tests\blender_runtime\test_modifier_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.modifier_manager.ModifierManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_object_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.objects.router
- src.api.routes.objects.get_object_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.object_manager.ObjectManager
- src.schemas.object.ObjectResponse
- src.api.deps.get_db
- src.api.routes.object.get_blender_context

### tests\blender_runtime\test_object_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.object_manager.ObjectManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_render_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.render.router
- src.api.routes.render.get_render_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.render_manager.RenderManager
- src.api.deps.get_db
- src.api.routes.render.get_blender_context

### tests\blender_runtime\test_render_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.render_manager.RenderManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_scene_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.scene.router
- src.api.routes.scene.get_scene_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.scene_manager.SceneManager
- src.schemas.scene.SceneResponse
- src.api.deps.get_db
- src.api.routes.scene.get_blender_context

### tests\blender_runtime\test_scene_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.scene_manager.SceneManager
- src.context.blender_context.BlenderContext

### tests\blender_runtime\test_shader_nodes_api.py
- pytest
- fastapi.testclient.TestClient
- fastapi.FastAPI
- unittest.mock.AsyncMock
- unittest.mock.MagicMock
- src.api.routes.shader_nodes.router
- src.api.routes.shader_nodes.get_shader_nodes_manager
- src.api.deps.get_current_user
- src.db.models.User
- src.blender_runtime.shader_nodes_manager.ShaderNodesManager
- src.api.deps.get_db
- src.api.routes.shader_nodes.get_blender_context

### tests\blender_runtime\test_shader_nodes_manager.py
- pytest
- asyncio
- unittest.mock.MagicMock
- unittest.mock.AsyncMock
- src.blender_runtime.shader_nodes_manager.ShaderNodesManager
- src.context.blender_context.BlenderContext

