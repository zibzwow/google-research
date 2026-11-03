"""Research 010 — lexical candidate retrieval for a synthetic canonical document index.

NOT Google's current inverted index, candidate generator, BM25 parameters, or SERP.
This is a deterministic, inspectable engineering baseline, not a ranking model.

Historical Google Search used inverted postings (Brin & Page, 1998). Current
Google describes matching pages in an index and semantic/query systems, but
its live candidate generation topology is not public. BM25 is a public IR
model from Robertson and colleagues; its presence here makes no claim that
Google uses this exact formula or weights in 2026.

This implementation requires no network or third-party dependencies.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import math
import re
import unicodedata
from typing import Iterable, Mapping, TYPE_CHECKING

if TYPE_CHECKING:
    from implementations.indexing_pipeline_007 import IndexState

WORD_RE = re.compile(r"\w+", re.UNICODE)
FIELDS = ("title", "body", "anchor")
DEFAULT_WEIGHTS = {"title": 2.0, "body": 1.0, "anchor": 0.5}


def tokenize(value: str) -> tuple[str, ...]:
    """Unicode NFKC + casefold, simple word segmentation (NOT Google NLP)."""
    if not isinstance(value, str):
        raise TypeError("expected text string")
    return tuple(WORD_RE.findall(unicodedata.normalize("NFKC", value).casefold()))


@dataclass(frozen=True)
class CanonicalDocument:
    url: str
    body: str
    title: str = ""
    anchors: tuple[str, ...] = ()
    language: str = "und"
    pagerank_proxy: float | None = None  # exposed only; never used in retrieval score


@dataclass(frozen=True)
class Posting:
    url: str
    field: str
    positions: tuple[int, ...]


@dataclass(frozen=True)
class TermContribution:
    term: str
    field: str
    frequency: int
    document_frequency: int
    idf: float
    value: float


@dataclass(frozen=True)
class Candidate:
    url: str
    score: float
    matched_terms: tuple[str, ...]
    contributions: tuple[TermContribution, ...]
    language: str
    pagerank_proxy: float | None
    phrase_match: bool


@dataclass(frozen=True)
class Retrieval:
    query: str
    terms: tuple[str, ...]
    mode: str
    total_documents: int
    total_candidates: int
    results: tuple[Candidate, ...]
    diagnostics: tuple[str, ...]


class CandidateIndex:
    """Closed-corpus positional inverted index with transparent BM25 proxy.

    OR: union of term posting sets. AND: intersection. Phrase mode: require
    consecutive query tokens within ONE field / ONE inbound anchor segment.
    Sorting is deterministic: decreasing proxy score then canonical URL.
    """

    def __init__(self, documents: Iterable[CanonicalDocument] = (), *,
                 k1: float = 1.2, b: float = 0.75,
                 field_weights: Mapping[str, float] | None = None):
        if not math.isfinite(k1) or k1 <= 0:
            raise ValueError("k1 must be positive and finite")
        if not math.isfinite(b) or not 0 <= b <= 1:
            raise ValueError("b must be in [0,1]")
        weights = dict(DEFAULT_WEIGHTS if field_weights is None else field_weights)
        if set(weights) != set(FIELDS) or any(not math.isfinite(v) or v < 0 for v in weights.values()):
            raise ValueError("weights must provide nonnegative finite title, body, anchor")
        self.k1, self.b, self.field_weights = k1, b, weights
        self.replace_documents(documents)

    def replace_documents(self, documents: Iterable[CanonicalDocument]) -> None:
        """Atomic, complete rebuild; old postings cannot survive a recrawl."""
        docs = list(documents)
        if any(not isinstance(doc, CanonicalDocument) for doc in docs):
            raise TypeError("expected CanonicalDocument objects")
        if any(not d.url or not isinstance(d.body, str) or not isinstance(d.title, str)
               or not isinstance(d.language, str) or any(not isinstance(x, str) for x in d.anchors)
               for d in docs):
            raise ValueError("invalid document metadata")
        if len({d.url for d in docs}) != len(docs):
            raise ValueError("duplicate canonical URL in index")
        if any(d.pagerank_proxy is not None and
               (not isinstance(d.pagerank_proxy, (float, int)) or
                not math.isfinite(d.pagerank_proxy) or d.pagerank_proxy < 0)
               for d in docs):
            raise ValueError("pagerank_proxy must be nonnegative finite or None")

        by_url = {d.url: d for d in docs}
        postings: dict[str, dict[str, dict[str, tuple[int, ...]]]] = defaultdict(dict)
        lengths: dict[str, dict[str, int]] = {}
        tokens_by_url: dict[str, dict[str, tuple[str, ...]]] = {}
        anchors_by_url: dict[str, tuple[tuple[str, ...], ...]] = {}
        for d in sorted(docs, key=lambda x: x.url):
            field_tokens = {"title": tokenize(d.title), "body": tokenize(d.body)}
            anchor_segments = tuple(tokenize(x) for x in d.anchors if tokenize(x))
            # Gaps prohibit fabricated phrase matches across anchor boundaries.
            positions: dict[str, dict[str, list[int]]] = {f: defaultdict(list) for f in FIELDS}
            for field in ("title", "body"):
                for i, term in enumerate(field_tokens[field]):
                    positions[field][term].append(i)
            offset = 0
            all_anchors = []
            for segment in anchor_segments:
                for i, term in enumerate(segment):
                    positions["anchor"][term].append(offset + i)
                offset += len(segment) + 10  # gap larger than typical phrase; verify per-segment regardless
                all_anchors.extend(segment)
            field_tokens["anchor"] = tuple(all_anchors)
            lengths[d.url] = {field: len(field_tokens[field]) for field in FIELDS}
            tokens_by_url[d.url] = field_tokens
            anchors_by_url[d.url] = anchor_segments
            for field in FIELDS:
                for term, pos in positions[field].items():
                    postings.setdefault(term, {}).setdefault(d.url, {})[field] = tuple(pos)
        n = len(docs)
        averages = {f: (sum(lengths[url][f] for url in lengths) / n if n else 0.0)
                    for f in FIELDS}
        # Only publish after all indexing steps and validation complete.
        self.documents = by_url
        self.postings = {t: dict(p) for t, p in postings.items()}
        self.lengths = lengths
        self.avg_lengths = averages
        self.tokens = tokens_by_url
        self.anchor_segments = anchors_by_url

    @classmethod
    def from_index_state(cls, state: IndexState, *,
                         titles: Mapping[str, str] | None = None,
                         k1: float = 1.2, b: float = 0.75) -> "CandidateIndex":
        """Use only the published canonical 200 document representations.

        Source: Research 007 local index. Title unavailable in R007 unless
        supplied by the caller; blank means unknown, never fabricated.
        Anchor source: R007 projected edges (which might omit some real links).
        """
        titles = {} if titles is None else titles
        incoming = defaultdict(list)
        for link in state.graph_edges:
            if link.anchor:
                incoming[link.target].append(link.anchor)
        documents = []
        for url in sorted(state.graph_nodes):
            fp = state.fingerprints.get(url)
            if fp is None or fp.status != 200 or not fp.text:
                continue
            if state.aliases.get(url) != url:
                continue
            documents.append(CanonicalDocument(
                url=url, body=fp.text, title=titles.get(url, ""),
                anchors=tuple(sorted(incoming[url])), language=fp.lang,
                pagerank_proxy=state.page_rank.get(url),
            ))
        return cls(documents, k1=k1, b=b)

    def _idf(self, term: str) -> float:
        n = len(self.documents)
        df = len(self.postings[term])
        return math.log1p((n - df + 0.5) / (df + 0.5))

    def _phrase(self, url: str, terms: tuple[str, ...]) -> bool:
        if not terms:
            return False
        for field in ("title", "body"):
            tokens = self.tokens[url][field]
            if any(tokens[i:i+len(terms)] == terms for i in range(len(tokens)-len(terms)+1)):
                return True
        for tokens in self.anchor_segments[url]:
            if any(tokens[i:i+len(terms)] == terms for i in range(len(tokens)-len(terms)+1)):
                return True
        return False

    def search(self, query: str, *, mode: str = "OR", top_k: int = 10,
               phrase: bool = False, language: str | None = None) -> Retrieval:
        if mode not in ("OR", "AND"):
            raise ValueError("mode must be OR or AND")
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError("top_k must be a positive integer")
        if language is not None and not isinstance(language, str):
            raise TypeError("language must be a string or None")
        terms = tuple(dict.fromkeys(tokenize(query)))
        if not terms:
            return Retrieval(query, (), mode, len(self.documents), 0, (),
                             ("No lexical query terms",))
        matched_sets = [set(self.postings.get(t, {})) for t in terms]
        matched = (set.union(*matched_sets) if mode == "OR" else set.intersection(*matched_sets))
        if language is not None:
            matched = {url for url in matched if self.documents[url].language == language}
        if phrase:
            # Phrase order must use original query tokens, not deduplicated terms.
            phrase_terms = tokenize(query)
            matched = {url for url in matched if self._phrase(url, phrase_terms)}
        results = []
        for url in sorted(matched):
            contributions = []
            for term in terms:
                postings = self.postings.get(term, {}).get(url, {})
                if not postings:
                    continue
                idf = self._idf(term)
                for field in FIELDS:
                    if not (positions := postings.get(field)):
                        continue
                    weight = self.field_weights[field]
                    tf = len(positions)
                    avg = self.avg_lengths[field]
                    norm = self.k1 * ((1 - self.b) + self.b * self.lengths[url][field] / avg) if avg else self.k1
                    score = weight * idf * (tf * (self.k1 + 1)) / (tf + norm)
                    contributions.append(TermContribution(term, field, tf, len(self.postings[term]), idf, score))
            score_total = sum(x.value for x in contributions)
            if score_total <= 0:
                continue
            results.append(Candidate(
                url, score_total, tuple(t for t in terms if url in self.postings.get(t, {})),
                tuple(contributions), self.documents[url].language,
                self.documents[url].pagerank_proxy,
                self._phrase(url, tokenize(query)),
            ))
        results.sort(key=lambda d: (-d.score, d.url))
        return Retrieval(query, terms, mode, len(self.documents), len(results),
                         tuple(results[:top_k]),
                         ("BM25-like lexical scores are a NON-GOOGLE baseline",
                          "PageRank proxy is diagnostic only; not blended",
                          "No query expansion, stemming, neural matching, or personalization",
                          "Index includes only supplied canonical document representations"))


def recall_at_k(index: CandidateIndex, judgments: Mapping[str, set[str]], *,
                k: int = 5) -> dict[str, float]:
    """Offline recall only for explicitly user-supplied relevance judgments."""
    if k < 1:
        raise ValueError("k must be positive")
    result = {}
    for query, relevant in judgments.items():
        if not relevant:
            continue  # undefined recall; do not represent as zero or perfect
        retrieved = {r.url for r in index.search(query, top_k=k).results}
        result[query] = len(retrieved & relevant) / len(relevant)
    return result


def demo() -> None:
    texts = [
        CanonicalDocument("https://demo.test/index", "Website crawl rendering queue and indexing", "Search indexing architecture"),
        CanonicalDocument("https://demo.test/pagerank", "Links and probability distribution through documents", "PageRank link analysis", anchors=("link graph",)),
        CanonicalDocument("https://demo.test/canonical", "Duplicate documents share canonical URL selections and redirect handling", "Canonical clustering"),
        CanonicalDocument("https://demo.test/unrelated", "Photosynthesis and oxygen production in plant cells", "Biology"),
    ]
    index = CandidateIndex(texts)
    for q in ("canonical redirect", "link graph", "indexing", "quantum refrigerator"):
        answer = index.search(q)
        print(f"query: {q!r}; candidates={answer.total_candidates}; NOT Google SERP")
        for result in answer.results:
            print("  ", result.url, f"lexical_proxy={result.score:.5f}",
                  "terms=" + ",".join(result.matched_terms))


if __name__ == "__main__":
    demo()
