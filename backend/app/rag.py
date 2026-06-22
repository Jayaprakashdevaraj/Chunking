from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from .embeddings import embed_text
from .store import store

router = APIRouter()


class RAGRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5


@router.post("/ask")
async def ask_rag(payload: RAGRequest):
    vec = embed_text(payload.query)
    retrieved = await store.search(vec, top_k=payload.top_k)
    # fetch chunk texts
    contexts = []
    sources = []
    for r in retrieved:
        cid = r.get("id")
        text = None
        if hasattr(store, "get_chunk_text"):
            try:
                text = await store.get_chunk_text(cid)
            except Exception:
                text = None
        if not text:
            # fallback: metadata may contain text
            text = (r.get("metadata") or {}).get("text")
        if text:
            contexts.append(text)
            sources.append({"id": cid, "score": r.get("score")})

    if not contexts:
        return {"answer": "No relevant documents found.", "sources": []}

    # naive "generation": concatenate top contexts
    answer = "\n---\n".join(contexts[:3])
    if len(answer) > 1000:
        answer = answer[:1000] + "..."

    return {"answer": answer, "sources": sources}
