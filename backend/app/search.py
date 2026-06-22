from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from .embeddings import embed_text
from .store import store

router = APIRouter()


class IndexIn(BaseModel):
    chunk_id: str
    text: str
    metadata: Optional[dict] = None


class SearchIn(BaseModel):
    query: str
    top_k: Optional[int] = 5


@router.post("/index")
async def index_chunk(payload: IndexIn):
    vec = embed_text(payload.text)
    # store vector and chunk text (for keyword search)
    await store.add_vector(payload.chunk_id, vec, metadata=payload.metadata, text=payload.text)
    return {"status": "indexed", "chunk_id": payload.chunk_id}


@router.post("/semantic")
async def semantic_search(payload: SearchIn):
    vec = embed_text(payload.query)
    results = await store.search(vec, top_k=payload.top_k)
    return {"results": results}


@router.post("/hybrid")
async def hybrid_search(payload: SearchIn):
    vec = embed_text(payload.query)
    vector_results = await store.search(vec, top_k=payload.top_k)
    # attempt keyword search if available
    keyword_results = []
    if hasattr(store, "keyword_search"):
        try:
            keyword_results = await store.keyword_search(payload.query, top_k=payload.top_k)
        except Exception:
            keyword_results = []
    return {"results": {"vector": vector_results, "keyword": keyword_results}, "type": "hybrid"}


@router.post("/conversation")
async def conversation_search(payload: SearchIn):
    vec = embed_text(payload.query)
    results = await store.search(vec, top_k=payload.top_k)
    return {"results": results, "type": "conversation"}
