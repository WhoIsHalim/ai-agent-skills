# RAG and retrieval

Retrieval augmented generation is a search problem wearing an AI costume. Improve recall and precision and the answers improve; improve the prompt and you only improve the presentation of whatever you retrieved.

## Pipeline

```
ingest -> parse -> chunk -> enrich (metadata) -> embed -> index
query -> rewrite (optional) -> filter -> search (hybrid) -> rerank -> assemble context -> generate -> cite
```

Every stage has a measurable effect. Instrument recall at the retrieval stage, so you can tell a retrieval failure from a generation failure.

## Chunking

| Content | Strategy | Why |
|---|---|---|
| Policies, contracts, long prose | 400-800 tokens with 10-15% overlap, split on headings | Preserves clauses; overlap keeps a sentence from being cut in half |
| Code | Split on functions or classes, keep the signature and docstring | A chunk without its signature is unsearchable |
| Tables, forms | Keep the row with its header; never split a row | Loses meaning otherwise |
| Q&A, tickets, chat logs | One unit per turn pair, with conversation metadata | The question is the natural retrieval unit |
| Slides, PDFs with layout | Extract with layout awareness, keep title as metadata | Naive text extraction scrambles columns |

Store with every chunk: source id, title, section path, URL, updated time, tenant/owner, and a stable chunk id. Those fields do the filtering and the citation later.

## Embeddings and indexing

- One embedding model per index. Changing models means re-embedding everything; plan the migration.
- Normalize vectors and use cosine or dot product consistently.
- Store vectors in a vector index (pgvector for Postgres, or a dedicated vector store) and keep the metadata in the same system where possible, so filtering and search do not diverge.
- Approximate indexes trade recall for speed: tune `ef_search` or `nprobe` against your own recall measurement, not defaults.

## Hybrid search beats either half

Combine lexical (BM25) and vector search, then fuse. Lexical catches exact names, codes and rare terms that embeddings blur; vectors catch paraphrase. Reciprocal rank fusion is a good default because it needs no score calibration:

```
score(doc) = sum over retrievers of 1 / (k + rank_i(doc))      # k around 60
```

Then rerank the top 20-50 with a cross-encoder or a reranking model, and keep the top 3-8 for the prompt. Reranking usually buys more quality than a bigger context window.

## Query handling

- **Rewrite** conversational follow-ups into standalone queries before searching ("and the second one?" has no useful embedding).
- **Decompose** multi-part questions into sub-queries, then merge results.
- **Expand** with synonyms only for domain terms you control; blind expansion adds noise.
- **Filter first:** tenant, permission, language, date. A perfect semantic match the user may not see is a leak, not a hit.

## Assembling context

- Order matters: the most relevant chunk first and last; models attend less to the middle.
- Include the source title and section with each chunk so the model can attribute.
- Cap context by tokens, not by chunk count, and drop the lowest-ranked chunks rather than truncating one mid-sentence.
- Tell the model what to do when the context does not contain the answer. "Say you don't know and name what you looked for" beats a confident guess.

## Measuring retrieval

| Metric | Question it answers |
|---|---|
| Recall@k | Is the right chunk in the candidate set at all? |
| Precision@k | How much of the context is relevant? |
| MRR / nDCG | Is the right chunk near the top? |
| Answer groundedness | Does the answer only claim what the context says? |
| Citation accuracy | Does the cited chunk actually support the sentence? |

Build a set of 100+ real questions with the chunk ids that should be retrieved. Recall@20 below about 0.8 means fix retrieval before touching the prompt.

## Failure modes and their fixes

- **Right answer, wrong document:** duplicate or near-duplicate content. De-duplicate at ingest; keep one canonical source.
- **Answers ignore a recent change:** stale index. Track document versions and re-index on write, not on a nightly job only.
- **Confident answer with no support:** no groundedness check. Add a citation requirement and a refusal path.
- **Retrieval returns boilerplate:** headers, footers, navigation text. Strip them at parse time.
- **One tenant sees another's data:** filters applied after search, or metadata missing. Filter inside the query.
