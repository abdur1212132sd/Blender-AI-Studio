from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseProvider(ABC):
    """Abstract base class for LLM and Vision providers.

    Implementations must provide ``generate`` and optionally ``chat`` methods.
    ``generate`` returns a dictionary with at least a ``content`` key and may
    include ``usage`` (token counts) for cost tracking.
    """

    @abstractmethod
    async def generate(self, messages: List[Dict[str, str]], **kwargs: Any) -> Dict[str, Any]:
        """Generate a response from the provider.

        Parameters
        ----------
        messages: List[Dict[str, str]]
            List of messages following OpenAI/Google style.
        **kwargs: Any
            Additional provider‑specific arguments.
        """
        raise NotImplementedError

    async def chat(self, messages: List[Dict[str, str]], **kwargs: Any) -> Dict[str, Any]:
        """Alias for ``generate`` for providers that expose a chat API.
        By default simply forwards to ``generate``.
        """
        return await self.generate(messages, **kwargs)
