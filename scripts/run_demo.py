import json, sys
sys.path.insert(0, "src")
from raglite.core import RagLite

rag = RagLite()
questions = ["How does retrieval augmented generation cite sources?",
             "What tools serve machine learning models through an API?",
             "Which metrics summarize classifier quality?"]
out = [{"question": q, **rag.answer(q)} for q in questions]
correct = sum(1 for o, exp in zip(out, ["doc-rag", "doc-deploy", "doc-eval"])
              if o["citations"] == [exp])
print(json.dumps({"answers": out,
                  "top1_citation_accuracy": f"{correct}/{len(questions)}"}, indent=2))
