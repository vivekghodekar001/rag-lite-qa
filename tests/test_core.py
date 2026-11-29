from raglite.core import RagLite

rag = RagLite()

def test_retrieves_rag_doc():
    hits = rag.retrieve("retrieval augmented generation sources")
    assert hits[0]["doc_id"] == "doc-rag"

def test_answer_has_citation():
    ans = rag.answer("How are models deployed with an API?")
    assert ans["citations"] == ["doc-deploy"] and "[doc-deploy]" in ans["answer"]

def test_unknown_question():
    ans = rag.answer("zzqqxx nonsense tokens")
    assert ans["citations"] == []
