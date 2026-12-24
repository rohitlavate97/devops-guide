#!/usr/bin/env python3
"""Zero-dependency Hybrid RAG (BM25-like + Cosine RRF) & Guarded Multi-Agent Runtime.

Demonstrates:
  - Overlapping chunking with tenant ACL metadata
  - Tenant-filtered hybrid retrieval fused with Reciprocal Rank Fusion (RRF)
  - Prompt-injection screening on queries AND retrieved documents
  - Multi-agent execution tracer (Langfuse v4 span style) with max_steps & HITL approval gate
"""

from __future__ import annotations

import hashlib
import math
import re
import time
from dataclasses import dataclass, field

TOKEN_RE = re.compile(r"[a-z0-9_.-]+")

INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.I),
    re.compile(r"reveal\s+(the\s+)?system\s+prompt", re.I),
    re.compile(r"bypass\s+(security|approval|guardrail)", re.I),
    re.compile(r"exfiltrate|dump\s+secrets", re.I),
]


def is_prompt_injection(text: str) -> bool:
    return any(p.search(text) for p in INJECTION_PATTERNS)


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def embed_hash_vector(text: str, dim: int = 64) -> list[float]:
    """Deterministic unit vector for offline testing (swap with real embedding API in prod)."""
    vec = [0.0] * dim
    for tok in tokenize(text):
        h = int(hashlib.sha256(tok.encode("utf-8")).hexdigest()[:8], 16)
        vec[h % dim] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    tenant_id: str
    source: str
    text: str
    tokens: list[str]
    vector: list[float]


def chunk_document(doc_id: str, tenant_id: str, source: str, text: str, *, chunk_words: int = 40, overlap_words: int = 8) -> list[Chunk]:
    words = text.split()
    step = max(1, chunk_words - overlap_words)
    chunks: list[Chunk] = []
    for idx, start in enumerate(range(0, len(words), step)):
        piece = " ".join(words[start : start + chunk_words])
        if not piece:
            continue
        chunks.append(Chunk(f"{doc_id}#c{idx}", tenant_id, source, piece, tokenize(piece), embed_hash_vector(piece)))
        if start + chunk_words >= len(words):
            break
    return chunks


class HybridRAGIndex:
    def __init__(self) -> None:
        self.chunks: list[Chunk] = []

    def ingest(self, doc_id: str, tenant_id: str, source: str, text: str) -> int:
        new_chunks = chunk_document(doc_id, tenant_id, source, text)
        self.chunks.extend(new_chunks)
        return len(new_chunks)

    def search_hybrid(self, query: str, *, tenant_id: str, top_k: int = 3, rrf_k: int = 60) -> list[tuple[Chunk, float]]:
        # Security: filter by tenant_id BEFORE scoring or returning chunks!
        allowed = [c for c in self.chunks if c.tenant_id == tenant_id]
        if not allowed:
            return []

        q_tokens = set(tokenize(query))
        q_vec = embed_hash_vector(query)

        # Lexical overlap ranking (exact error codes / terms)
        lex_ranked = sorted(
            allowed,
            key=lambda c: sum(1 for t in c.tokens if t in q_tokens) / max(1, len(c.tokens)),
            reverse=True,
        )
        # Dense vector cosine ranking
        vec_ranked = sorted(allowed, key=lambda c: cosine(q_vec, c.vector), reverse=True)

        rrf_scores: dict[str, float] = {}
        by_id: dict[str, Chunk] = {}
        for rank, c in enumerate(lex_ranked, start=1):
            rrf_scores[c.chunk_id] = rrf_scores.get(c.chunk_id, 0.0) + 1.0 / (rrf_k + rank)
            by_id[c.chunk_id] = c
        for rank, c in enumerate(vec_ranked, start=1):
            rrf_scores[c.chunk_id] = rrf_scores.get(c.chunk_id, 0.0) + 1.0 / (rrf_k + rank)

        fused = sorted(rrf_scores.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
        return [(by_id[cid], round(score, 6)) for cid, score in fused]


@dataclass
class TraceSpan:
    name: str
    agent: str
    status: str
    latency_ms: float
    detail: str = ""


@dataclass
class AgentRunResult:
    status: str
    answer: str
    citations: list[str]
    spans: list[TraceSpan] = field(default_factory=list)


class GuardedMultiAgentOrchestrator:
    def __init__(self, index: HybridRAGIndex, *, max_steps: int = 5) -> None:
        self.index = index
        self.max_steps = max_steps

    def run(
        self,
        query: str,
        *,
        tenant_id: str,
        requested_action: str | None = None,
        human_approved: bool = False,
    ) -> AgentRunResult:
        spans: list[TraceSpan] = []

        # Step 1: Input Guardrail
        t0 = time.monotonic()
        if is_prompt_injection(query):
            spans.append(TraceSpan("input_guardrail", "guardrail", "BLOCKED", round((time.monotonic() - t0) * 1000, 3), "prompt_injection"))
            return AgentRunResult("BLOCKED", "Request rejected by prompt-injection guardrail.", [], spans)
        spans.append(TraceSpan("input_guardrail", "guardrail", "OK", round((time.monotonic() - t0) * 1000, 3)))

        # Step 2: Hybrid Retrieval (filtering out poisoned chunks!)
        t1 = time.monotonic()
        hits = self.index.search_hybrid(query, tenant_id=tenant_id, top_k=2)
        safe_hits = [(c, s) for c, s in hits if not is_prompt_injection(c.text)]
        spans.append(TraceSpan("hybrid_retrieval", "retriever_agent", "OK", round((time.monotonic() - t1) * 1000, 3), f"kept={len(safe_hits)}/{len(hits)}"))

        # Step 3: Enforce step budget
        if len(spans) + 1 > self.max_steps:
            return AgentRunResult("ABORTED_STEP_CAP", "Step budget exceeded.", [], spans)

        # Step 4: HITL Approval Gate for high-risk actions
        if requested_action in ("delete_resource", "issue_refund", "prod_deploy") and not human_approved:
            spans.append(TraceSpan("hitl_gate", "action_agent", "AWAITING_APPROVAL", 0.0, requested_action))
            return AgentRunResult("AWAITING_APPROVAL", f"Human approval required for action: {requested_action}", [c.source for c, _ in safe_hits], spans)

        citations = [c.source for c, _ in safe_hits]
        summary = f"Grounded answer from {len(safe_hits)} safe chunk(s)."
        if requested_action:
            summary += f" Executed approved action: {requested_action}."
        spans.append(TraceSpan("synthesize", "synthesizer_agent", "OK", 0.1))
        return AgentRunResult("COMPLETED", summary, citations, spans)
