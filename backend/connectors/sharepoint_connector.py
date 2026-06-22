from .base import BaseConnector


class SharepointConnector(BaseConnector):
    def __init__(self, site_url: str, client_id: str = None, client_secret: str = None, **kwargs):
        super().__init__(kwargs)
        self.site_url = site_url

    def fetch(self, path: str):
        return {"path": path, "content": "SharePoint content placeholder"}

    def stream(self, path: str):
        yield self.fetch(path)["content"]
