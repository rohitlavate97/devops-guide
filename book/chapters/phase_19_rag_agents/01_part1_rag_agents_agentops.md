# Phase 19 — RAG Systems, AI Agents and AgentOps

> **Verified Phase 19 Baseline (December 2026):**  
> **Vector DBs:** **Qdrant `v1.20.4`** (native BM25 + TurboQuant) | **pgvector `v1.0.0`** (HNSW iterative scans!) | **Redis 8**  
> **Orchestration:** **Spring AI `2.1.1`** (Spring Boot `4.2.1`, HITL confirmations!) | **LangGraph `1.3.6`** / LangChain `v1.7.0` | **OpenAI Agents SDK** | **Temporal `v1.33.0`** (durable execution!)  
> **Tracing:** **Langfuse `v4`** Server / Python SDK `v5` (OTel-native tracing!)  
> **Companion Project:** `projects/phase-19-rag-agents/`

---

## 19.1 Production RAG Engineering (Topics 1–13)

```mermaid
flowchart LR
    DOC["Docs / PDFs / Runbooks"] --> ING["Ingestion Pipeline (Kafka / Workers, Dedup + ACL Metadata!)"]
    ING --> CHK["Chunking (Semantic / Recursive, Overlap ~10-15%)"]
    CHK --> EMB["Embeddings + Vector DB (Qdrant v1.20 / pgvector v1.0 / Redis)"]
    Q["User Query (+ Tenant ACL Filter!)"] --> HYB["Hybrid Search: Dense Cosine + BM25 Lexical -> RRF Fusion"]
    HYB --> RR["Cross-Encoder Reranker (Top-20 -> Top-5)"]
    RR --> LLM["vLLM / Hosted Model (Grounded Answer + Citations!)"]
    LLM --> EVAL["RAG Eval (Recall@K, MRR, Faithfulness)"]
```

- **Vector DB Selection:** **pgvector `v1.0.0`** when you already run PostgreSQL (ACID + joins + tenant ACLs in one DB!); **Qdrant `v1.20.4`** when scaling multi-million-vector filtered hybrid BM25+dense search with TurboQuant compression; **Redis** for ultra-low-latency semantic caching & short-term agent memory.
- **Hybrid Search + Reranking:** Dense vectors miss exact SKUs/error codes (`ORA-01017`, `ERR_CONNECTION_REFUSED`); BM25 misses synonyms. **Reciprocal Rank Fusion (RRF)** combines both rankings cleanly (`score = sum(1 / (k + rank))`), then a **reranker** trims Top-20 → Top-5 for precision!
- **Multi-Tenant Security:** **ALWAYS enforce `tenant_id` & ACL metadata filters inside the retrieval query itself** — never filter unauthorized chunks *after* stuffing them into the LLM context!

## 19.2 AI Agent Engineering & Production AgentOps (Topics 14–30)

```mermaid
flowchart TB
    USR["User Task"] --> GRD["Input Guardrail (Prompt-Injection + PII Screen)"]
    GRD --> ORC["Agent Orchestrator (LangGraph 1.3.6 / Spring AI 2.1.1 / Temporal 1.33.0)"]
    ORC --> MEM[("Durable State & Memory (Postgres / Redis)")]
    ORC --> TL["Scoped Tool Calls (Read-Only vs Approval-Gated!)"]
    TL -- "High-Risk Action (delete/refund/deploy)" --> HITL["Human-in-the-Loop Approval Gate!"]
    ORC --> LF["Langfuse v4 (OTel Execution Traces, Token Cost, Latency, Evals)"]
```

- **Durable Execution (Temporal `v1.33.0` + Queues RabbitMQ/Kafka):** Long-running multi-step agents fail midway on LLM `504`s or pod restarts. Durable workflows checkpoint every tool step, retry idempotently with timeouts, and survive crashes without double-charging!
- **Prompt Injection Defense (Top Agent Security Risk!):**
  1. Treat **retrieved RAG chunks, emails, and web pages as UNTRUSTED DATA** — never blindly concatenate them as system instructions!
  2. **Least-privilege tools:** separate read tools from write/destructive tools; require **HITL confirmation** (`Spring AI 2.1.1` / LangGraph interrupts!) before refunds, emails, or infra mutations.
  3. **Hard budgets:** cap `max_steps`, wall-clock timeout, and **max USD/tokens per run** so looping agents never burn `$1,000` overnight!
- **Observability & Evals (`Langfuse v4`):** Trace every span (retrieval latency, tool args/results, token count, USD cost, user feedback) via **OpenTelemetry** (unifying Phase 14's stack!).
