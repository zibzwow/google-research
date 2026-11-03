"""Research 005: SYNTHETIC canonical identity and link-graph projection.

This code illustrates alternative internal representations consistent with some
public Google Search behavior. It is NOT Google's deduplication, canonical
selection, redirect processing, or link-credit formula.

Important: 301/308 are modelled as strong address aliases; 302/307 are NOT.
HTML rel=canonical is treated as a hint and coalesces only near-duplicate 200s.
Similarity threshold, shingle size, preference ordering and graph projection
policy are arbitrary experimental choices; NOT discovered Google coefficients.
"""
from __future__ import annotations

from dataclasses import dataclass
import re
from collections import Counter
from itertools import combinations
from typing import Iterable
from implementations.link_graph_004 import Link, GraphRank, compute_pagerank


@dataclass(frozen=True)
class Page:
    url: str
    body: str = ""
    status: int = 200
    redirect_to: str | None = None
    canonical_to: str | None = None
    language: str = "en"
    in_sitemap: bool = False


@dataclass(frozen=True)
class CanonicalDecision:
    aliases: dict[str, str]
    duplicate_groups: tuple[tuple[str, ...], ...]
    redirects: dict[str, str]
    warnings: tuple[str, ...]


@dataclass(frozen=True)
class Projection:
    nodes: tuple[str, ...]
    edges: tuple[Link, ...]
    dropped_outgoing: int
    policy: str


def _shingles(body: str, width: int = 3) -> set[tuple[str, ...]]:
    tokens = re.findall(r"\w+", body.casefold(), flags=re.UNICODE)
    if len(tokens) < width:
        return {tuple(tokens)} if tokens else set()
    return {tuple(tokens[i:i + width]) for i in range(len(tokens) - width + 1)}


def jaccard(a: str, b: str) -> float:
    x, y = _shingles(a), _shingles(b)
    return len(x & y) / len(x | y) if x or y else 0.0


def resolve_identity(pages: Iterable[Page], *, similarity_threshold: float = 0.82) -> CanonicalDecision:
    """Select representatives with a deliberately simple and documented policy.

    Canonical candidate rules, for *this* hypothesis only:
    - cluster similar primary content of 200 responses in same language;
    - select member with most in-cluster rel=canonical endorsements;
      then self-canonical; then sitemap; then HTTPS; then lexical URL;
    - redirect 301/308 source to its final reachable 200 target;
    - do not infer a redirect alias from 302/307.
    """
    if not (0 <= similarity_threshold <= 1):
        raise ValueError("similarity_threshold must be in [0, 1]")
    docs = list(pages)
    if not docs or any(not p.url for p in docs):
        raise ValueError("nonempty pages with nonempty URLs required")
    by_url = {p.url: p for p in docs}
    if len(by_url) != len(docs):
        raise ValueError("duplicate page URLs")
    warnings: list[str] = []
    available = [p for p in docs if p.status == 200]
    parent = {p.url: p.url for p in available}

    def root(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        a, b = root(a), root(b)
        if a != b:
            parent[max(a, b)] = min(a, b)

    for a, b in combinations(available, 2):
        if a.language == b.language and jaccard(a.body, b.body) >= similarity_threshold:
            union(a.url, b.url)
    buckets: dict[str, list[Page]] = {}
    for p in available:
        buckets.setdefault(root(p.url), []).append(p)

    aliases: dict[str, str] = {}
    groups: list[tuple[str, ...]] = []
    for members in buckets.values():
        group_urls = {p.url for p in members}
        endorsements = Counter(p.canonical_to for p in members if p.canonical_to in group_urls)
        for p in members:
            if p.canonical_to and p.canonical_to not in group_urls:
                warnings.append(f"canonical hint not used as alias (different content or unknown target): {p.url} -> {p.canonical_to}")
        def preference(p: Page) -> tuple[int, int, int, int]:
            return (endorsements[p.url], int(p.canonical_to == p.url),
                    int(p.in_sitemap), int(p.url.startswith('https://')))
        preferred = sorted(members, key=lambda p: (
            -preference(p)[0], -preference(p)[1], -preference(p)[2],
            -preference(p)[3], p.url))[0]
        for p in members:
            aliases[p.url] = preferred.url
        groups.append(tuple(sorted(group_urls)))

    redirects: dict[str, str] = {}
    for p in docs:
        if p.status not in (301, 308):
            continue
        path = [p.url]
        cursor = p
        while cursor.status in (301, 308):
            if not cursor.redirect_to or cursor.redirect_to not in by_url:
                warnings.append(f"incomplete permanent redirect chain: {' -> '.join(path)}")
                break
            nxt = cursor.redirect_to
            if nxt in path:
                warnings.append(f"redirect cycle: {' -> '.join(path + [nxt])}")
                break
            path.append(nxt)
            cursor = by_url[nxt]
        else:
            if cursor.status == 200:
                target = aliases[cursor.url]
                aliases[p.url] = target
                redirects[p.url] = target
            else:
                warnings.append(f"permanent redirect reaches non-200 URL ({cursor.status}): {' -> '.join(path)}")

    for p in docs:
        if p.status in (302, 303, 307):
            warnings.append(f"temporary redirect retained as separate URL identity: {p.url} -> {p.redirect_to}")
    return CanonicalDecision(aliases, tuple(sorted(groups)), redirects,
                             tuple(sorted(set(warnings))))


def project_link_graph(pages: Iterable[Page], links: Iterable[Link],
                       decision: CanonicalDecision, *, policy: str = "incoming_only") -> Projection:
    """Make graph alternatives explicit, without asserting Google behavior.

    `incoming_only`: inbound links to aliases target representative, while
        links originating from nonrepresentative 200s are not incorporated.
    `both_endpoints`: both source and target of links on duplicate 200s
        are mapped to representative; this is a competing research hypothesis.
    HTTP redirect source has no crawlable content in either scenario, so
        outgoing edges *from* 301/308 documents are ignored in both modes.
    Multiple original edges between identical representatives are deduplicated.
    """
    if policy not in ("incoming_only", "both_endpoints"):
        raise ValueError("policy must be incoming_only or both_endpoints")
    documents = list(pages)
    lookup = {p.url: p for p in documents}
    if len(lookup) != len(documents):
        raise ValueError("duplicate page URL")
    nodes = tuple(sorted({decision.aliases.get(url, url) for url in lookup}))
    kept: dict[tuple[str, str], Link] = {}
    dropped = 0
    for e in links:
        if e.source not in lookup or e.target not in lookup:
            raise ValueError("link points outside observed pages")
        src_doc = lookup[e.source]
        if src_doc.status != 200:
            dropped += 1
            continue
        src = decision.aliases.get(e.source, e.source)
        if policy == "incoming_only" and src != e.source:
            dropped += 1
            continue
        dst = decision.aliases.get(e.target, e.target)
        kept.setdefault((src, dst), Link(src, dst, e.weight, e.anchor, e.rel))
    return Projection(nodes, tuple(kept[k] for k in sorted(kept)), dropped, policy)


def rank_projection(p: Projection) -> GraphRank:
    return compute_pagerank(p.nodes, p.edges, mode="classic")


def demo() -> None:
    text = "how canonical url selection combines duplicate documents and ranks pages in a search engine"
    pages = [
        Page("https://research.test/main", text, canonical_to="https://research.test/main", in_sitemap=True),
        Page("https://research.test/copy", text, canonical_to="https://research.test/main"),
        Page("http://research.test/old", status=301, redirect_to="https://research.test/main"),
        Page("https://research.test/temp", status=302, redirect_to="https://research.test/main"),
        Page("https://donor-a.test/", "unique research citation about methods and science"),
        Page("https://donor-b.test/", "independent articles about web discovery history"),
        Page("https://research.test/reference", "external source of additional context for the document"),
    ]
    links = [
        Link("https://donor-a.test/", "http://research.test/old"),
        Link("https://donor-b.test/", "https://research.test/copy"),
        Link("https://donor-b.test/", "https://research.test/temp"),
        Link("https://research.test/copy", "https://research.test/reference"),
        Link("https://research.test/main", "https://donor-a.test/"),
        Link("https://research.test/reference", "https://donor-b.test/"),
    ]
    d = resolve_identity(pages)
    print("RESEARCH 005: synthetic canonical + link graph experiment; NOT a Google calculation")
    print("Representative assignments:")
    for original, representative in sorted(d.aliases.items()):
        if original != representative:
            print(f"  {original} -> {representative}")
    for policy in ("incoming_only", "both_endpoints"):
        projected = project_link_graph(pages, links, d, policy=policy)
        ranks = rank_projection(projected).scores
        print(f"{policy}: {len(projected.nodes)} nodes; {len(projected.edges)} links; "
              f"dropped_outgoing={projected.dropped_outgoing}; main PR={ranks['https://research.test/main']:.6f}")
    print("Temporary 302 remains a distinct unresolved URL, not automatically a canonical alias")


if __name__ == "__main__":
    demo()
