from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CORPUS = [
    {"id": "doc-ml", "title": "Machine learning basics",
     "text": "Machine learning models learn patterns from data. Supervised learning uses labeled examples to train classifiers and regressors."},
    {"id": "doc-cv", "title": "Computer vision",
     "text": "Computer vision systems analyze images. Convolutional networks extract features from pixels for tasks like defect detection and classification."},
    {"id": "doc-rag", "title": "Retrieval augmented generation",
     "text": "Retrieval augmented generation grounds answers in retrieved documents. A retriever finds relevant passages and the answer cites its sources."},
    {"id": "doc-eval", "title": "Model evaluation",
     "text": "Model evaluation uses held-out test data. Accuracy, precision, recall and F1 score summarize classifier quality on unseen examples."},
    {"id": "doc-deploy", "title": "Model deployment",
     "text": "Model deployment serves predictions through an API. FastAPI and Docker are common tools for packaging and serving machine learning models."},
]

class RagLite:
    def __init__(self, corpus=None):
        self.corpus = corpus or CORPUS
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform([d["text"] for d in self.corpus])

    def retrieve(self, question, k=2):
        q = self.vectorizer.transform([question])
        sims = cosine_similarity(q, self.matrix)[0]
        order = sims.argsort()[::-1][:k]
        return [{"doc_id": self.corpus[i]["id"], "title": self.corpus[i]["title"],
                 "score": round(float(sims[i]), 4), "text": self.corpus[i]["text"]}
                for i in order]

    def answer(self, question):
        hits = self.retrieve(question, k=1)
        if not hits or hits[0]["score"] == 0.0:
            return {"answer": "No relevant document found.", "citations": []}
        hit = hits[0]
        sentence = hit["text"].split(". ")[0].strip()
        return {"answer": f"{sentence} [{hit['doc_id']}]",
                "citations": [hit["doc_id"]], "score": hit["score"]}
