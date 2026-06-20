import os
import asyncio
import google.generativeai as genai
from typing import List, Dict, Any

from .base import BaseProvider

class GeminiProvider(BaseProvider):
    """Google Gemini LLM provider.

    Requires ``GEMINI_API_KEY`` environment variable. Model defaults to
    ``gemini-1.5-flash`` but can be overridden with ``GEMINI_MODEL``.
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY environment variable not set")
        genai.configure(api_key=api_key)
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
        self.model = genai.GenerativeModel(self.model_name)

    async def chat(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        # Gemini expects a single prompt string; concatenate messages.
        prompt = "\n".join(m.get("content", "") for m in messages)
        loop = asyncio.get_event_loop()
        response = await loop.run_in_executor(None, self.model.generate_content, prompt)
        # The response object has a .text attribute.
        content = getattr(response, "text", str(response))
        return {"content": content, "usage": {}}

    async def embed(self, text: str) -> List[float]:
        # Gemini embedding via rest endpoint – not implemented in SDK yet.
        raise NotImplementedError("Gemini embeddings not implemented")
