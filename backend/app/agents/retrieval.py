from .base import AgentBase
from typing import Dict, Any
from ..embeddings import embed_text
from ..store import store


class RetrievalAgent(AgentBase):
    def __init__(self, name: str = "retrieval", config: Dict[str, Any] = None):
        super().__init__(name, config)

    async def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        query = payload.get("query")
        top_k = payload.get("top_k", 5)
        vec = embed_text(query)
        results = await store.search(vec, top_k=top_k)
        return {"results": results}
