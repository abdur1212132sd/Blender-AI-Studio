import os
from typing import Dict, Any

from .base import VisionProvider
from .gemini_provider import GeminiVisionProvider
from .mock_provider import MockVisionProvider

class VisionManager:
    """Selects appropriate VisionProvider based on GEMINI_API_KEY.
    Falls back to MockVisionProvider when key is missing.
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            self.provider: VisionProvider = GeminiVisionProvider()
        else:
            self.provider = MockVisionProvider()

    async def analyze(self, image_path: str) -> Dict[str, Any]:
        return await self.provider.analyze(image_path)
