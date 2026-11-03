"""Research 011: auditable hybrid *candidate retrieval* (not Google Search code).

Design: retain R010 lexical index unmodified. Explicit single-hop rewrite rules
and optionally INJECTED, precomputed vectors provide independent candidate
sources. No network, automatic semantic model, spelling AI or Google checkpoint.
Original and rewritten lexical scores are never added to vector cosine scores.
Ranking of the union follows source priority and each source's independent
rank. Strict constraints can be provided by manually labeled document tags.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import re
import unicodedata
from typing import Iterable, Mapping, Sequence

from implementations.candidate_retrieval_010 import CandidateIndex, tokenize

_IDENTIFIER = re.compile(r"(?<![\w-])(?:[a-z]{2,}[-_][a-z0-9]+(?:[-_][a-z0-9]+)*|[a-z]+\d+[a-z0-9-]*)(?![\w-])", re.I)
_SCRIPT_RANGES = (("hangul", 0xAC00, 0xD7AF), ("thai", 0x0E00, 0x0E7F),
                  ("cyrillic", 0x0400, 0x052F), ("han", 0x4E00, 0x9FFF))


def normalize(s: str) -> str:
    return unicodedata.normalize("NFKC", s).casefold()


def identifiers(s: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(normalize(m.group()) for m in _IDENTIFIER.finditer(normalize(s))))


def has_exact_identifier(text: str, needle: str) -> bool:
    return re.search(r"(?<![\w-])" + re.escape(needle) + r"(?![\w-])", normalize(text)) is not None


def script_hints(text: str) -> tuple[str, ...]:
    codepoints = {ord(c) for c in text}
    hints = {name for name, low, high in _SCRIPT_RANGES if any(low <= c <= high for c in codepoints)}
    if any(c in text for c in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        hints.add("latin")
    return tuple(sorted(hints))


@dataclass(frozen=True)
class RewriteRule:
    rule_id: str
    source_phrase: str
    target_phrase: str
    provenance: str  # e.g. "curated:manual-v1"; no silent neural expansion

    def __post_init__(self):
        if not all(isinstance(x, str) and x.strip() for x in (
                self.rule_id, self.source_phrase, self.target_phrase, self.provenance)):
            raise ValueError("rewrite rules require nonempty explicit provenance and text")


@dataclass(frozen=True)
class QueryVariant:
    text: str
    variant_id: str
    source: str
    provenance: str


@dataclass(frozen=True)
class QueryPlan:
    original_query: str
    original_terms: tuple[str, ...]
    locale: str | None
    scripts: tuple[str, ...]
    protected_identifiers: tuple[str, ...]
    negated_terms: tuple[str, ...]
    variants: tuple[QueryVariant, ...]
    diagnostics: tuple[str, ...]


class QueryPlanner:
    def __init__(self, rules: Iterable[RewriteRule] = (), *, max_variants: int = 12):
        self.rules = tuple(rules)
        if not isinstance(max_variants, int) or isinstance(max_variants, bool) or max_variants < 1:
            raise ValueError("max_variants must be a positive integer")
        if len({r.rule_id for r in self.rules}) != len(self.rules):
            raise ValueError("rewrite rule IDs must be unique")
        self.max_variants = max_variants

    def plan(self, query: str, *, locale: str | None = None) -> QueryPlan:
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be nonempty text")
        if locale is not None and not isinstance(locale, str):
            raise ValueError("locale must be a string or None")
        # Negation detection deliberately only covers immediately adjacent
        # English 'not X', 'no X', 'without X'. It is a warning-level heuristic.
        words = tokenize(query)
        negations = tuple(dict.fromkeys(words[i+1] for i in range(len(words)-1)
                                        if words[i] in ("not", "no", "without")))
        protected = identifiers(query)
        variants = [QueryVariant(query, "original", "lexical", "original query")]
        seen = {normalize(query)}
        for rule in self.rules:
            # Require phrase boundaries so ALPHA-1 cannot match ALPHA-11.
            source = normalize(rule.source_phrase)
            regexp = re.compile(r"(?<![\w-])" + re.escape(source) + r"(?![\w-])")
            if any(x in tokenize(rule.source_phrase) for x in negations):
                continue
            result, substitutions = regexp.subn(rule.target_phrase, normalize(query), count=1)
            if not substitutions or result in seen:
                continue
            if any(not has_exact_identifier(result, x) for x in protected):
                continue
            variants.append(QueryVariant(result, rule.rule_id, "curated_rewrite", rule.provenance))
            seen.add(result)
            if len(variants) >= self.max_variants:
                break
        return QueryPlan(query, words, locale, script_hints(query), protected, negations,
                         tuple(variants),
                         ("Scripts are Unicode hints, not inferred user locale",
                          "Negation parsing is a limited English heuristic, not BERT",
                          "Rewrites are explicit one-hop rules with provenance"))


@dataclass(frozen=True)
class SourceEvidence:
    source: str
    query_variant: str
    variant_id: str
    rank: int
    score: float
    score_space: str
    model_id: str


@dataclass(frozen=True)
class CandidateTrace:
    url: str
    evidence: tuple[SourceEvidence, ...]
    matched_sources: tuple[str, ...]
    language: str
    excluded_reason: str | None


@dataclass(frozen=True)
class HybridRetrieval:
    plan: QueryPlan
    candidates: tuple[CandidateTrace, ...]
    excluded: tuple[CandidateTrace, ...]
    total_before_filter: int
    total_after_filter: int
    diagnostics: tuple[str, ...]


def _norm_vector(v: Sequence[float]) -> tuple[float, ...]:
    if isinstance(v, (str, bytes)):
        raise TypeError("vector must be a sequence of numbers")
    try:
        values = tuple(float(x) for x in v)
    except (TypeError, ValueError) as exc:
        raise ValueError("invalid vector") from exc
    if not values or any(not math.isfinite(x) for x in values):
        raise ValueError("vector must be nonempty and finite")
    norm = math.sqrt(sum(x*x for x in values))
    if norm == 0:
        raise ValueError("vector must be nonzero")
    return tuple(x / norm for x in values)


class InjectedVectorSource:
    """Cosine over manually supplied or externally precomputed vectors.

    Explicit vectors are necessary because this package DOES NOT contain any
    embedding model. The source/model ID must tell users what made the vectors.
    """

    def __init__(self, document_vectors: Mapping[str, Sequence[float]],
                 query_vectors: Mapping[str, Sequence[float]], *, model_id: str):
        if not isinstance(model_id, str) or not model_id.strip():
            raise ValueError("model_id is required")
        self.document_vectors = {url: _norm_vector(v) for url, v in document_vectors.items()}
        self.query_vectors = {normalize(q): _norm_vector(v) for q, v in query_vectors.items()}
        dimensions = {len(v) for v in (*self.document_vectors.values(), *self.query_vectors.values())}
        if len(dimensions) > 1:
            raise ValueError("all query/document vectors must have the same dimension")
        self.model_id = model_id

    def retrieve(self, query: str, *, permitted_urls: set[str],
                 limit: int = 50, minimum_cosine: float = 0.0) -> tuple[tuple[str, float], ...]:
        if not 1 <= limit or not math.isfinite(minimum_cosine) or not -1 <= minimum_cosine <= 1:
            raise ValueError("invalid vector retrieval limits")
        q = self.query_vectors.get(normalize(query))
        if q is None:
            return ()
        scores = [(url, sum(a*b for a,b in zip(q, vec)))
                  for url, vec in self.document_vectors.items() if url in permitted_urls]
        scores = [(url, score) for url, score in scores if score >= minimum_cosine]
        return tuple(sorted(scores, key=lambda item: (-item[1], item[0]))[:limit])


class HybridCandidateRetriever:
    """Source-preserving candidate union; NOT fused Google ranking."""

    def __init__(self, index: CandidateIndex, *, planner: QueryPlanner | None = None,
                 vector_source: InjectedVectorSource | None = None,
                 document_tags: Mapping[str, Iterable[str]] | None = None):
        self.index = index
        self.planner = planner if planner is not None else QueryPlanner()
        self.vector_source = vector_source
        self.document_tags = {url: frozenset(tags) for url, tags in (document_tags or {}).items()}
        if any(url not in index.documents for url in self.document_tags):
            raise ValueError("tag metadata references URL absent from canonical index")

    def search(self, query: str, *, locale: str | None = None, top_k: int = 10,
               per_source_limit: int = 50, document_language: str | None = None,
               required_tags: Iterable[str] = (), forbidden_tags: Iterable[str] = (),
               block_negated_terms: bool = False, minimum_cosine: float = 0.0) -> HybridRetrieval:
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError("top_k must be positive integer")
        if not isinstance(per_source_limit, int) or isinstance(per_source_limit, bool) or per_source_limit < 1:
            raise ValueError("per_source_limit must be positive integer")
        if document_language is not None and not isinstance(document_language, str):
            raise ValueError("document_language must be a string or None")
        required, forbidden = frozenset(required_tags), frozenset(forbidden_tags)
        plan = self.planner.plan(query, locale=locale)
        evidence: dict[str, list[SourceEvidence]] = {}
        # IMPORTANT: no score arithmetic between lexical and cosine sources.
        for variant in plan.variants:
            lexical = self.index.search(variant.text, mode="OR", top_k=per_source_limit)
            for rank, hit in enumerate(lexical.results, 1):
                evidence.setdefault(hit.url, []).append(SourceEvidence(
                    "lexical" if variant.source == "lexical" else "rewrite",
                    variant.text, variant.variant_id, rank, hit.score,
                    "BM25-like R010 score", "R010 lexical baseline"))
        if self.vector_source is not None:
            dense = self.vector_source.retrieve(plan.original_query,
                                                permitted_urls=set(self.index.documents),
                                                limit=per_source_limit,
                                                minimum_cosine=minimum_cosine)
            for rank, (url, score) in enumerate(dense, 1):
                evidence.setdefault(url, []).append(SourceEvidence(
                    "injected_vector", plan.original_query, "original", rank, score,
                    "cosine [-1, 1]", self.vector_source.model_id))
        def sortkey(item: CandidateTrace):
            # Order is a source-priority diagnostic, NOT calibrated final ranking.
            return (min((0 if e.source == "lexical" else 1 if e.source == "rewrite" else 2,
                         e.rank) for e in item.evidence), item.url)
        kept, excluded = [], []
        for url in sorted(evidence):
            doc = self.index.documents[url]
            tags = self.document_tags.get(url, frozenset())
            raw = " ".join((doc.title, doc.body, *doc.anchors))
            reason = None
            if document_language and doc.language != document_language:
                reason = "document_language_mismatch"
            elif any(not has_exact_identifier(raw, ident) for ident in plan.protected_identifiers):
                reason = "protected_identifier_missing"
            elif not required.issubset(tags):
                reason = "required_tags_missing"
            elif forbidden.intersection(tags):
                reason = "forbidden_tags_present"
            elif block_negated_terms and any(neg in tokenize(raw) for neg in plan.negated_terms):
                reason = "negated_term_present_heuristic"
            ev = tuple(evidence[url])
            hit = CandidateTrace(url, ev, tuple(dict.fromkeys(e.source for e in ev)), doc.language, reason)
            (excluded if reason else kept).append(hit)
        kept.sort(key=sortkey)
        excluded.sort(key=sortkey)
        return HybridRetrieval(plan, tuple(kept[:top_k]), tuple(excluded), len(evidence), len(kept),
                               ("SOURCE PRIORITY ONLY; no calibrated cross-source ranking",
                                "Vector source is injected, not a built-in Google model",
                                "Explicit tags and protected identifiers are constraints, not inferred semantics",
                                "Source limits can reduce recall; use high per_source_limit for benchmarks"))


def recall_at_k(retriever: HybridCandidateRetriever,
                judgments: Mapping[str, set[str]], *, k: int = 10, **search_kwargs) -> dict[str, float]:
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be positive")
    values = {}
    for query, relevant in judgments.items():
        if not relevant:
            continue
        found = {c.url for c in retriever.search(query, top_k=k, **search_kwargs).candidates}
        values[query] = len(found & relevant) / len(relevant)
    return values


def demo():
    from implementations.candidate_retrieval_010 import CanonicalDocument
    documents = [
        CanonicalDocument("https://lab.test/301", "Nginx 301 redirect configuration", "Permanent redirect"),
        CanonicalDocument("https://lab.test/302", "Temporary HTTP 302 redirect tutorial"),
        CanonicalDocument("https://lab.test/pharmacy", "Collect prescription medicine for another person"),
        CanonicalDocument("https://lab.test/alpha-1", "ALPHA-1 login guide"),
        CanonicalDocument("https://lab.test/alpha-11", "ALPHA-11 login guide"),
    ]
    index = CandidateIndex(documents)
    planner = QueryPlanner((RewriteRule("RW-1", "permanent move", "301 redirect", "curated:demo-v1"),))
    hybrid = HybridCandidateRetriever(index, planner=planner)
    for query in ("nginx permanent move configuration", "ALPHA-1 login", "temporary not permanent redirect"):
        r = hybrid.search(query, block_negated_terms=True)
        print(query, "->", [c.url for c in r.candidates], "excluded", [c.url for c in r.excluded])


if __name__ == "__main__":
    demo()
