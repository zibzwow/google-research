"""Synthetic, inspectable signal-pipeline trace. NOT Google's ranking algorithm.

Run: python3 implementations/trace_003.py
All features, coefficients and examples are invented. See Research Note 003.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
from typing import Iterable


@dataclass(frozen=True)
class SyntheticDocument:
    doc_id: str
    domain: str
    anchors: float
    body: float
    clicks_topic: float
    pagerank_proxy: float
    trust_proxy: float
    navboost_proxy: float
    rerank_delta: float = 0.0


def sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    y = math.exp(x)
    return y / (1.0 + y)


def _positive_or_zero(name: str, value: float) -> float:
    if not isinstance(value, (float, int)) or isinstance(value, bool):
        raise TypeError(f"{name}: expected explicit numeric value, got {type(value).__name__}")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name}: must be finite and non-negative")
    return float(value)


def trace_one(d: SyntheticDocument) -> dict:
    raw_fields = ("anchors", "body", "clicks_topic", "pagerank_proxy", "trust_proxy", "navboost_proxy")
    raw = {k: _positive_or_zero(k, getattr(d, k)) for k in raw_fields}
    delta = d.rerank_delta
    if not isinstance(delta, (int, float)) or not math.isfinite(delta):
        raise ValueError("rerank_delta must be finite")
    log_features = {key: math.log1p(value) for key, value in raw.items()}
    # EXAMPLE ONLY: coefficients, transformations and bucket mapping are arbitrary.
    topic_logit = (0.60 * log_features["anchors"] + 1.10 * log_features["body"]
                   + 0.20 * log_features["clicks_topic"] - 3.0)
    quality_logit = (1.20 * log_features["pagerank_proxy"]
                     + 0.70 * log_features["trust_proxy"] - 3.0)
    t_star = sigmoid(topic_logit)
    q_star = sigmoid(quality_logit)
    navboost = sigmoid(log_features["navboost_proxy"] - 2.8)
    final_ir = 0.55 * t_star + 0.25 * q_star + 0.20 * navboost
    reranked_score = final_ir + float(delta)
    return {"doc_id": d.doc_id, "domain": d.domain, "raw": raw,
            "transformed": log_features, "top_level": {"T_star": t_star,
            "Q_star": q_star, "Navboost_proxy": navboost},
            "synthetic_final_ir": final_ir, "rerank_delta": delta,
            "synthetic_postrank_score": reranked_score}


def trace_many(docs: Iterable[SyntheticDocument]) -> dict:
    traces = [trace_one(d) for d in docs]
    before = [d["doc_id"] for d in sorted(traces, key=lambda r: (-r["synthetic_final_ir"], r["doc_id"]))]
    after = [d["doc_id"] for d in sorted(traces, key=lambda r: (-r["synthetic_postrank_score"], r["doc_id"]))]
    return {"warning": "SYNTHETIC ONLY: not Google scores, formula or predictive rankings",
            "traces": traces, "final_ir_order": before, "postrank_order": after}


if __name__ == "__main__":
    docs = [
        SyntheticDocument("doc_a", "a.example", 12, 13, 4, 2, 4, 10, -0.15),
        SyntheticDocument("doc_b", "b.example", 8, 16, 3, 8, 6, 7, 0.08),
        SyntheticDocument("doc_c", "c.example", 5, 9, 2, 3, 6, 4, 0.0),
    ]
    print(json.dumps(trace_many(docs), indent=2, ensure_ascii=False, sort_keys=True))
