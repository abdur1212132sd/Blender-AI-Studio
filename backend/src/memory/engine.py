import os
import json
import uuid
from typing import List, Dict, Any, Tuple

import faiss
import numpy as np
from sqlalchemy.orm import Session

from src.db.session import get_db
from src.db import models
from src.providers.manager import ProviderManager

class MemoryEngine:
    """Memory Engine managing different memory types with SQLite persistence and FAISS vector store.

    Supported memory categories: conversation, project, character, style, asset, user_preference, execution.
    Each entry is stored in the `memory` table with `agent_id` indicating the category.
    Embeddings are generated via the ProviderManager using the default embedding model.
    """

    def __init__(self, embedding_provider: str = "openai"):
        self.embedding_provider = embedding_provider
        self.provider_manager = ProviderManager()
        # Initialize FAISS index (using inner product for cosine similarity)
        self.dimension = 1536  # typical dimension for OpenAI text-embedding-ada-002
        self.index_path = os.path.abspath('faiss_index.bin')
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)
        else:
            self.index = faiss.IndexFlatIP(self.dimension)
        # Mapping of vector id to memory record id
        self.id_map: Dict[int, int] = {}
        self._load_id_map()

    def _load_id_map(self):
        """Load existing memory entries from DB and map vector ids to record ids."""
        db: Session = next(get_db())
        records = db.query(models.Memory).all()
        for rec in records:
            # Assume content contains an "embedding" field if previously stored
            emb = rec.content.get("embedding")
            if emb:
                vec = np.array(emb, dtype=np.float32).reshape(1, -1)
                # Add to index (FAISS will assign next id automatically)
                self.index.add(vec)
                vid = self.index.ntotal - 1
                self.id_map[vid] = rec.id
        # Save index after loading
        faiss.write_index(self.index, self.index_path)

    def _embed(self, text: str) -> List[float]:
        """Obtain embedding from the provider manager."""
        # Use provider manager's chat with a special system prompt to get embedding (or use embeddings API if available)
        # Here we call a generic method; providers should implement `get_embedding`
        response = self.provider_manager.get_embedding(text, provider=self.embedding_provider)
        return response

    def add_memory(self, agent_id: str, context_key: str, content: Dict[str, Any]) -> int:
        """Add a new memory entry.
        content should contain the raw data; embedding will be added automatically.
        Returns the DB record id.
        """
        db: Session = next(get_db())
        text = json.dumps(content)
        embedding = self._embed(text)
        # Store embedding in content for persistence
        content["embedding"] = embedding
        mem = models.Memory(agent_id=agent_id, context_key=context_key, content=content)
        db.add(mem)
        db.commit()
        db.refresh(mem)
        # Add vector to FAISS
        vec = np.array(embedding, dtype=np.float32).reshape(1, -1)
        self.index.add(vec)
        vid = self.index.ntotal - 1
        self.id_map[vid] = mem.id
        # Persist index
        faiss.write_index(self.index, self.index_path)
        return mem.id

    def search(self, query: str, top_k: int = 5) -> List[Tuple[int, Dict[str, Any]]]:
        """Semantic search over stored memories.
        Returns list of (record_id, content) sorted by similarity.
        """
        embedding = self._embed(query)
        vec = np.array(embedding, dtype=np.float32).reshape(1, -1)
        distances, indices = self.index.search(vec, top_k)
        results = []
        db: Session = next(get_db())
        for idx in indices[0]:
            if idx == -1:
                continue
            rec_id = self.id_map.get(idx)
            if rec_id:
                mem = db.query(models.Memory).filter(models.Memory.id == rec_id).first()
                if mem:
                    results.append((mem.id, mem.content))
        return results

    def get_memory_by_type(self, agent_id: str) -> List[models.Memory]:
        db: Session = next(get_db())
        return db.query(models.Memory).filter(models.Memory.agent_id == agent_id).all()

    def reset(self):
        """Clear all memories and reset FAISS index."""
        db: Session = next(get_db())
        db.query(models.Memory).delete()
        db.commit()
        self.index.reset()
        self.id_map.clear()
        if os.path.exists(self.index_path):
            os.remove(self.index_path)

# ProviderManager extension for embeddings
# Add this method inside ProviderManager (if not present) via monkey patching below

def _provider_get_embedding(self, text: str, provider: str = "openai") -> List[float]:
    """Retrieve embedding vector using chosen provider.
    Currently supports OpenAI (text-embedding-ada-002) and Anthropic (if available).
    """
    if provider == "openai":
        import openai
        # Ensure OPENAI_API_KEY is set in env
        resp = openai.embeddings.create(input=text, model="text-embedding-ada-002")
        return resp.data[0].embedding
    elif provider == "anthropic":
        from anthropic import Anthropic
        client = Anthropic()
        # Anthropic does not have public embedding; fallback to OpenAI
        raise NotImplementedError("Anthropic embedding not implemented")
    else:
        raise ValueError(f"Unsupported embedding provider: {provider}")

# Attach method to ProviderManager class dynamically
ProviderManager.get_embedding = _provider_get_embedding
