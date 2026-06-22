from abc import ABC, abstractmethod
from typing import Any, Dict


class AgentBase(ABC):
    def __init__(self, name: str, config: Dict[str, Any] = None):
        self.name = name
        self.config = config or {}

    @abstractmethod
    async def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Run the agent with the given payload and return a result dict."""
        raise NotImplementedError()
