import json, sys
from raglite.core import RagLite

def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    question = " ".join(argv) or "How does retrieval augmented generation cite sources?"
    print(json.dumps(RagLite().answer(question), indent=2))

if __name__ == "__main__":
    main()
