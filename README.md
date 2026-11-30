<table align="center"><tr><td><img src="assets/logo.webp" alt="rag-lite-qa logo" width="96"></td><td>

# rag-lite-qa

**Answers that always show their source.**

</td></tr></table>

<p align="center"><img src="assets/banner.png" alt="rag-lite-qa banner" width="100%"></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/rag-lite-qa/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://rag-lite-qa.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://rag-lite-qa.vercel.app">https://rag-lite-qa.vercel.app</a></p>

## Overview

A retrieval-QA system over real 20 Newsgroups documents. TF-IDF cosine retrieval finds the most relevant documents and the answer is the top document's opening sentence, always shown with its `[doc-id]` citation — extractive by design, so nothing is invented.

## Highlights

- TF-IDF cosine retrieval with category-pure 60-document browser corpus
- Cited extractive answers with top-5 score table
- Held-out Precision@5 0.9437 over 213 queries
- Category filters and query suggestions
- Input-first: paste your own documents, build the index, and ask questions over them

## Architecture

```mermaid
flowchart LR
  A[Question] --> B[TF-IDF index]
  B --> C[Top-5 documents]
  C --> D[Extractive answer]
  D --> E[Answer + citation]
```

## Dataset

| Field | Value |
| --- | --- |
| Name | 20 Newsgroups (4 categories) |
| Source | https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset |
| Size | 2239 |
| Notes | Real Usenet posts; evaluation retrieves train documents for held-out test queries. |

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| Precision@1 | 0.6197 |
| Precision@5 | 0.9437 |
| Held-out queries | 213 |
| Categories | comp.graphics, rec.sport.baseball, sci.space, talk.politics.misc |

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/rag-lite-qa.git
cd rag-lite-qa
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage

```python
from raglite.core import Retriever, load_newsgroups
r = Retriever(load_newsgroups())
print(r.answer("space shuttle orbit satellite launch"))
```

## Project structure

```text
rag-lite-qa/
├── src/raglite/        # core logic (dataset loaders, models, evaluation)
├── scripts/run_demo.py    # end-to-end demo on the real dataset
├── tests/test_core.py     # offline unit tests (no network)
├── index.html             # live interactive demo
├── assets/                # logo + banner
└── Dockerfile             # containerized run
```

## Design

The live demo uses a **Skeuomorphic research library with minimalist reading layout** interface: a compact tabbed app shell (tool first, results and methods one tap away) so the working tool fits the viewport with minimal scrolling.

## Limitations

Extractive answers only; vocabulary mismatch between query and documents lowers recall.

## Roadmap

- Expand automated tests around edge cases
- Add dataset versioning notes when upstream data changes
- Benchmark against one additional baseline

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
