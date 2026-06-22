from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseConnector(ABC):
    """Abstract base for connectors (Confluence, SharePoint, GitHub, etc.)."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}

    @abstractmethod
    def fetch(self, *args, **kwargs) -> Any:
        """Fetch raw document or artifact from the source."""
        raise NotImplementedError()

    @abstractmethod
    def stream(self, *args, **kwargs):
        """Stream content (generator) for large artifacts."""
        raise NotImplementedError()
