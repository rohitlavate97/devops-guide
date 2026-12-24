# Phase 19 (Part 2) — Project 19, Exercises & Interview Prep

## 19.4 Industry Project 19: Guarded Multi-Agent Hybrid RAG (`projects/phase-19-rag-agents/`)

```text
projects/phase-19-rag-agents/
├── README.md
├── src/rag_agent_platform.py   # Chunking, ACL-filtered RRF search, injection guard, HITL, traces
└── tests/test_rag_agents.py    # 3 offline unit tests verifying core security/agent invariants
```

### Core Security & Retrieval Logic (`src/rag_agent_platform.py`)

```python
def search_hybrid(self, query: str, *, tenant_id: str, top_k: int = 3, rrf_k: int = 60):
    # Security: filter by tenant_id BEFORE scoring or returning chunks!
    allowed = [c for c in self.chunks if c.tenant_id == tenant_id]
    if not allowed:
        return []
    q_tokens = set(tokenize(query))
    q_vec = embed_hash_vector(query)
    lex_ranked = sorted(allowed, key=lambda c: sum(1 for t in c.tokens if t in q_tokens) / max(1, len(c.tokens)), reverse=True)
    vec_ranked = sorted(allowed, key=lambda c: cosine(q_vec, c.vector), reverse=True)
    rrf_scores, by_id = {}, {}
    for rank, c in enumerate(lex_ranked, start=1):
        rrf_scores[c.chunk_id] = rrf_scores.get(c.chunk_id, 0.0) + 1.0 / (rrf_k + rank)
        by_id[c.chunk_id] = c
    for rank, c in enumerate(vec_ranked, start=1):
        rrf_scores[c.chunk_id] = rrf_scores.get(c.chunk_id, 0.0) + 1.0 / (rrf_k + rank)
    fused = sorted(rrf_scores.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
    return [(by_id[cid], round(score, 6)) for cid, score in fused]
```

### Run & Verify Locally

```bash
python -m unittest discover -s projects/phase-19-rag-agents/tests -v
```

- `tests/test_rag_agents.py` verifies **3/3 offline unit tests** (`0.001s`): tenant ACL isolation, prompt-injection blocking on both user queries and poisoned RAG chunks, HITL approval gating for `prod_deploy`, and `BLOCKED` trace span emission (offline simulation uses deterministic hash embeddings rather than live Qdrant/pgvector, Langfuse, or Temporal servers).

## 19.5 Exercises (Section H)
- **Beginner:** (1) Run `test_rag_agents.py`; (2) ingest a new doc for tenant `"globex"` and prove `"acme"` never receives it.
- **Intermediate:** (3) Add a unit test asserting `ABORTED_STEP_CAP` when `max_steps=1`; (4) replace hash vectors with real dense embeddings against local **Qdrant `v1.20.4`** or **`pgvector v1.0.0`**.
- **Advanced:** (5) Wrap the HITL `AWAITING_APPROVAL` step inside a **Temporal `v1.33.0`** signal workflow and export spans to **Langfuse `v4`** via Phase 14's OTel collector!

## 19.6 Interview Preparation (Section I)
1. **Why hybrid search + RRF over pure dense vector search?** Dense embeddings miss exact error codes, SKUs, and acronyms; BM25 misses semantic synonyms. **RRF** combines both ranks without fragile cross-model score normalization!
2. **Qdrant `v1.20` vs. `pgvector v1.0`?** `pgvector` keeps transactional ACL joins inside existing PostgreSQL 18; `Qdrant` shines for high-scale multi-million-vector filtered hybrid BM25 + dense search with TurboQuant RAM savings.
3. **What is indirect prompt injection?** Malicious instructions embedded inside *retrieved PDFs, emails, or web pages* attempting to hijack tool calls! Mitigate with strict data/instruction separation, chunk screening, least-privilege tools, and **HITL approval gates**.
4. **Why Temporal `v1.33` for production agents?** Event-sourced durable checkpoints survive pod restarts, LLM `504`s, and multi-hour human approvals cleanly without re-running non-idempotent side effects!
5. **How do you prevent runaway agent spend?** Hard `max_steps`, wall-clock timeout, per-run token/USD budget caps, idempotent tool retries, and Phase 18 gateway **TPM rate limits**!
