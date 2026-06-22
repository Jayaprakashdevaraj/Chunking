from .base import BaseConnector


class GitHubConnector(BaseConnector):
    def __init__(self, repo: str, token: str = None, **kwargs):
        super().__init__(kwargs)
        self.repo = repo

    def fetch_file(self, path: str, ref: str = "main"):
        # placeholder: use GitHub API to fetch file contents
        return {"repo": self.repo, "path": path, "ref": ref, "content": "GitHub file placeholder"}

    def stream(self, path: str, ref: str = "main"):
        yield self.fetch_file(path, ref)["content"]
