from .base import AgentBase
from typing import Dict, Any


class SummarizerAgent(AgentBase):
    def __init__(self, name: str = "summarizer", config: Dict[str, Any] = None):
        super().__init__(name, config)

    async def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # naive summarizer: join short summaries
        items = payload.get("analysis", [])
        joined = "\n".join([i.get("summary", "") for i in items])
        if len(joined) > 1000:
            joined = joined[:1000] + "..."
        return {"summary": joined}
