# Phase 19 — RAG Systems, AI Agents and AgentOps

> **Verified Phase 19 Baseline (December 2026):**  
> **Vector DBs:** **Qdrant `v1.20.4`** (native BM25 + TurboQuant compression) | **pgvector `v1.0.0`** (HNSW iterative scans!) | **Redis 8**  
> **Orchestration & Queues:** **Spring AI `2.1.1`** (Spring Boot `4.2.1`, HITL confirmations!) | **LangGraph `1.3.6`** / LangChain `v1.7.0` | **OpenAI Agents SDK** | **Temporal `v1.33.0`** | **RabbitMQ / Kafka `4.2`**  
> **Observability & Evals:** **Langfuse `v4`** Server / Python SDK `v5` (OpenTelemetry-native tracing!)  
> **Companion Project:** `projects/phase-19-rag-agents/`

---

## 19.1 Production RAG Engineering Architecture (Topics 1–13)

Fine-tuning embeds static knowledge expensively and cannot enforce real-time per-user permissions. **Retrieval-Augmented Generation (RAG)** grounds LLM answers dynamically inside fresh, ACL-scoped enterprise documents with verifiable citations.

```mermaid
flowchart TB
    DOC["Docs / PDFs / Runbooks / Wikis"] --> ING["Async Ingestion (Kafka / Workers, Dedup + ACL Metadata)"]
    ING --> CHK["Chunking (Semantic / Recursive, ~10-15% Overlap)"]
    CHK --> EMB["Embeddings -> Vector DB (Qdrant v1.20 / pgvector v1.0 / Redis)"]
    Q["User Query + Verified Tenant ACL"] --> HYB["Hybrid Search: Dense Cosine + BM25 Lexical -> RRF Fusion"]
    EMB --> HYB
    HYB --> RR["Cross-Encoder Reranker (Top-20 -> Top-5)"]
    RR --> LLM["vLLM / Hosted LLM (Grounded Answer + Source Citations)"]
    LLM --> EVAL["RAG Eval (Recall@K, MRR, Faithfulness, Citation Accuracy)"]
```

### Key Production RAG Decisions

- **Vector DB Selection:**

| Engine | Core Strength | When to Pick |
| :--- | :--- | :--- |
| **`pgvector v1.0.0`** | ACID joins with relational ACL/user tables; HNSW iterative scans | Already running PostgreSQL 18; `< 10M` vectors; strict transactional consistency |
| **`Qdrant v1.20.4`** | Purpose-built filtered HNSW, **native BM25**, **TurboQuant** RAM savings | Multi-million-vector hybrid search, heavy payload filtering, dedicated AI search tier |
| **`Redis 8` / Valkey** | Sub-millisecond RAM lookups | **Semantic caching** (skip duplicate LLM calls!) & short-term conversation memory |

- **Chunking & Ingestion Pipelines:** Never chop PDFs blindly mid-table! Preserve headings/markdown boundaries (`~300–600` tokens with `10–15%` overlap), hash documents for idempotent deduplication, store `tenant_id`, `doc_version`, and `acl_groups` metadata on every chunk, and **delete stale chunks** when source docs are deleted/revoked!
- **Hybrid Search + Reciprocal Rank Fusion (RRF):** Pure dense embeddings miss exact SKUs, UUIDs, and error codes (`ORA-01017`, `exit 137`); pure BM25 misses synonyms (*"crash"* vs *"OOMKilled"*). **RRF** combines both ranked lists cleanly without fragile score scaling: `score(d) = sum(1 / (k + rank_i(d)))` (`k = 60` default). Follow with a **cross-encoder reranker** trimming `Top-20 → Top-5` before filling expensive LLM context!
- **RAG Evaluation:** Track **Retrieval** (`Recall@K`, `MRR`, `nDCG`) separately from **Generation** (**faithfulness/groundedness**, answer relevance, citation correctness) on a golden QA dataset in CI!

> [!WARNING]
> **Multi-Tenant Security Invariant:** **ALWAYS filter `tenant_id` and ACL groups inside the vector DB query *before* scoring or retrieving chunks.** Never retrieve global Top-20 and filter unauthorized chunks in Python *after* or—worse—inside the LLM prompt!

## 19.2 AI Agent Engineering & Production AgentOps (Topics 14–30)

```mermaid
flowchart TB
    USR["User Task + Tenant Claims"] --> GRD["Input Guardrail (Prompt Injection + PII Redaction)"]
    GRD --> ORC["Agent Orchestrator (LangGraph 1.3.6 / Spring AI 2.1.1 / Temporal 1.33.0)"]
    ORC --> MEM[("Persistent State & Checkpoints (Postgres / Redis)")]
    ORC --> TL["Scoped Tool Calling (Read-Only vs Approval-Gated Writes)"]
    TL -- "High-Risk Action (delete/refund/deploy)" --> HITL["Human-in-the-Loop Approval Gate"]
    ORC --> LF["Langfuse v4 (OTel Spans, Tokens, USD Cost, Tool Errors, Evals)"]
```

- **Agent Frameworks:**
  - **Spring AI `2.1.1`** — best for Java 25 / Spring Boot `4.2.1` teams integrating MCP tools, advisors, and **HITL confirmations** directly inside existing enterprise backends.
  - **LangGraph `1.3.6`** (LangChain `v1.7.0`) — explicit stateful directed graphs with cycles, checkpointing, and human interrupts for complex Python multi-agent pipelines.
  - **OpenAI Agents SDK** — lightweight Python/TS handoff & tracing primitives when standardizing on OpenAI-compatible APIs.
- **Durable Execution & Background Workers (`Temporal v1.33.0` + Kafka/RabbitMQ):** Long-running multi-step agents die midway on `504` timeouts, pod restarts, or 4-hour human approvals. **Temporal** persists workflow history event-by-event so retries, exponential backoff, timeouts, and post-approval resumptions execute **idempotently without double-charging or duplicating side effects!**
- **Top Agent Security Risk — Indirect Prompt Injection:**
  1. Treat **retrieved RAG PDFs, tickets, emails, and scraped web pages as UNTRUSTED DATA** — never concatenate them directly into system-role instructions!
  2. **Least-privilege tool scoping:** Separate read tools (`get_order`) from mutating/destructive tools (`issue_refund`, `prod_deploy`, `delete_resource`).
  3. **HITL approval gates:** Pause execution durably until a human approves high-impact mutations with full parameter preview.
  4. **Hard runaway-spend limits:** Enforce `max_steps`, wall-clock timeouts, per-run token/USD caps, and Phase 18 gateway **TPM limits**!
- **Observability & Evals (`Langfuse v4` / SDK `v5`):** OpenTelemetry-native traces capture every agent span (retrieval latency, chunks kept/blocked, tool args/results, TTFT, USD cost, user feedback) unified with Phase 14's collector!

## 19.3 RAG & AgentOps Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Check | Fix |
| :--- | :--- | :--- | :--- |
| **Agent hallucinates despite RAG** | Bad chunking, weak recall, or noisy Top-20 context | Inspect `hybrid_retrieval` span in **Langfuse `v4`** | Add RRF hybrid search + cross-encoder reranker; tune overlap |
| **Cross-tenant text leaked** | Post-retrieval ACL filtering or missing payload index | Audit query filter params + red-team test | Enforce mandatory `tenant_id` pre-filter in DB query |
| **Looping agent drains `$200` fast** | Missing `max_steps` / retry cap / gateway budget | Langfuse trace span count + LiteLLM cost metric | Enforce `max_steps`, idempotency keys, daily USD cap |
| **Double refund on timeout retry** | Non-idempotent tool executed after transient `504` | Temporal activity retry history | Pass idempotency keys to downstream payment/write APIs |
| **Hijacked tool call from PDF** | **Indirect prompt injection** in retrieved chunk | Review guardrail span + raw chunk text | Filter untrusted chunks, isolate system/data roles, require HITL |
