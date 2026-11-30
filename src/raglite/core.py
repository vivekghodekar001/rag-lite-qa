"""Retrieval QA with citations over real 20 Newsgroups documents."""
import numpy as np

CATEGORIES = ["sci.space", "rec.sport.baseball", "comp.graphics", "talk.politics.misc"]

class Retriever:
    def __init__(self, docs):
        from sklearn.feature_extraction.text import TfidfVectorizer
        self.docs = docs
        self.vec = TfidfVectorizer(max_features=4000, stop_words="english")
        self.X = self.vec.fit_transform([d["text"] for d in docs])
    def search(self, query, k=5):
        sims = (self.X @ self.vec.transform([query]).T).toarray().ravel()
        idx = np.argsort(-sims)[:k]
        return [{"doc": self.docs[i], "score": round(float(sims[i]), 4)} for i in idx]
    def answer(self, query):
        top = self.search(query, k=1)[0]
        if top["score"] == 0:
            return {"answer": None, "citation": None, "score": 0.0}
        sentence = top["doc"]["text"].split(". ")[0]
        return {"answer": sentence, "citation": top["doc"]["id"], "score": top["score"]}

def load_newsgroups():
    from sklearn.datasets import fetch_20newsgroups
    tr = fetch_20newsgroups(subset="train", categories=CATEGORIES, remove=("headers", "footers", "quotes"))
    docs = [{"id": f"{tr.target_names[t]}-{i}", "category": tr.target_names[t], "text": " ".join(d.split())}
            for i, (d, t) in enumerate(zip(tr.data, tr.target))]
    return docs

def evaluate_retrieval():
    from sklearn.datasets import fetch_20newsgroups
    docs = load_newsgroups(); r = Retriever(docs)
    te = fetch_20newsgroups(subset="test", categories=CATEGORIES, remove=("headers", "footers", "quotes"))
    hits1 = hits5 = n = 0
    for i in range(0, len(te.data), 7):
        res = r.search(" ".join(te.data[i].split()[:25]), k=5)
        n += 1
        if res[0]["doc"]["category"] == te.target_names[te.target[i]]: hits1 += 1
        if te.target_names[te.target[i]] in [x["doc"]["category"] for x in res]: hits5 += 1
    return {"precision_at_1": round(hits1 / n, 4), "precision_at_5": round(hits5 / n, 4), "n_queries": n}
