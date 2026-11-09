"""Audit relative Markdown file links in the repository (stdlib only).

This intentionally checks local *file targets*, not GitHub heading anchors or
availability of external websites. Run from repository root:

    python implementations/docs_link_audit.py
    python implementations/docs_link_audit.py --scope maintained

The existing GitHub Actions unittest workflow executes tests/test_docs_links.py.
"""
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

# Inline Markdown links/images. Reference-style and raw HTML links are outside
# this lightweight check's supported syntax; see docs/AUDIT_2026-11-09.md.
LINK_RE = re.compile(r"!?(?:\[[^\]\n]*\])\(([^)\n]+)\)")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


@dataclass(frozen=True)
class BrokenLink:
    source: str
    target: str
    raw_reference: str


def markdown_paths(root: Path, scope: str = "all") -> list[Path]:
    """Select Markdown files; skip VCS internals and virtual environments."""
    paths = []
    for candidate in root.rglob("*.md"):
        rel = candidate.relative_to(root)
        if any(part in {".git", ".venv", "node_modules", "__pycache__"} for part in rel.parts):
            continue
        posix = rel.as_posix()
        if scope == "maintained" and not (
            posix == "README.md"
            or posix.startswith(("docs/", "training/", "wiki/"))
            or posix == "pilots/PH_001/README.md"
        ):
            continue
        paths.append(candidate)
    return sorted(paths)


def normalized_relative_target(raw: str, source: Path, root: Path) -> tuple[str, Path] | None:
    """Return (raw-reference, absolute-local-path) or None for external anchors."""
    reference = raw.strip()
    # Markdown title syntax: [label](path "hover title")
    reference = re.split(r'\s+(?=["\'\(])', reference, maxsplit=1)[0]
    if reference.startswith("<") and reference.endswith(">"):
        reference = reference[1:-1]
    if not reference or reference.startswith("#") or reference.startswith("//") or SCHEME_RE.match(reference):
        return None
    local = unquote(reference.split("#", 1)[0].split("?", 1)[0])
    if not local:
        return None
    # Leading slash denotes repository root; relative links use source's parent.
    base = root if local.startswith("/") else source.parent
    target = (base / local.lstrip("/") if local.startswith("/") else base / local).resolve()
    return raw, target


def audit_repository(root: Path, scope: str = "all") -> tuple[int, int, list[BrokenLink]]:
    """Return (documents checked, local links checked, missing/outside-root links)."""
    root = root.resolve()
    documents = markdown_paths(root, scope)
    checked = 0
    broken: list[BrokenLink] = []
    for source in documents:
        content = source.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            resolved = normalized_relative_target(match.group(1), source, root)
            if resolved is None:
                continue
            raw, target = resolved
            checked += 1
            try:
                rel_target = target.relative_to(root).as_posix()
            except ValueError:
                rel_target = str(target)
                broken.append(BrokenLink(source.relative_to(root).as_posix(), rel_target, raw))
                continue
            if not target.exists():
                broken.append(BrokenLink(source.relative_to(root).as_posix(), rel_target, raw))
    return len(documents), checked, broken


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit relative Markdown file links")
    parser.add_argument("--scope", choices=("all", "maintained"), default="all")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    docs, links, broken = audit_repository(args.root, args.scope)
    print(f"Scanned {docs} Markdown files, {links} relative file links; broken: {len(broken)}")
    for issue in broken:
        print(f"  {issue.source}: {issue.raw_reference} -> {issue.target}")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
