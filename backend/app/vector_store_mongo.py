import numpy as np
from typing import Optional


class MongoVectorStore:
    def __init__(self, db, dim: int = 128, embeddings_col: str = "embeddings", chunks_col: str = "chunks"):
        self.db = db
        self.dim = dim
        self.embeddings = db[embeddings_col]
        self.chunks = db[chunks_col]

    async def add_vector(self, id: str, vector, metadata: Optional[dict] = None, text: Optional[str] = None):
        vec = vector.tolist() if hasattr(vector, "tolist") else list(vector)
        doc = {"_id": id, "vector": vec, "metadata": metadata or {}}
        await self.embeddings.replace_one({"_id": id}, doc, upsert=True)
        if text is not None:
            chunk_doc = {"_id": id, "chunk_text": text, "metadata": metadata or {}}
            await self.chunks.replace_one({"_id": id}, chunk_doc, upsert=True)

    async def search(self, query_vector, top_k: int = 5):
        cursor = self.embeddings.find({})
        docs = await cursor.to_list(length=10000)
        if not docs:
            return []
        ids = [d["_id"] for d in docs]
        vecs = [np.array(d["vector"], dtype=np.float32) for d in docs]
        metadatas = [d.get("metadata", {}) for d in docs]
        M = np.vstack(vecs)
        q = np.asarray(query_vector, dtype=np.float32)
        if q.shape[0] != self.dim:
            if q.shape[0] > self.dim:
                q = q[: self.dim]
            else:
                pad = np.zeros(self.dim - q.shape[0], dtype=np.float32)
                q = np.concatenate([q, pad])
        q_norm = q / (np.linalg.norm(q) + 1e-12)
        v_norms = M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-12)
        sims = v_norms.dot(q_norm)
        top_idx = np.argsort(-sims)[:top_k]
        results = []
        for idx in top_idx:
            results.append({"id": ids[idx], "score": float(sims[idx]), "metadata": metadatas[idx]})
        return results

    async def keyword_search(self, query: str, top_k: int = 10):
        # simple regex-based keyword search against stored chunks
        cursor = self.chunks.find({"chunk_text": {"$regex": query, "$options": "i"}}).limit(top_k)
        results = []
        async for doc in cursor:
            results.append({"id": doc["_id"], "chunk_text": doc.get("chunk_text"), "metadata": doc.get("metadata", {})})
        return results

    async def get_chunk_text(self, id: str):
        doc = await self.chunks.find_one({"_id": id})
        if not doc:
            return None
        return doc.get("chunk_text")
