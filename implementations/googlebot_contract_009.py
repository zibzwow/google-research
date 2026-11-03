"""Research 009: offline Googlebot-facing protocol contract (NOT Google code).

Documented behavior is separated from model choices. No real HTTP, browser,
DNS, JS execution or secret crawl scheduling. All inputs are supplied fixtures.
This adapter may feed Research 008, which remains a toy discrete scheduler.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
from urllib.parse import urlsplit, quote
import re
from typing import Iterable, Mapping

ROBOTS_LIMIT = 500 * 1024  # 500 KiB, documented
GOOGLEBOT_DOCUMENT_LIMIT = 2_000_000  # Google says '2MB'; decimal interpretation here is a model assumption
GOOGLEBOT_PDF_LIMIT = 64_000_000  # Google says '64MB'; decimal interpretation here is a model assumption


def origin(url: str) -> str:
    p = urlsplit(url)
    if p.scheme.lower() not in ('http', 'https') or not p.hostname:
        raise ValueError('Absolute http(s) URL required')
    host = p.hostname.lower()
    if ':' in host:
        host = '[' + host + ']'
    port = p.port or (443 if p.scheme.lower() == 'https' else 80)
    return f'{p.scheme.lower()}://{host}:{port}'


def encoded_path(url_or_rule: str, *, is_rule: bool = False) -> str:
    """Normalize non-ASCII and percent-encoding; keep encoded path separators.

    Deliberately not a full RFC 9309/Google escape-equivalence implementation.
    """
    p = url_or_rule if is_rule else (urlsplit(url_or_rule).path or '/') + (
        ('?' + urlsplit(url_or_rule).query) if urlsplit(url_or_rule).query else '')
    if not p.startswith('/'):
        raise ValueError('Robots paths start with /')
    # Encode UTF-8 but do not double encode percent sequences.
    out = quote(p, safe="/%!$&'()*+,;=:@?~-._")
    return re.sub(r'%[0-9a-fA-F]{2}', lambda m: m.group().upper(), out)


@dataclass(frozen=True)
class RobotRule:
    allow: bool
    path: str

    def matches(self, target: str) -> bool:
        pat = encoded_path(self.path, is_rule=True)
        end = pat.endswith('$')
        if end:
            pat = pat[:-1]
        expr = '^' + '.*'.join(re.escape(part) for part in pat.split('*')) + ('$' if end else '')
        return bool(re.match(expr, target))


@dataclass(frozen=True)
class RobotGroup:
    agents: tuple[str, ...]
    rules: tuple[RobotRule, ...]


@dataclass(frozen=True)
class RobotPolicy:
    groups: tuple[RobotGroup, ...]
    truncated: bool

    @classmethod
    def parse(cls, content: bytes | str):
        if isinstance(content, str):
            content = content.encode('utf-8')
        elif not isinstance(content, bytes):
            raise TypeError('robots.txt must be bytes or text')
        truncated = len(content) > ROBOTS_LIMIT
        content = content[:ROBOTS_LIMIT].decode('utf-8', errors='ignore').lstrip('\ufeff')
        result: list[RobotGroup] = []
        agents: list[str] = []
        rules: list[RobotRule] = []

        def flush():
            if agents:
                result.append(RobotGroup(tuple(agents), tuple(rules)))
            agents.clear(); rules.clear()

        for line in content.splitlines():
            line = line.split('#', 1)[0].strip()
            if not line:
                # A blank line separates groups; comments alone do not.
                continue
            if ':' not in line:
                continue
            key, value = (s.strip() for s in line.split(':', 1))
            key = key.lower()
            if key == 'user-agent':
                if rules:
                    flush()
                if value:
                    agents.append('*' if value == '*' else value.lower().split('/', 1)[0].rstrip('*'))
            elif key in ('allow', 'disallow') and agents and value.startswith('/'):
                rules.append(RobotRule(key == 'allow', value))
            # Sitemap and unknown directives don't split groups.
        flush()
        return cls(tuple(result), truncated)

    def decision(self, url: str, agent: str = 'googlebot') -> 'RobotsDecision':
        agent = agent.lower().split('/', 1)[0]
        matches = [(len(a), group) for group in self.groups for a in group.agents
                   if a == '*' or agent.startswith(a)]
        if not matches:
            return RobotsDecision(True, 'no_matching_user_agent', None)
        chosen = max(l for l, _ in matches if l > 0) if any(l for l, _ in matches if l > 0) else 1
        valid = [group for group in self.groups if any((len(a) == chosen and a != '*' and agent.startswith(a))
                    if chosen > 1 else a == '*' for a in group.agents)]
        target = encoded_path(url)
        applicable = [rule for group in valid for rule in group.rules if rule.matches(target)]
        if not applicable:
            return RobotsDecision(True, 'no_matching_path_rule', None)
        # Longest path wins; ties prefer the less restrictive Allow.
        rule = max(applicable, key=lambda r: (len(encoded_path(r.path, is_rule=True)), int(r.allow)))
        return RobotsDecision(rule.allow, 'rule_matched', rule.path)


@dataclass(frozen=True)
class RobotsDecision:
    allowed: bool
    reason: str
    matched_rule: str | None


@dataclass(frozen=True)
class RobotsFetch:
    status: int
    text: bytes | str = b''
    ttl_hours: float = 24.0


@dataclass
class _RobotsRecord:
    good: RobotPolicy | None = None
    expires_at: datetime | None = None
    failure_start: datetime | None = None
    absent: bool = False


class RobotsPolicyStore:
    """Time-dependent policy. Requires explicit robots fetch observations.

    12h pause, up-to-30-day fallback are documented. Exact retries and after
    30-day site-availability diagnosis are not modeled; caller supplies it.
    """
    def __init__(self):
        self._entries: dict[str, _RobotsRecord] = {}

    def observe(self, url: str, response: RobotsFetch, at: datetime) -> None:
        _check_time(at)
        o = origin(url)
        e = self._entries.setdefault(o, _RobotsRecord())
        if 200 <= response.status < 300:
            if not 0 <= response.ttl_hours < 8760:
                raise ValueError('Invalid robots cache TTL')
            e.good = RobotPolicy.parse(response.text)
            e.expires_at = at + timedelta(hours=response.ttl_hours)
            e.failure_start = None
            e.absent = False
        elif 400 <= response.status < 500 and response.status != 429:
            e.good = None
            e.expires_at = None
            e.failure_start = None
            e.absent = True
        elif response.status == 429 or 500 <= response.status < 600:
            if e.failure_start is None:
                e.failure_start = at
        else:
            raise ValueError('R009 does not model robots redirects; provide resolved terminal status')

    def decision(self, url: str, at: datetime, agent: str = 'googlebot', *, site_available=True) -> RobotsDecision:
        _check_time(at)
        e = self._entries.get(origin(url))
        if e is None:
            return RobotsDecision(False, 'robots_not_observed_fail_closed', None)
        if e.failure_start is not None:
            age = at - e.failure_start
            if age < timedelta(0):
                raise ValueError('Query precedes first observed failure')
            if age < timedelta(hours=12):
                return RobotsDecision(False, 'robots_5xx_initial_pause', None)
            if age < timedelta(days=30, hours=12):
                return e.good.decision(url, agent) if e.good else RobotsDecision(True, 'robots_5xx_no_cached_version', None)
            if not site_available:
                return RobotsDecision(False, 'robots_5xx_site_unavailable', None)
            return RobotsDecision(True, 'robots_5xx_longterm_fallback', None)
        if e.absent:
            return RobotsDecision(True, 'robots_4xx_absent', None)
        if e.expires_at is not None and at > e.expires_at:
            return RobotsDecision(False, 'robots_cache_expired_refresh_required', None)
        return e.good.decision(url, agent) if e.good else RobotsDecision(False, 'robots_unknown', None)


def _check_time(t: datetime):
    if not isinstance(t, datetime) or t.tzinfo is None or t.utcoffset() is None:
        raise ValueError('Timezone-aware datetime required')


@dataclass(frozen=True)
class HTTPResponse:
    status: int
    body: bytes = b''
    headers: Mapping[str, str] = field(default_factory=dict)
    content_type: str = 'text/html'


@dataclass(frozen=True)
class FetchRecord:
    url: str
    status: int
    effective_bytes: bytes
    truncated: bool
    validator_used: str | None
    body_reused: bool
    signals_may_refresh: bool
    header_bytes: int


class ConditionalFetchCache:
    """Fixture-driven cache. Caller controls if conditional request is attempted."""
    def __init__(self):
        self.cache: dict[str, tuple[bytes, str | None, str | None]] = {}

    def request_headers(self, url: str, *, conditional: bool) -> dict[str, str]:
        if not conditional or url not in self.cache:
            return {}
        _, etag, last_modified = self.cache[url]
        if etag:
            return {'If-None-Match': etag}
        if last_modified:
            return {'If-Modified-Since': last_modified}
        return {}

    def receive(self, url: str, response: HTTPResponse, *, request_headers: Mapping[str, str] | None = None,
                header_bytes: int = 0) -> FetchRecord:
        if not 0 <= header_bytes <= 100_000_000:
            raise ValueError('Invalid header size')
        if not isinstance(response.body, bytes):
            raise TypeError('Response bytes must be uncompressed bytes')
        req = {k.lower(): v for k, v in (request_headers or {}).items()}
        h = {k.lower(): v for k, v in response.headers.items()}
        if response.status == 304:
            if url not in self.cache:
                raise ValueError('304 cannot reuse unknown cached document')
            body = self.cache[url][0]
            return FetchRecord(url, 304, body, False,
                               'etag' if 'if-none-match' in req else 'modified_since' if 'if-modified-since' in req else None,
                               True, True, header_bytes)
        limit = GOOGLEBOT_PDF_LIMIT if 'application/pdf' in response.content_type.lower() else GOOGLEBOT_DOCUMENT_LIMIT
        allowed = max(0, limit - header_bytes)
        chunk = response.body[:allowed] if response.status == 200 else b''
        cut = response.status == 200 and len(response.body) > allowed
        if response.status == 200:
            self.cache[url] = (chunk, h.get('etag'), h.get('last-modified'))
        return FetchRecord(url, response.status, chunk, cut, None, False, False, header_bytes)


@dataclass(frozen=True)
class DeviceVariant:
    url: str
    smartphone_html: str
    desktop_html: str
    supplied_mobile_render: str | None = None
    supplied_desktop_render: str | None = None
    blocked_resources: tuple[str, ...] = ()
    requires_user_interaction: bool = False


@dataclass(frozen=True)
class RenderingContract:
    selected_html: str
    device: str
    rendered_source: str
    warnings: tuple[str, ...]


def choose_rendered_document(variant: DeviceVariant, *, device: str = 'smartphone') -> RenderingContract:
    """Selects caller-supplied browser result; no JS execution, not a WRS clone."""
    if device not in ('smartphone', 'desktop'):
        raise ValueError('Unknown device')
    raw = variant.smartphone_html if device == 'smartphone' else variant.desktop_html
    rendered = variant.supplied_mobile_render if device == 'smartphone' else variant.supplied_desktop_render
    warnings: list[str] = []
    if variant.blocked_resources:
        # Do not claim a browser would succeed when dependencies unavailable.
        rendered = None
        warnings.append('blocked_resources_rendered_result_not_trusted')
    if variant.requires_user_interaction:
        warnings.append('interaction_required_not_simulated')
    return RenderingContract(rendered if rendered is not None else raw, device,
                             'supplied_rendered_html' if rendered is not None else 'source_html_fallback', tuple(warnings))


def verify_bot_fixture(ip: str, reverse_hostname: str, forward_addresses: Iterable[str]) -> bool:
    """Evaluate caller-supplied DNS evidence; DOES NOT do live DNS lookups."""
    addr = ip_address(ip)
    name = reverse_hostname.lower().rstrip('.')
    if not any(name.endswith('.' + suffix) for suffix in ('googlebot.com', 'google.com')):
        return False
    try:
        return any(ip_address(a) == addr for a in forward_addresses)
    except ValueError:
        return False


def feed_experiment_008(exp, variant: DeviceVariant, response: FetchRecord,
                        *, robots_decision: RobotsDecision, device: str = 'smartphone'):
    """Opt-in adapter for R008; caller still controls its abstract tick scheduler.

    Upstream policy decision is not automatically equivalent to live Googlebot.
    """
    from implementations.crawl_render_008 import ResponseFixture
    rendered = choose_rendered_document(variant, device=device)
    if response.truncated:
        rendered = RenderingContract('', device, 'truncated_source_only', ('source_byte_cutoff',))
    html = response.effective_bytes.decode('utf-8', errors='replace') if response.status == 200 else ''
    exp.set_fixture(ResponseFixture(variant.url, status=response.status,
        html=html, rendered_html=rendered.selected_html if response.status == 200 and not rendered.warnings else None,
        robots_allowed=robots_decision.allowed))
    return rendered
