import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import Camera
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class CameraManager(BaseManager):
    """Manage Blender cameras using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_cameras(self) -> List[Camera]:
        """Return a list of all cameras from DB."""
        logger.info({"manager": "CameraManager", "operation": "list_cameras", "msg": "Listing cameras"})
        def _list():
            return self.db.query(Camera).all()
        return await self.run_in_thread(_list)

    async def get_camera(self, camera_id: int) -> Optional[Camera]:
        """Retrieve a single camera by ID."""
        logger.info({"manager": "CameraManager", "operation": "get_camera", "camera_id": camera_id})
        def _get():
            return self.db.query(Camera).filter(Camera.id == camera_id).first()
        return await self.run_in_thread(_get)

    async def create_camera(self, name: str, cam_type: str = "PERSP", description: Optional[str] = None) -> Camera:
        """Create a new camera in DB and Blender."""
        logger.info({"manager": "CameraManager", "operation": "create_camera", "name": name, "type": cam_type})
        
        # Create in DB
        def _create_db():
            new_cam = Camera(name=name, type=cam_type, description=description)
            self.db.add(new_cam)
            self.db.commit()
            self.db.refresh(new_cam)
            return new_cam
            
        new_cam = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        code = f"""import bpy
cam_data = bpy.data.cameras.new(name='{name}_data')
cam_data.type = '{cam_type}'
new_cam = bpy.data.objects.new(name='{name}', object_data=cam_data)
bpy.context.scene.collection.children[0].objects.link(new_cam) if bpy.context.scene.collection.children else bpy.context.scene.collection.objects.link(new_cam)
"""
        await self.blender.execute(code)
        
        return new_cam

    async def update_camera(self, camera_id: int, **kwargs) -> Optional[Camera]:
        logger.info({"manager": "CameraManager", "operation": "update_camera", "camera_id": camera_id})
        obj = await self.get_camera(camera_id)
        if not obj:
            return None

        def _update_db():
            for key, value in kwargs.items():
                if value is not None and hasattr(obj, key):
                    setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
            return obj

        return await self.run_in_thread(_update_db)

    async def delete_camera(self, camera_id: int) -> bool:
        """Delete a camera by ID from DB and Blender."""
        logger.info({"manager": "CameraManager", "operation": "delete_camera", "camera_id": camera_id})
        cam = await self.get_camera(camera_id)
        if not cam:
            return False

        cam_name = cam.name

        def _delete_db():
            self.db.delete(cam)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
cam = bpy.data.objects.get('{cam_name}')
if cam:
    bpy.data.objects.remove(cam)
"""
        await self.blender.execute(code)
        return True
