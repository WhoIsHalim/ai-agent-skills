#!/usr/bin/env python3
"""Measure retrieval quality before blaming the model. No API key needed.

    python3 retrieval_eval.py cases.json
    python3 retrieval_eval.py cases.json --k 10 --min-recall 0.8

cases.json is a list of cases:

    [{"query": "...", "retrieved": ["doc-3", "doc-9", ...], "relevant": ["doc-3", "doc-7"]}]

`retrieved` is the ranked list your pipeline returned, `relevant` is the judged
set for that query. Output: recall@k, MRR@k and precision@k per query and
overall. Exit code 1 when overall recall@k is below --min-recall, so a change
that breaks retrieval cannot merge quietly.
"""
import argparse
import json
import pathlib
import sys


def score(case, k):
    retrieved = case["retrieved"][:k]
    relevant = set(case["relevant"])
    if not relevant:
        raise SystemExit(f"case has no relevant docs: {case['query'][:60]}")
    hits = [d for d in retrieved if d in relevant]
    recall = len(set(hits)) / len(relevant)
    precision = len(hits) / len(retrieved) if retrieved else 0.0
    rr = 0.0
    for rank, doc in enumerate(retrieved, 1):
        if doc in relevant:
            rr = 1.0 / rank
            break
    return recall, precision, rr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--min-recall", type=float, default=0.0)
    args = ap.parse_args()
    cases = json.loads(pathlib.Path(args.cases).read_text(encoding="utf-8"))
    if not cases:
        raise SystemExit("no cases")
    totals = [0.0, 0.0, 0.0]
    worst = []
    for case in cases:
        recall, precision, rr = score(case, args.k)
        totals[0] += recall
        totals[1] += precision
        totals[2] += rr
        if recall < 1.0:
            worst.append((recall, case["query"], [d for d in case["relevant"] if d not in case["retrieved"][:args.k]]))
        print(f"recall {recall:.2f}  precision {precision:.2f}  rr {rr:.2f}  {case['query'][:70]}")
    n = len(cases)
    print(f"\nrecall@{args.k} {totals[0] / n:.3f}   precision@{args.k} {totals[1] / n:.3f}   MRR@{args.k} {totals[2] / n:.3f}   ({n} cases)")
    if worst:
        print("\nmisses to diagnose first:")
        for recall, query, missing in sorted(worst)[:5]:
            print(f"  recall {recall:.2f}  {query[:60]}  missing: {', '.join(missing[:5])}")
    if totals[0] / n < args.min_recall:
        print(f"\nFAIL recall@{args.k} below {args.min_recall}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
