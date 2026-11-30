<p align="center"><img src="assets/banner.png" alt="rag-lite-qa banner" width="100%"></p>

<h1 align="center">rag-lite-qa</h1>

<p align="center"><strong>Answers that always show their source.</strong></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/rag-lite-qa/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://rag-lite-qa.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://rag-lite-qa.vercel.app">https://rag-lite-qa.vercel.app</a></p>

rag-lite-qa is a TF-IDF retrieval QA system over real 20 Newsgroups documents (4 categories). Held-out test queries retrieve same-category training documents with Precision@1 of 0.62 and Precision@5 of 0.94; the web tool searches a real document corpus and cites every answer.

## Dataset

**20 Newsgroups (4 categories)** — Real Usenet posts; evaluation retrieves train documents for held-out test queries. Source: https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| Precision@1 (category match) | 0.6197 |
| Precision@5 | 0.9437 |
| Held-out queries | 213 |

## Features

- TF-IDF retrieval with cosine similarity
- Extractive answers with document citations
- Out-of-corpus questions declined, not guessed
- Add your own documents in the web tool

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/rag-lite-qa.git
cd rag-lite-qa
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Limitations

Lexical retrieval only; paraphrases with no shared vocabulary will miss. Extractive answers quote documents rather than synthesizing.

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
