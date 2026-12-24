# Phase 19 (Part 2) — Project 19, Exercises & Interview Prep

## 19.3 Project 19: Guarded Multi-Agent Hybrid RAG Platform (`projects/phase-19-rag-agents/`)
- `src/rag_agent_platform.py`: executable zero-dep platform combining:
  1. **Overlapping chunker** + deterministic bag-of-n-grams/hash vector embeddings.
  2. **Tenant-ACL-filtered Hybrid Retrieval** (BM25-style lexical + dense cosine similarity fused via **Reciprocal Rank Fusion `RRF`**!).
  3. **Prompt-injection guardrail** rejecting instruction-override payloads inside user queries *and* poisoned RAG documents!
  4. **Multi-agent orchestrator** (`retriever_agent` → `synthesizer_agent` → optional `action_agent`) enforcing **`max_steps`**, **per-run budget cap**, **HITL confirmation** for destructive tools, and **Langfuse-shaped execution trace spans**!
- `tests/test_rag_agents.py`: verifies tenant ACL isolation, prompt-injection blocking on both queries and poisoned RAG chunks, HITL approval gating for `prod_deploy`, and `BLOCKED` trace span emission (3 unit tests; offline zero-dependency simulation using deterministic hash embeddings).

## 19.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-19-rag-agents/tests -v`; (2) add a second tenant `"globex"` and prove zero cross-tenant chunk leakage; (3) swap hash embeddings for real dense embeddings + **Qdrant `v1.20.4`** or **pgvector `v1.0.0`**; (4) wire **Langfuse `v4`** OTel exporter endpoint into Phase 14's collector!
- **Interview Q&A:**
  1. **Why hybrid search + RRF over pure vector search?** Vector similarity misses exact error codes, IDs, and acronyms; BM25 misses semantic synonyms. RRF fuses both ranks without brittle score normalization!
  2. **Qdrant vs. pgvector `v1.0`?** pgvector fits existing PostgreSQL stacks needing strict transactional ACL joins; Qdrant excels at high-scale filtered vector/BM25 search with TurboQuant memory savings.
  3. **What is indirect prompt injection?** Malicious instructions hidden inside a *retrieved PDF/webpage/email* hijacking an agent's tool calls! Defend with data/instruction separation, scoped least-privilege tools, HITL approval gates, and output validation.
  4. **Why Temporal `v1.33` for production agents?** Checkpoints each step durably so crashes, timeouts, or 3-hour HITL approvals resume cleanly without re-executing non-idempotent side effects!
  5. **How do you stop runaway agent spend?** Hard `max_steps`, wall-clock timeout, per-run token/USD budget cap, and LLM gateway TPM limits (Phase 18!).
