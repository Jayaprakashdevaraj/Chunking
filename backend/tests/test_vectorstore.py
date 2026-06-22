from app.vector_store import VectorStore


def test_vectorstore_add_and_search():
    vs = VectorStore(dim=4)
    vs.add_vector("a", [1, 0, 0, 0], metadata={"text": "A"})
    vs.add_vector("b", [0, 1, 0, 0], metadata={"text": "B"})
    res = vs.search([0.9, 0.1, 0, 0], top_k=1)
    assert len(res) == 1
    assert res[0]["id"] if isinstance(res[0], dict) else res[0]['id']
    assert res[0]["id"] == "a"
