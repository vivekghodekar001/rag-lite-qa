<p align="center"><img src="assets/banner.png" alt="rag-lite-qa banner" width="100%"></p>

<h1 align="center">rag-lite-qa</h1>
<p align="center"><b>Retrieval-augmented QA with zero external APIs — TF-IDF retrieval, extractive answers, and source citations.</b></p>

<p align="center">
  <a href="https://github.com/vivekghodekar001/rag-lite-qa/actions/workflows/ci.yml"><img src="https://github.com/vivekghodekar001/rag-lite-qa/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <a href="https://rag-lite-qa.vercel.app"><img src="https://img.shields.io/badge/demo-live-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <b>Live demo:</b> <a href="https://rag-lite-qa.vercel.app">https://rag-lite-qa.vercel.app</a></p>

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
git clone https://github.com/vivekghodekar001/rag-lite-qa.git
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

---

<p align="right"><sub>Demo project · synthetic/bundled data · metrics measured from local runs</sub></p>
