"""Research 008 — deterministic, offline crawl/render/index freshness laboratory.

This does not crawl the network, execute JavaScript, or reconstruct Google's
undisclosed scheduling coefficients. All HTTP responses and rendered output
come from user-supplied fixtures. A tick is an abstract clock step, not a day.

Documented behaviors motivating the design:
- Crawling, rendering and indexing are distinct phases (Google Search Central).
- Crawl budget reflects host capacity and demand; exact functions unknown.
- 200 responses are queued for rendering unless excluded by an index directive.
- 304 may reuse previously fetched content; server 429/503 can slow crawling.
- robots.txt disallow prevents fetching but does not necessarily remove an URL.

The downstream Research 007 model is recomputed over the latest *processed*
observations. This is a deliberately small closed corpus, not Google's index.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from hashlib import sha256
from collections import Counter

from implementations.indexing_pipeline_007 import (
    Batch, IndexingExperiment, IndexState, ObservedPage,
)
from implementations.link_graph_004 import Link

EPOCH = datetime(2026, 11, 3, tzinfo=timezone.utc)


def is_web_url(url: str) -> bool:
    parsed = urlsplit(url)
    return parsed.scheme in ('http', 'https') and bool(parsed.netloc)


class _HTMLSignals(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links: set[str] = set()
        self.noindex = False
        self._base = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and attrs.get('href'):
            self.links.add(attrs['href'])
        if tag == 'meta' and (attrs.get('name') or '').lower() in ('robots', 'googlebot'):
            commands = (attrs.get('content') or '').lower().replace(';', ',').split(',')
            self.noindex |= any(x.strip() in ('noindex', 'none') for x in commands)


def html_signals(source: str, url: str) -> tuple[bool, tuple[str, ...]]:
    p = _HTMLSignals()
    p.feed(source)
    links = tuple(sorted({resolved for raw in p.links
                          if is_web_url(resolved := urljoin(url, raw))}))
    return p.noindex, links


@dataclass(frozen=True)
class ResponseFixture:
    url: str
    status: int = 200
    html: str = ''
    rendered_html: str | None = None
    redirect_to: str | None = None
    canonical_to: str | None = None
    language: str = 'en'
    sitemap: bool = False
    robots_allowed: bool = True
    header_noindex: bool = False

    def __post_init__(self):
        if not is_web_url(self.url):
            raise ValueError('Fixture URL must be absolute HTTP(S)')
        if not 100 <= self.status <= 599:
            raise ValueError('Invalid HTTP status')
        if self.status in (301, 302, 303, 307, 308) and not self.redirect_to:
            raise ValueError('Redirect response requires a destination')


@dataclass
class Candidate:
    url: str
    discovered_tick: int
    demand: float
    source: str
    next_due: int
    last_fetched_tick: int | None = None
    fetches: int = 0
    changes: int = 0
    last_body_sha: str | None = None


@dataclass(frozen=True)
class RenderTask:
    url: str
    ready_tick: int
    generation: int
    response: ResponseFixture


@dataclass(frozen=True)
class IndexRecord:
    url: str
    fetched_tick: int
    processed_tick: int
    response: ResponseFixture
    indexable: bool
    processed_html: str | None
    reason: str


@dataclass(frozen=True)
class TickReport:
    tick: int
    fetched: tuple[str, ...]
    rendered: tuple[str, ...]
    index_updates: tuple[str, ...]
    robots_blocked: tuple[str, ...]
    not_modified: tuple[str, ...]
    events: tuple[str, ...]
    index_version: int
    visible_urls: tuple[str, ...]
    queued_render: int
    warnings: tuple[str, ...]


class CrawlRenderExperiment:
    """Discrete simulation. Advance with step(tick) on strictly increasing ticks.

    The experiment never makes a network request. No queued work executes
    without an explicit step call. Scheduling weights and budgets are invented.
    """

    def __init__(self, *, fetch_budget: int = 4, host_capacity: int = 2,
                 render_capacity: int = 2, render_delay: int = 1,
                 base_recrawl: int = 3, projection: str = 'incoming_only'):
        if any(not isinstance(v, int) or isinstance(v, bool) or v < 1
               for v in (fetch_budget, host_capacity, render_capacity, render_delay, base_recrawl)):
            raise ValueError('All budgets/delays/intervals must be positive integers')
        if projection not in ('incoming_only', 'both_endpoints'):
            raise ValueError('Invalid downstream graph projection')
        self.fetch_budget = fetch_budget
        self.host_capacity = host_capacity
        self.render_capacity = render_capacity
        self.render_delay = render_delay
        self.base_recrawl = base_recrawl
        self.projection = projection
        self.fixtures: dict[str, ResponseFixture] = {}
        self.known: dict[str, Candidate] = {}
        self.pending: list[RenderTask] = []
        self.generation: dict[str, int] = {}
        self.cached_200: set[str] = set()
        self.processed: dict[str, IndexRecord] = {}
        self.last_tick = -1
        self.index_version = 0
        self.index_state: IndexState | None = None
        self.history: list[TickReport] = []

    def set_fixture(self, fixture: ResponseFixture):
        self.fixtures[fixture.url] = fixture

    def discover(self, url: str, *, tick: int = 0, demand: float = 1.0, source: str = 'link') -> bool:
        if not is_web_url(url):
            raise ValueError('Discovered URLs must be absolute HTTP(S)')
        if not isinstance(tick, int) or tick < 0:
            raise ValueError('tick must be nonnegative integer')
        if not 0 < demand <= 100:
            raise ValueError('demand must be in (0,100]')
        if url in self.known:
            self.known[url].demand = max(demand, self.known[url].demand)
            return False
        self.known[url] = Candidate(url, tick, demand, source, tick)
        return True

    def _publish(self, tick: int):
        pages = []
        links = []
        for url, rec in sorted(self.processed.items()):
            if not rec.indexable:
                continue
            resp = rec.response
            absolute_redirect = (urljoin(url, resp.redirect_to)
                                 if resp.redirect_to is not None else None)
            pages.append(ObservedPage(url, rec.processed_html or '',
                                      status=resp.status, redirect_to=absolute_redirect,
                                      canonical_to=resp.canonical_to, language=resp.language,
                                      in_sitemap=resp.sitemap))
            if resp.status == 200 and rec.processed_html:
                _, targets = html_signals(rec.processed_html, url)
                links.extend(Link(url, target) for target in targets if target in self.processed
                             and self.processed[target].indexable)
        if pages:
            iso = (EPOCH + timedelta(minutes=tick)).isoformat()
            exp = IndexingExperiment(projection=self.projection)
            self.index_state = exp.ingest(Batch(iso, tuple(pages), tuple(links)))
        else:
            self.index_state = None
        self.index_version += 1

    def step(self, tick: int) -> TickReport:
        if not isinstance(tick, int) or tick < 0 or tick <= self.last_tick:
            raise ValueError('Ticks must be nonnegative and strictly increasing')
        events: list[str] = []
        fetched: list[str] = []
        rendered: list[str] = []
        updates: list[str] = []
        blocked: list[str] = []
        not_modified: list[str] = []
        warnings: list[str] = []
        must_publish = False

        # Independent render budget. Old generations never overwrite a newer fetch.
        ready = sorted((t for t in self.pending if t.ready_tick <= tick),
                       key=lambda task: (task.ready_tick, task.url, task.generation))
        for task in ready[:self.render_capacity]:
            self.pending.remove(task)
            if task.generation != self.generation.get(task.url):
                events.append(f'stale_render_discarded:{task.url}')
                continue
            rendered.append(task.url)
            resp = task.response
            source = resp.rendered_html if resp.rendered_html is not None else resp.html
            html_noindex, links = html_signals(source, task.url)
            if resp.header_noindex or html_noindex:
                self.processed[task.url] = IndexRecord(task.url, self.known[task.url].last_fetched_tick,
                                                      tick, resp, False, None, 'noindex_after_render')
                events.append(f'noindex:{task.url}')
            else:
                self.processed[task.url] = IndexRecord(task.url, self.known[task.url].last_fetched_tick,
                                                      tick, resp, True, source, 'render_completed')
                for target in links:
                    self.discover(target, tick=tick + 1, source='rendered_link')
                events.append(f'indexed_rendered:{task.url}')
            updates.append(task.url)
            must_publish = True

        due = sorted((r for r in self.known.values() if r.next_due <= tick and
                      r.discovered_tick <= tick),
                     key=lambda r: (-r.demand, r.next_due, r.url))
        hosts: Counter[str] = Counter()
        for candidate in due:
            if len(fetched) >= self.fetch_budget:
                break
            url = candidate.url
            host = urlsplit(url).hostname or ''
            if hosts[host] >= self.host_capacity:
                continue
            resp = self.fixtures.get(url)
            if resp is None:
                candidate.next_due = tick + self.base_recrawl
                warnings.append(f'no_fixture:{url}')
                continue
            if not resp.robots_allowed:
                candidate.next_due = tick + self.base_recrawl
                blocked.append(url)
                events.append(f'robots_disallowed:{url}')
                continue
            hosts[host] += 1
            fetched.append(url)
            candidate.fetches += 1
            candidate.last_fetched_tick = tick
            # A 304 or transient server error does not supersede unfinished
            # processing of the last successful response.
            if resp.status == 304:
                candidate.next_due = tick + self.base_recrawl
                if url in self.cached_200:
                    not_modified.append(url)
                    events.append(f'304_reuse_cached:{url}')
                else:
                    warnings.append(f'304_without_cached_200:{url}')
                continue

            if resp.status in (429, 500, 502, 503, 504):
                candidate.next_due = tick + self.base_recrawl * 2
                events.append(f'transient_error:{resp.status}:{url}')
                continue  # keep prior processed index view (a provisional retention policy)

            self.generation[url] = self.generation.get(url, 0) + 1
            candidate.next_due = tick + max(1, self.base_recrawl - min(2, candidate.changes))
            if resp.status == 200:
                content_sha = sha256(resp.html.encode('utf-8')).hexdigest()
                if candidate.last_body_sha is not None and candidate.last_body_sha != content_sha:
                    candidate.changes += 1
                candidate.last_body_sha = content_sha
                self.cached_200.add(url)
                header_noindex, source_links = html_signals(resp.html, url)
                for target in source_links:
                    self.discover(target, tick=tick + 1, source='raw_html_link')
                if resp.header_noindex or header_noindex:
                    self.processed[url] = IndexRecord(url, tick, tick, resp, False, None,
                                                       'noindex_before_render')
                    updates.append(url)
                    events.append(f'noindex_before_render:{url}')
                    must_publish = True
                else:
                    self.pending.append(RenderTask(url, tick + self.render_delay,
                                                   self.generation[url], resp))
                    events.append(f'enqueue_render:{url}')
            else:
                if resp.status in (301, 302, 303, 307, 308) and resp.redirect_to:
                    dest = urljoin(url, resp.redirect_to)
                    if is_web_url(dest):
                        self.discover(dest, tick=tick + 1, source='redirect')
                if resp.status in (301, 302, 303, 307, 308):
                    self.processed[url] = IndexRecord(url, tick, tick, resp, True,
                                                       None, 'redirect_response')
                else:
                    self.processed[url] = IndexRecord(url, tick, tick, resp, False,
                                                       None, 'nonindexable_response')
                updates.append(url)
                events.append(f'processed_status_{resp.status}:{url}')
                must_publish = True

        if must_publish:
            self._publish(tick)
        self.last_tick = tick
        report = TickReport(tick, tuple(fetched), tuple(rendered), tuple(updates),
                            tuple(blocked), tuple(not_modified), tuple(events),
                            self.index_version,
                            tuple(sorted(self.index_state.graph_nodes)) if self.index_state else (),
                            len(self.pending), tuple(warnings))
        self.history.append(report)
        return report


def demo():
    e = CrawlRenderExperiment(fetch_budget=2, host_capacity=2, render_capacity=1)
    root, article = 'https://example.test/', 'https://example.test/article'
    e.set_fixture(ResponseFixture(root, html='<main>Index page linking to an article</main><a href="/article">Read</a>'))
    e.set_fixture(ResponseFixture(article, html='<main>Shell</main>',
                                  rendered_html='<main>Useful rendered article text</main>'))
    e.discover(root, source='sitemap')
    for t in range(5):
        r = e.step(t)
        print('tick', t, 'fetch', r.fetched, 'render', r.rendered,
              'index', r.index_updates, 'visible', r.visible_urls)


if __name__ == '__main__':
    demo()
