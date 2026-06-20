import os
import json
from typing import Dict, Any
from .base import VisionProvider

class MockVisionProvider(VisionProvider):
    """Fallback mock provider returning static structured JSON.
    This is used when no real Gemini API key is configured.
    """

    async def analyze(self, image_path: str) -> Dict[str, Any]:
        # Basic validation of image existence
        if not os.path.isfile(image_path):
            raise FileNotFoundError(f"Image not found: {image_path}")
        # Return a static placeholder structure representing typical analysis output
        return {
            "objects": [],
            "characters": [],
            "materials": [],
            "lighting": {},
            "camera": {},
            "colors": [],
            "composition": {},
            "style": {},
            "texture": {},
            "environment": {}
        }
