# rag-lite-qa

**Retrieval-augmented QA with zero external APIs — TF-IDF retrieval, extractive answers, and source citations.**

## Features
- TF-IDF retriever over a small bundled document corpus (scikit-learn)
- Extractive answers that always cite the source document id
- Graceful "no relevant document" response for out-of-corpus questions
- CLI entry point and a reproducible demo with a citation-accuracy check

## Architecture
```text
question ─► TF-IDF vectorizer ─► cosine similarity ─► top-k documents
                                                          │
answer ◄── first sentence + [doc_id] citation ◄───────────┘
```

## Quickstart
```bash
git clone <this-repo-url>
cd rag-lite-qa
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```
Ask a question:
```bash
PYTHONPATH=src python -m raglite.cli "How are models deployed with an API?"
```

## Usage
```python
from raglite.core import RagLite
rag = RagLite()
rag.answer("Which metrics summarize classifier quality?")
# -> {"answer": "Model evaluation uses held-out test data [doc-eval]", "citations": ["doc-eval"], ...}
```

## Results (measured)
Demo over the 5-document bundled corpus (hand-written demo documents):

| Question | Top-1 citation | Similarity |
|---|---|---:|
| Retrieval augmented generation sources | doc-rag | 0.5345 |
| Serving models through an API | doc-deploy | 0.5600 |
| Classifier quality metrics | doc-eval | 0.4532 |

Top-1 citation accuracy: **3/3** on the demo questions. Tests: 3 passed.

## Limitations
- Lexical TF-IDF retrieval only — no embeddings or semantic search
- Answers are extractive first sentences, not generated text
- Corpus is a 5-document demo set, not a production knowledge base

## Roadmap
- Chunking for larger corpora and BM25 comparison
- Optional embedding retriever behind the same interface
- Answer-span extraction with multiple citations

## Tech stack
Python, scikit-learn, NumPy, pytest. MIT license.
