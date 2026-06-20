from abc import ABC, abstractmethod
from typing import Dict, Any

class VisionProvider(ABC):
    """Abstract vision provider that returns structured JSON analysis of an image."""

    @abstractmethod
    async def analyze(self, image_path: str) -> Dict[str, Any]:
        """Analyze the image at `image_path` and return a dict with detected objects etc."""
        raise NotImplementedError
