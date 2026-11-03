"""Research 007: stateful, auditable indexing-to-link-graph experiment.

NOT Google code, a Google canonical predictor, or a production crawler.
Inputs are externally observed HTML snapshots; no HTTP fetching or JS execution.
Canonical rules, clustering thresholds and link projection are research choices.
Events represent differences between local observations, not Google's index state.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from implementations.fingerprinting_006 import Snapshot, Fingerprint, fingerprint, cluster, compare_versions
from implementations.link_graph_004 import Link, compute_pagerank


@dataclass(frozen=True)
class ObservedPage:
    url: str
    html: str = ""
    rendered_html: str | None = None
    status: int = 200
    redirect_to: str | None = None
    canonical_to: str | None = None
    language: str = "en"
    in_sitemap: bool = False


@dataclass(frozen=True)
class Batch:
    observed_at: str
    pages: tuple[ObservedPage, ...]
    links: tuple[Link, ...] | None = None


@dataclass(frozen=True)
class Change:
    kind: str
    subject: str
    before: str | None
    after: str | None


@dataclass(frozen=True)
class IndexState:
    observed_at: str
    crawled_at: dict[str, str]
    fingerprints: dict[str, Fingerprint]
    clusters: tuple[tuple[str, ...], ...]
    aliases: dict[str, str]
    graph_nodes: tuple[str, ...]
    graph_edges: tuple[Link, ...]
    page_rank: dict[str, float]
    discarded_edges: int
    events: tuple[Change, ...]
    warnings: tuple[str, ...]
    projection: str


def _timestamp(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("observed_at must be ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("observed_at needs an explicit timezone")
    return parsed


def _select_aliases(pages: dict[str, ObservedPage], groups: tuple[tuple[str, ...], ...]):
    alias: dict[str, str] = {}
    warnings: list[str] = []
    for group in groups:
        members = [pages[url] for url in group]
        votes = {url: sum(p.canonical_to == url for p in members) for url in group}
        winner = min(members, key=lambda p: (
            -votes[p.url], -int(p.canonical_to == p.url),
            -int(p.in_sitemap), -int(p.url.startswith("https://")), p.url
        )).url
        for p in members:
            alias[p.url] = winner
            if p.canonical_to and p.canonical_to not in group:
                warnings.append(
                    f"nonmatching/unknown canonical hint ignored: {p.url} -> {p.canonical_to}"
                )

    for p in sorted(pages.values(), key=lambda p: p.url):
        if p.status not in (301, 308):
            continue
        chain = [p.url]
        current = p
        while current.status in (301, 308):
            dest = current.redirect_to
            if not dest or dest not in pages:
                warnings.append(f"unresolved permanent redirect: {' -> '.join(chain)}")
                break
            if dest in chain:
                warnings.append(f"redirect cycle: {' -> '.join(chain + [dest])}")
                break
            chain.append(dest)
            current = pages[dest]
        else:
            if current.status == 200 and current.url in alias:
                alias[p.url] = alias[current.url]
            else:
                warnings.append(
                    f"permanent redirect ends at HTTP {current.status}: {' -> '.join(chain)}"
                )
    for p in pages.values():
        if p.status in (302, 303, 307):
            warnings.append(f"temporary redirect retained without canonical alias: {p.url}")
    return alias, warnings


def _project(pages: dict[str, ObservedPage], links: tuple[Link, ...],
             alias: dict[str, str], policy: str):
    if policy not in ("incoming_only", "both_endpoints"):
        raise ValueError("unsupported graph projection")
    nodes = tuple(sorted({alias[p.url] for p in pages.values() if p.status == 200}))
    if not nodes:
        return nodes, (), len(links)
    edges: dict[tuple[str, str], Link] = {}
    dropped = 0
    for e in links:
        if e.source not in pages or e.target not in pages:
            dropped += 1
            continue
        if pages[e.source].status != 200:
            dropped += 1
            continue
        src = alias.get(e.source, e.source)
        if policy == "incoming_only" and e.source != src:
            dropped += 1
            continue
        dst = alias.get(e.target)
        if dst not in nodes or src not in nodes:
            dropped += 1
            continue
        edges.setdefault((src, dst), Link(src, dst, e.weight, e.anchor, e.rel))
    return nodes, tuple(edges[k] for k in sorted(edges)), dropped


def _events(previous: IndexState | None, current: dict[str, Fingerprint],
            aliases: dict[str, str], groups: tuple[tuple[str, ...], ...],
            changed_urls: set[str]) -> tuple[Change, ...]:
    if previous is None:
        return (Change("initial_observation", "*", None, "new local corpus"),)
    events: list[Change] = []
    for url in sorted(changed_urls):
        before = previous.fingerprints.get(url)
        after = current[url]
        if before is None:
            events.append(Change("url_discovered", url, None, str(after.status)))
        else:
            version = compare_versions(before, after)
            if version != "unchanged_primary_content":
                events.append(Change(version, url, str(before.status), str(after.status)))
    for url in sorted(set(previous.aliases) | set(aliases)):
        a, b = previous.aliases.get(url), aliases.get(url)
        if a != b:
            events.append(Change("canonical_alias_changed", url, a, b))
    previous_groups = {
        url: set(group) for group in previous.clusters for url in group
    }
    new_groups = {url: set(group) for group in groups for url in group}
    for url in sorted(set(previous_groups) & set(new_groups)):
        old, new = previous_groups[url], new_groups[url]
        if old != new:
            events.append(Change(
                "cluster_membership_changed", url,
                ",".join(sorted(old)), ",".join(sorted(new))
            ))
    return tuple(events)


class IndexingExperiment:
    """An observation ledger and deterministic pipeline, no automatic recrawl."""

    def __init__(self, *, projection: str = "incoming_only",
                 max_hamming: int = 3, min_jaccard: float = 0.75):
        if projection not in ("incoming_only", "both_endpoints"):
            raise ValueError("unsupported graph projection")
        if not (0 <= max_hamming <= 64 and 0 <= min_jaccard <= 1):
            raise ValueError("invalid similarity thresholds")
        self.projection = projection
        self.max_hamming = max_hamming
        self.min_jaccard = min_jaccard
        self.pages: dict[str, ObservedPage] = {}
        self.crawled_at: dict[str, str] = {}
        self.links: tuple[Link, ...] = ()
        self.state: IndexState | None = None

    def ingest(self, batch: Batch) -> IndexState:
        new_ts = _timestamp(batch.observed_at)
        if self.state and new_ts <= _timestamp(self.state.observed_at):
            raise ValueError("batches must be strictly increasing by timestamp")
        if len({p.url for p in batch.pages}) != len(batch.pages):
            raise ValueError("duplicate URL within observation batch")
        if any(not p.url for p in batch.pages):
            raise ValueError("empty URL")

        pages = dict(self.pages)
        crawled = dict(self.crawled_at)
        for p in batch.pages:
            pages[p.url] = p
            crawled[p.url] = batch.observed_at
        links = self.links if batch.links is None else batch.links
        fps = {
            url: fingerprint(Snapshot(
                url, p.html, p.rendered_html, p.language, p.status, crawled[url]
            )) for url, p in sorted(pages.items())
        }
        duplicates = cluster(
            (f for f in fps.values() if f.status == 200),
            max_hamming=self.max_hamming,
            min_jaccard=self.min_jaccard
        )
        alias, warnings = _select_aliases(pages, duplicates.groups)
        nodes, edges, dropped = _project(pages, links, alias, self.projection)
        rank = compute_pagerank(nodes, edges).scores if nodes else {}
        current_urls = {p.url for p in batch.pages}
        stale = [url for url in pages if url not in current_urls]
        if stale:
            warnings.append(
                f"{len(stale)} URL(s) retained from earlier observations (not recrawled in this batch)"
            )
        if dropped:
            warnings.append(f"{dropped} edge(s) outside the closed-corpus rank graph")
        events = _events(self.state, fps, alias, duplicates.groups, current_urls)
        state = IndexState(
            batch.observed_at, crawled, fps, duplicates.groups, alias,
            nodes, edges, rank, dropped, events,
            tuple(sorted(set(warnings))), self.projection
        )
        self.pages, self.crawled_at, self.links, self.state = pages, crawled, links, state
        return state


def demo() -> None:
    a, b, old, donor = (
        "https://demo.test/a", "https://demo.test/b",
        "http://demo.test/old", "https://demo.test/donor"
    )
    body = (
        "A long example document about indexing, similarity, "
        "canonicalization and web pages with content"
    )
    html = lambda t: f"<html><body><main>{t}</main></body></html>"
    lab = IndexingExperiment()
    first = lab.ingest(Batch("2026-11-01T10:00:00+00:00", (
        ObservedPage(a, html(body), canonical_to=a, in_sitemap=True),
        ObservedPage(b, html(body), canonical_to=a),
        ObservedPage(old, status=301, redirect_to=a),
        ObservedPage(donor, html("Independent document on science and engineering")),
    ), (Link(donor, old), Link(donor, b))))
    second = lab.ingest(Batch("2026-11-02T10:00:00+00:00", (
        ObservedPage(
            b, html("Completely unrelated article about oceanic navigation and sailing expeditions"),
            canonical_to=b
        ),
    )))
    for s in (first, second):
        print(s.observed_at, "clusters=", s.clusters, "aliases=", s.aliases)
        print(
            "PageRank:", s.page_rank,
            "events:", [e.kind + ":" + e.subject for e in s.events]
        )


if __name__ == "__main__":
    demo()
