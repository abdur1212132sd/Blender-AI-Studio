from sqlalchemy import Column, Integer, String, Boolean, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from src.db.session import Base

class CostLog(Base):
    __tablename__ = "cost_logs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String, nullable=False)
    model_name = Column(String, nullable=False)
    prompt_tokens = Column(Integer, nullable=False)
    completion_tokens = Column(Integer, nullable=False)
    total_tokens = Column(Integer, nullable=False)
    estimated_cost_usd = Column(String, nullable=False)
    request_timestamp = Column(DateTime(timezone=True), server_default=func.now())
    latency_ms = Column(Integer, nullable=True)
    success = Column(Boolean, default=True)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    
    projects = relationship("Project", back_populates="owner")

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="projects")
    scenes = relationship("Scene", back_populates="project")
    assets = relationship("Asset", back_populates="project")

class Scene(Base):
    __tablename__ = "scenes"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    
    project = relationship("Project", back_populates="scenes")
    collections = relationship("Collection", back_populates="scene")
    cameras = relationship("Camera", back_populates="scene")
    lights = relationship("Light", back_populates="scene")
    compositor_nodes = relationship("CompositorNode", back_populates="scene")
    animations = relationship("Animation", back_populates="scene")
    render_settings = relationship("RenderSetting", back_populates="scene", uselist=False)

class Collection(Base):
    __tablename__ = "collections"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="collections")
    objects = relationship("Object", back_populates="collection")

class Object(Base):
    __tablename__ = "objects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False, default="MESH")
    description = Column(String, nullable=True)
    collection_id = Column(Integer, ForeignKey("collections.id"))
    
    collection = relationship("Collection", back_populates="objects")
    materials = relationship("Material", back_populates="object")
    modifiers = relationship("Modifier", back_populates="object")

class Camera(Base):
    __tablename__ = "cameras"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False, default="PERSP")
    description = Column(String, nullable=True)
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="cameras")

class Light(Base):
    __tablename__ = "lights"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False, default="POINT")
    description = Column(String, nullable=True)
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="lights")

class Material(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    object_id = Column(Integer, ForeignKey("objects.id"))
    
    object = relationship("Object", back_populates="materials")
    shader_nodes = relationship("ShaderNode", back_populates="material")

class Modifier(Base):
    __tablename__ = "modifiers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False, default="SUBSURF")
    description = Column(String, nullable=True)
    object_id = Column(Integer, ForeignKey("objects.id"))
    
    object = relationship("Object", back_populates="modifiers")
    geometry_nodes = relationship("GeometryNode", back_populates="modifier")

class GeometryNode(Base):
    __tablename__ = "geometry_nodes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    modifier_id = Column(Integer, ForeignKey("modifiers.id"))
    
    modifier = relationship("Modifier", back_populates="geometry_nodes")

class ShaderNode(Base):
    __tablename__ = "shader_nodes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    material_id = Column(Integer, ForeignKey("materials.id"))
    
    material = relationship("Material", back_populates="shader_nodes")

class CompositorNode(Base):
    __tablename__ = "compositor_nodes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="compositor_nodes")

class Animation(Base):
    __tablename__ = "animations"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    frames = Column(Integer, nullable=False, default=250)
    description = Column(String, nullable=True)
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="animations")

class RenderSetting(Base):
    __tablename__ = "render_settings"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    resolution_x = Column(Integer, nullable=False, default=1920)
    resolution_y = Column(Integer, nullable=False, default=1080)
    engine = Column(String, nullable=False, default="CYCLES")
    scene_id = Column(Integer, ForeignKey("scenes.id"))
    
    scene = relationship("Scene", back_populates="render_settings")

class Asset(Base):
    __tablename__ = "assets"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    path = Column(String, nullable=False)
    description = Column(String, nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    
    project = relationship("Project", back_populates="assets")
