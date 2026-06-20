import os
import json
import asyncio
from typing import List, Dict, Any
import httpx
from .base import BaseProvider
from .openai_provider import OpenAIProvider
from .gemini_provider import GeminiProvider

# Provider fallback order as per final decisions
FALLBACK_ORDER = ["gemini", "openai", "claude", "openrouter", "ollama"]

class ProviderManager:
    """Central manager to route requests to LLM providers with fallback.
    Also provides a unified interface for embeddings.
    """

    def __init__(self) -> None:
        self.providers: Dict[str, BaseProvider] = {
            "openai": OpenAIProvider(),
            "gemini": GeminiProvider(),
            # Future providers can be added here
        }
        self.fallback_order = FALLBACK_ORDER
        # Simple in‑memory cache for embeddings (key -> vector)
        self._embedding_cache: Dict[str, List[float]] = {}

    async def _call_provider(self, provider_name: str, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        provider = self.providers.get(provider_name)
        if not provider:
            raise ValueError(f"Provider '{provider_name}' not configured.")
        return await provider.chat(messages)

    async def chat(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """Attempt to get a response using the fallback order.
        Returns the first successful provider response.
        """
        last_error = None
        for name in self.fallback_order:
            try:
                return await self._call_provider(name, messages)
            except Exception as exc:  # pylint: disable=broad-except
                last_error = exc
                # Log the failure; in production you would use structured logging
                print(f"Provider {name} failed: {exc}. Trying next.")
                continue
        # If we exhaust all providers, raise the last error
        raise RuntimeError(f"All providers failed. Last error: {last_error}")

    async def get_embedding(self, text: str) -> List[float]:
        """Get embedding vector for a piece of text using the first provider that supports embeddings.
        Currently OpenAI and Gemini support embeddings; we pick the first available.
        """
        if text in self._embedding_cache:
            return self._embedding_cache[text]
        # Try providers in order until one returns an embedding
        for name in self.fallback_order:
            provider = self.providers.get(name)
            if provider and hasattr(provider, "embed"):
                try:
                    embedding = await provider.embed(text)
                    self._embedding_cache[text] = embedding
                    return embedding
                except Exception as exc:  # pylint: disable=broad-except
                    print(f"Embedding with provider {name} failed: {exc}")
                    continue
        raise RuntimeError("No provider could generate an embedding for the given text.")
