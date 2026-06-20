import json
from typing import List, Dict, Any

from src.memory.engine import MemoryEngine
from src.vision.engine import VisionEngine
from src.db import models
from src.db.session import get_db

class ContextManager:
    """Collects all relevant context pieces for a request and returns a unified dict.

    The manager loads:
    * Conversation history (Memory entries with agent_id='conversation')
    * Project information (Project model)
    * Memory entries for other domains (character, style, asset, etc.)
    * Vision analysis results (if an image was uploaded)
    * Runtime state (e.g., current task id, timestamp)
    * User preferences (Memory with agent_id='user_preferences')
    """

    def __init__(self):
        self.memory_engine = MemoryEngine()
        self.vision_engine = VisionEngine()

    def _load_conversation(self, project_id: int) -> List[Dict[str, Any]]:
        # Retrieve conversation memory entries for the given project
        records = self.memory_engine.get_memory_by_type('conversation')
        conv = []
        for r in records:
            if r.content.get('project_id') == project_id:
                conv.append(r.content)
        # Sort by creation time if present
        conv.sort(key=lambda x: x.get('created_at'))
        return conv

    def _load_project(self, project_id: int) -> Dict[str, Any]:
        db = next(get_db())
        proj = db.query(models.Project).filter(models.Project.id == project_id).first()
        if not proj:
            return {}
        return {
            "id": proj.id,
            "name": proj.name,
            "description": proj.description,
            "status": proj.status,
            "created_at": proj.created_at.isoformat() if proj.created_at else None,
        }

    def _load_user_prefs(self, user_id: int) -> Dict[str, Any]:
        records = self.memory_engine.get_memory_by_type('user_preferences')
        for r in records:
            if r.content.get('user_id') == user_id:
                return r.content.get('prefs', {})
        return {}

    def _load_memory_by_type(self, agent_id: str) -> List[Dict[str, Any]]:
        records = self.memory_engine.get_memory_by_type(agent_id)
        return [r.content for r in records]

    def assemble_context(
        self,
        project_id: int,
        user_id: int,
        image_path: str | None = None,
        runtime_state: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        """Collect and merge all context sections.

        Returns a dictionary ready for PromptEngine injection.
        """
        context: Dict[str, Any] = {}
        context["project"] = self._load_project(project_id)
        context["conversation"] = self._load_conversation(project_id)
        # Load various memory categories
        for cat in ["character", "style", "asset", "environment", "execution"]:
            context[cat] = self._load_memory_by_type(cat)
        context["user_preferences"] = self._load_user_prefs(user_id)
        context["runtime"] = runtime_state or {}
        if image_path:
            # Vision analysis returns structured JSON
            context["vision"] = self.vision_engine.analyze_image(image_path)
        else:
            context["vision"] = {}
        return context
