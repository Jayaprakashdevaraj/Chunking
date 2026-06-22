import hashlib
import numpy as np
import os

# Optional support for sentence-transformers when requested via env var EMBEDDER=sbert
_sbert_model = None
if os.getenv("EMBEDDER", "").lower() == "sbert":
    try:
        from sentence_transformers import SentenceTransformer

        _sbert_model = SentenceTransformer(os.getenv("SBERT_MODEL", "all-MiniLM-L6-v2"))
    except Exception:
        _sbert_model = None


def embed_text(text: str, dim: int = 128):
    """Return an embedding for `text`.

    - If `EMBEDDER=sbert` and sentence-transformers is available, use it.
    - Otherwise use a deterministic SHA256-seeded random vector.
    """
    if text is None:
        text = ""
    if _sbert_model is not None:
        vec = _sbert_model.encode(text)
        vec = np.asarray(vec, dtype=np.float32)
        # pad or truncate to desired dim
        if vec.shape[0] != dim:
            if vec.shape[0] > dim:
                vec = vec[:dim]
            else:
                pad = np.zeros(dim - vec.shape[0], dtype=np.float32)
                vec = np.concatenate([vec, pad])
        vec = vec / (np.linalg.norm(vec) + 1e-12)
        return vec

    # fallback deterministic embedder
    h = hashlib.sha256(text.encode("utf-8")).digest()
    seed = int.from_bytes(h[:8], "big", signed=False) % (2 ** 32)
    rng = np.random.RandomState(seed)
    vec = rng.normal(size=(dim,)).astype(np.float32)
    vec = vec / (np.linalg.norm(vec) + 1e-12)
    return vec
