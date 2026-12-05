#!/usr/bin/env python3
"""Compare retrieval strategies before touching the model. Standard library only.

    python3 rag_eval.py corpus.json
    python3 rag_eval.py corpus.json --k 5 --min-recall 0.8

Three retrievers run over the same chunks: keyword (BM25 without the tuning
knobs), trigram similarity (catches typos and partial words), and reciprocal
rank fusion of the two. If fusion does not beat both parents on your data, the
extra complexity is not paying for itself, and this prints that verdict.

Exit code 1 when the best strategy misses --min-recall, so a retrieval change
that quietly loses answers cannot merge.
"""
import argparse
import json
import math
import pathlib
import re
import sys

WORD = re.compile(r"[a-z0-9]+")


def tokens(text):
    return WORD.findall(text.lower())


def chunk(doc, size=60, overlap=15):
    words = doc["text"].split()
    out, start = [], 0
    while start < len(words):
        piece = words[start:start + size]
        out.append({"id": f"{doc['id']}#{start}", "doc": doc["id"], "text": " ".join(piece)})
        if start + size >= len(words):
            break
        start += size - overlap
    return out


class Keyword:
    """BM25 with fixed k1 and b. Good enough to rank; not a search engine."""

    k1, b = 1.5, 0.75

    def __init__(self, chunks):
        self.chunks = chunks
        self.df = {}
        self.tf = []
        self.lens = []
        for c in chunks:
            toks = tokens(c["text"])
            counts = {}
            for t in toks:
                counts[t] = counts.get(t, 0) + 1
            self.tf.append(counts)
            self.lens.append(len(toks))
            for t in counts:
                self.df[t] = self.df.get(t, 0) + 1
        self.avg = sum(self.lens) / max(len(self.lens), 1)

    def scores(self, query):
        q = tokens(query)
        n = len(self.chunks)
        out = []
        for i, counts in enumerate(self.tf):
            s = 0.0
            for t in q:
                if t not in counts:
                    continue
                idf = math.log(1 + (n - self.df[t] + 0.5) / (self.df[t] + 0.5))
                tf = counts[t]
                s += idf * (tf * (self.k1 + 1)) / (tf + self.k1 * (1 - self.b + self.b * self.lens[i] / self.avg))
            out.append((s, i))
        return out


def trigrams(text):
    words = tokens(text)
    grams = set()
    for w in words:
        padded = f"  {w} "
        grams.update(padded[i:i + 3] for i in range(len(padded) - 2))
    return grams


def trigram_scores(chunks, query):
    q = trigrams(query)
    out = []
    for i, c in enumerate(chunks):
        g = trigrams(c["text"])
        inter = len(q & g)
        union = len(q | g) or 1
        out.append((inter / union, i))
    return out


def rrf(rank_lists, k=60):
    fused = {}
    for scores in rank_lists:
        ranked = sorted(scores, key=lambda x: -x[0])
        for rank, (_, idx) in enumerate(ranked, 1):
            fused[idx] = fused.get(idx, 0.0) + 1.0 / (k + rank)
    return sorted(((v, i) for i, v in fused.items()), key=lambda x: -x[0])


def evaluate(chunks, queries, ranked, k):
    recall, rr = 0.0, 0.0
    for query in queries:
        relevant = set(query["relevant"])
        ordered = sorted(ranked[query["query"]], key=lambda x: -x[0])
        top = [chunks[idx]["doc"] for _, idx in ordered[:k]]
        recall += len(set(top) & relevant) / len(relevant)
        for rank, doc in enumerate(top, 1):
            if doc in relevant:
                rr += 1.0 / rank
                break
    n = len(queries)
    return recall / n, rr / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corpus")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--min-recall", type=float, default=0.0)
    args = ap.parse_args()
    data = json.loads(pathlib.Path(args.corpus).read_text(encoding="utf-8"))
    chunks = [c for doc in data["documents"] for c in chunk(doc)]
    keyword = Keyword(chunks)

    ranked = {"keyword": {}, "trigram": {}, "fusion": {}}
    for q in data["queries"]:
        ks = keyword.scores(q["query"])
        ts = trigram_scores(chunks, q["query"])
        ranked["keyword"][q["query"]] = ks
        ranked["trigram"][q["query"]] = ts
        ranked["fusion"][q["query"]] = rrf([ks, ts])

    print(f"{len(data['documents'])} documents -> {len(chunks)} chunks, {len(data['queries'])} queries, k={args.k}\n")
    results, mrrs = {}, {}
    for name in ranked:
        recall, mrr = evaluate(chunks, data["queries"], ranked[name], args.k)
        results[name], mrrs[name] = recall, mrr
        print(f"{name:8} recall@{args.k} {recall:.3f}   MRR@{args.k} {mrr:.3f}")

    best = max(results, key=lambda name: (results[name], mrrs[name]))
    print(f"\nbest: {best} (recall@{args.k} {results[best]:.3f}, MRR {mrrs[best]:.3f})")
    parents = max(results["keyword"], results["trigram"])
    if results["fusion"] < parents and mrrs["fusion"] < max(mrrs["keyword"], mrrs["trigram"]):
        print("fusion lost to both parents on both metrics: drop it, or fix the ranking before adding complexity.")
    elif results["fusion"] >= parents:
        print("fusion matched or beat both parents: the extra complexity is earning its place on this data.")
    if results[best] < args.min_recall:
        print(f"FAIL recall@{args.k} below {args.min_recall}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
