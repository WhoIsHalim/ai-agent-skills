# Data and AI example

A retrieval comparison you can run before you touch a model. It builds chunks, runs three retrievers over the same chunks, and prints recall@k and MRR for each, so "the answers are bad" turns into "retrieval misses on these queries".

```bash
python3 rag_eval.py corpus.json --k 3
python3 rag_eval.py corpus.json --k 1 --min-recall 0.9    # exits 1 below the floor
```

`corpus.json` holds documents and judged queries. Replace both with your own data; the point is the method, not the fixture.

## What it shows

On the sample corpus at k=1: keyword 0.95 recall, trigram 0.85, reciprocal rank fusion 0.95 with MRR 1.0. Fusion is the only strategy that never ranks a wrong chunk first, which is the number that matters when the top chunk is what gets pasted into the prompt.

The script says out loud when fusion fails to beat its parents on both metrics. That is the case where the extra component is costing you latency for nothing, and it is the decision most RAG write-ups skip.

## Limits

The keyword scorer is BM25 with fixed `k1` and `b`, not a tuned search engine, and there are no embeddings here on purpose: embeddings need a model, a vector store and a cost, and the first question is whether lexical retrieval already fails. Judge the numbers on your own queries before adding anything.
