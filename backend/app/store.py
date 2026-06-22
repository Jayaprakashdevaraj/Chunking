import os
from .vector_store import default_store
from .vector_store_mongo import MongoVectorStore
from .db import db as mongo_db


class InMemoryAsyncStore:
    def __init__(self, base_store):
        self.base = base_store

    async def add_vector(self, id: str, vector, metadata: dict = None, text: str = None):
        # store text inside metadata for in-memory store
        meta = dict(metadata or {})
        if text is not None:
            meta.setdefault("text", text)
        self.base.add_vector(id, vector, metadata=meta)

    async def search(self, query_vector, top_k: int = 5):
        return self.base.search(query_vector, top_k)

    async def keyword_search(self, query: str, top_k: int = 10):
        # naive in-memory keyword search against metadata.text
        res = []
        for idx, id_ in enumerate(self.base.ids):
            meta = self.base.metadatas.get(id_, {})
            text = meta.get("text", "")
            if query.lower() in text.lower():
                res.append({"id": id_, "chunk_text": text, "metadata": meta})
                if len(res) >= top_k:
                    break
        return res

    async def get_chunk_text(self, id: str):
        meta = self.base.metadatas.get(id, {})
        return meta.get("text")


_selected = os.getenv("VECTOR_STORE", "memory").lower()
if _selected == "mongo":
    store = MongoVectorStore(mongo_db)
else:
    store = InMemoryAsyncStore(default_store)
