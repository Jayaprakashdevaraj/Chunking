import numpy as np
from typing import Optional, Any


class VectorStore:
    def __init__(self, dim: int = 128):
        self.dim = dim
        self.ids = []
        self.vectors = None  # numpy array shape (n, dim)
        self.metadatas = {}

    def _ensure_vectors(self):
        if self.vectors is None:
            self.vectors = np.zeros((0, self.dim), dtype=np.float32)

    def add_vector(self, id: str, vector, metadata: Optional[dict] = None):
        vec = np.asarray(vector, dtype=np.float32)
        if vec.shape[0] != self.dim:
            if vec.shape[0] > self.dim:
                vec = vec[: self.dim]
            else:
                pad = np.zeros(self.dim - vec.shape[0], dtype=np.float32)
                vec = np.concatenate([vec, pad])
        self._ensure_vectors()
        self.vectors = np.vstack([self.vectors, vec.reshape(1, -1)])
        self.ids.append(id)
        self.metadatas[id] = metadata or {}

    def search(self, query_vector, top_k: int = 5):
        if self.vectors is None or len(self.ids) == 0:
            return []
        q = np.asarray(query_vector, dtype=np.float32)
        if q.shape[0] != self.dim:
            if q.shape[0] > self.dim:
                q = q[: self.dim]
            else:
                pad = np.zeros(self.dim - q.shape[0], dtype=np.float32)
                q = np.concatenate([q, pad])
        q_norm = q / (np.linalg.norm(q) + 1e-12)
        v_norms = self.vectors / (np.linalg.norm(self.vectors, axis=1, keepdims=True) + 1e-12)
        sims = v_norms.dot(q_norm)
        top_idx = np.argsort(-sims)[:top_k]
        results = []
        for idx in top_idx:
            id_ = self.ids[idx]
            results.append({"id": id_, "score": float(sims[idx]), "metadata": self.metadatas.get(id_)})
        return results


# default in-memory store used by API during this phase
default_store = VectorStore(dim=128)
