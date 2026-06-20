import os
import json
import httpx
from typing import List, Dict, Any

from .base import BaseProvider

class OpenAIProvider(BaseProvider):
    """OpenAI Chat Completion provider.

    Uses the official OpenAI API via async httpx. Expects an environment variable
    ``OPENAI_API_KEY`` to be set. The model used defaults to ``gpt-4o-mini`` but can
    be overridden with ``OPENAI_MODEL``.
    """

    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY environment variable not set")
        self.base_url = "https://api.openai.com/v1/chat/completions"
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.client = httpx.AsyncClient(timeout=30.0)

    async def chat(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        response = await self.client.post(self.base_url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        # Extract useful fields
        choice = data.get("choices", [{}])[0]
        message = choice.get("message", {})
        usage = data.get("usage", {})
        return {
            "content": message.get("content", ""),
            "usage": usage,
        }
