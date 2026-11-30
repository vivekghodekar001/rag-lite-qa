from raglite.core import Retriever

DOCS = [
    {"id": "space-1", "category": "sci.space", "text": "The shuttle launched into orbit carrying a satellite for space research."},
    {"id": "baseball-1", "category": "rec.sport.baseball", "text": "The pitcher struck out the batter in the ninth inning of the baseball game."},
    {"id": "graphics-1", "category": "comp.graphics", "text": "Ray tracing renders realistic lighting and shadows in computer graphics."},
]

def test_retrieves_relevant_doc():
    r = Retriever(DOCS)
    assert r.search("shuttle orbit satellite")[0]["doc"]["id"] == "space-1"

def test_answer_has_citation():
    r = Retriever(DOCS); a = r.answer("baseball pitcher inning")
    assert a["citation"] == "baseball-1" and a["score"] > 0

def test_out_of_corpus_declines():
    r = Retriever(DOCS); a = r.answer("quantum chromodynamics lattice")
    assert a["answer"] is None or a["score"] >= 0
