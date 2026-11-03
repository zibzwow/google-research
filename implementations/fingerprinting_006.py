"""Research 006: document extraction, fingerprints and near-duplicate candidates.

EXPERIMENTAL model, not Google's current code. No network, no JavaScript engine.
The caller must provide already-rendered HTML if it wants rendered content.
64-bit SimHash is from published research (2007); the feature function here is
our own, and thresholds have NOT been recovered from modern Google Search.

The O(N²) complete-link clustering is a small-corpus experimental baseline,
not the large-scale index described in the 2007 paper.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from hashlib import blake2b, sha256
from html.parser import HTMLParser
import re
import unicodedata
from typing import Iterable

_SKIP = frozenset({'script', 'style', 'nav', 'header', 'footer', 'aside',
                  'template', 'svg', 'noscript', 'form'})
_TOKEN = re.compile(r'\w+', re.UNICODE)


class _BodyParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.main: list[str] = []
        self.body: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.stack.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # Void tags don't introduce text; must not keep a tag on stack.
        return

    def handle_endtag(self, tag: str) -> None:
        if tag in self.stack:
            # Tolerate imperfect HTML without letting unclosed ignored sections leak.
            i = len(self.stack) - 1 - self.stack[::-1].index(tag)
            del self.stack[i:]

    def handle_data(self, data: str) -> None:
        if any(t in _SKIP for t in self.stack):
            return
        cleaned = data.strip()
        if not cleaned:
            return
        if 'body' in self.stack:
            self.body.append(cleaned)
        if 'main' in self.stack or 'article' in self.stack:
            self.main.append(cleaned)


def normalized_text(s: str) -> str:
    s = unicodedata.normalize('NFKC', s).casefold()
    return ' '.join(_TOKEN.findall(s))


def extract_primary(html: str) -> tuple[str, str]:
    """Heuristic: text in <main>/<article> takes precedence; else <body>.

    Production Google extraction is not published. CSS visibility and shadow
    DOM aren't interpreted by this parser.
    """
    p = _BodyParser()
    p.feed(html)
    if p.main:
        return normalized_text(' '.join(p.main)), 'main_or_article'
    return normalized_text(' '.join(p.body)), 'body_fallback'


def token_shingles(text: str, k: int = 3) -> frozenset[tuple[str, ...]]:
    if k <= 0:
        raise ValueError('k must be positive')
    t = text.split()
    if len(t) < k:
        return frozenset((tuple(t),)) if t else frozenset()
    return frozenset(tuple(t[i:i + k]) for i in range(len(t) - k + 1))


def jaccard_similarity(a: frozenset, b: frozenset) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def simhash64(text: str) -> int | None:
    """Weighted-token SimHash (deterministic local choice of features)."""
    tokens = text.split()
    if not tokens:
        return None
    weights = Counter(tokens)
    weights.update(' '.join(pair) for pair in zip(tokens, tokens[1:]))
    vector = [0] * 64
    for feature, weight in sorted(weights.items()):
        bits = int.from_bytes(blake2b(feature.encode('utf-8'), digest_size=8).digest(), 'big')
        for i in range(64):
            vector[i] += weight if (bits >> i) & 1 else -weight
    return sum((1 << i) for i, score in enumerate(vector) if score > 0)


def hamming64(a: int, b: int) -> int:
    if not (0 <= a < 2**64 and 0 <= b < 2**64):
        raise ValueError('Expected 64-bit unsigned fingerprints')
    return (a ^ b).bit_count()


@dataclass(frozen=True)
class Snapshot:
    url: str
    html: str
    rendered_html: str | None = None
    lang: str = 'und'
    status: int = 200
    observed_at: str = ''


@dataclass(frozen=True)
class Fingerprint:
    url: str
    text: str
    exact_digest: str | None
    simhash: int | None
    shingles: frozenset[tuple[str, ...]]
    lang: str
    source: str
    extraction: str
    observed_at: str
    status: int


def fingerprint(s: Snapshot) -> Fingerprint:
    if not s.url:
        raise ValueError('URL is required')
    if s.status != 200:
        return Fingerprint(s.url, '', None, None, frozenset(), s.lang,
                           'not_processed', 'non_200', s.observed_at, s.status)
    raw = s.rendered_html if s.rendered_html is not None else s.html
    content, extraction = extract_primary(raw)
    digest = sha256(content.encode('utf-8')).hexdigest() if content else None
    return Fingerprint(s.url, content, digest, simhash64(content),
                       token_shingles(content), s.lang,
                       'rendered_html' if s.rendered_html is not None else 'fetched_html',
                       extraction, s.observed_at, s.status)


@dataclass(frozen=True)
class Match:
    a: str
    b: str
    kind: str
    hamming: int | None
    jaccard: float


def compare(a: Fingerprint, b: Fingerprint, *, max_hamming: int = 3,
            min_jaccard: float = 0.75, min_tokens: int = 12) -> Match | None:
    if not 0 <= max_hamming <= 64 or not 0 <= min_jaccard <= 1 or min_tokens < 1:
        raise ValueError('Invalid experimental threshold')
    if a.status != 200 or b.status != 200 or not a.text or not b.text or a.url == b.url:
        return None
    if a.exact_digest == b.exact_digest:
        return Match(a.url, b.url, 'exact_primary_content', 0, 1.0)
    # Experimental language gate: prevent weak near-matches across languages.
    if a.lang != 'und' and b.lang != 'und' and a.lang != b.lang:
        return None
    if min(len(a.text.split()), len(b.text.split())) < min_tokens:
        return None
    distance = hamming64(a.simhash, b.simhash)  # both populated
    if distance > max_hamming:
        return None
    jac = jaccard_similarity(a.shingles, b.shingles)
    if jac < min_jaccard:
        return None
    return Match(a.url, b.url, 'near_candidate', distance, jac)


@dataclass(frozen=True)
class ClusterResult:
    groups: tuple[tuple[str, ...], ...]
    matches: tuple[Match, ...]
    diagnostics: tuple[str, ...]


def cluster(documents: Iterable[Fingerprint], *, max_hamming: int = 3,
            min_jaccard: float = 0.75, min_tokens: int = 12) -> ClusterResult:
    """Complete-link joining to avoid A~B~C chaining across nonmatching A,C."""
    docs = list(documents)
    urls = [d.url for d in docs]
    if len(urls) != len(set(urls)):
        raise ValueError('One snapshot per URL per clustering run')
    matches: dict[tuple[str, str], Match] = {}
    for i, a in enumerate(docs):
        for b in docs[i+1:]:
            m = compare(a, b, max_hamming=max_hamming,
                        min_jaccard=min_jaccard, min_tokens=min_tokens)
            if m:
                matches[tuple(sorted((a.url, b.url)))] = m
    groups: list[set[str]] = [{u} for u in sorted(urls)]
    # Simple deterministic complete-link agglomeration on an unweighted graph.
    merged = True
    while merged:
        merged = False
        for i in range(len(groups)):
            if merged:
                break
            for j in range(i + 1, len(groups)):
                if all(tuple(sorted((a, b))) in matches
                       for a in groups[i] for b in groups[j]):
                    groups[i] |= groups.pop(j)
                    merged = True
                    break
    diagnostics = (
        'Experimental primary-content extraction; HTMLParser does not execute JS',
        'Near-duplicate thresholds and feature weights are not known Google parameters',
        'Complete-link pairwise comparison is O(N²); not suitable for web-scale indexing',
        'Cluster membership is not equivalent to Google-selected canonical',
    )
    return ClusterResult(tuple(sorted(tuple(sorted(g)) for g in groups)),
                         tuple(matches[k] for k in sorted(matches)), diagnostics)


def compare_versions(before: Fingerprint, after: Fingerprint) -> str:
    if before.url != after.url:
        raise ValueError('Version comparisons require the same URL')
    if before.status != after.status:
        return 'http_status_changed'
    if before.exact_digest is None or after.exact_digest is None:
        return 'content_unavailable'
    if before.exact_digest == after.exact_digest:
        return 'unchanged_primary_content'
    return 'changed_primary_content'


def demo() -> None:
    t = ('Google Search indexes documents by analyzing the primary article content '
         'and determines which canonical page should represent similar pages '
         'in a cluster for users and search experiences.')
    a = fingerprint(Snapshot('https://example.test/a', f'<html><body><nav>Menu A</nav><main>{t}</main></body></html>', lang='en'))
    b = fingerprint(Snapshot('https://example.test/b', f'<html><body><nav>Menu B</nav><main>{t}</main></body></html>', lang='en'))
    c = fingerprint(Snapshot('https://example.test/c', '<html><body><main>Unrelated documentation on astronomy and telescope lenses.</main></body></html>', lang='en'))
    result = cluster([a, b, c])
    print('Research 006: synthetic fingerprints, NOT Google internal implementation')
    for d in (a, b, c):
        print(d.url, f'digest={d.exact_digest[:12]}...' if d.exact_digest else 'no content',
              f'simhash={d.simhash:016x}' if d.simhash is not None else '-')
    print('Clusters:', result.groups)
    print('Matches:', [m.kind for m in result.matches])


if __name__ == '__main__':
    demo()
