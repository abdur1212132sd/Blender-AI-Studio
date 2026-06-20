import os
import json
from typing import Dict, Any
import google.generativeai as genai
from .base import VisionProvider

class GeminiVisionProvider(VisionProvider):
    """Vision provider using Google Gemini API.
    Requires GEMINI_API_KEY environment variable.
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY not set – Gemini provider unavailable.")
        genai.configure(api_key=api_key)
        # Using the gemini-pro-vision model which supports image input
        self.model = genai.GenerativeModel('gemini-pro-vision')

    async def analyze(self, image_path: str) -> Dict[str, Any]:
        # Load image bytes
        with open(image_path, "rb") as f:
            img_bytes = f.read()
        # Gemini expects either a file path or raw bytes wrapped in a Part – use genai.upload_file for simplicity
        # Here we use the raw bytes directly as a Part (supported in recent SDKs)
        try:
            response = self.model.generate_content([img_bytes])
            # The model’s response may be a string containing JSON; attempt to parse
            try:
                data = json.loads(response.text)
            except Exception:
                data = {"raw_output": response.text}
            return data
        except Exception as exc:
            raise RuntimeError(f"Gemini vision analysis failed: {exc}")
