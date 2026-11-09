"""Tests for lightweight Markdown link auditing (Python 3.11+; stdlib only)."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from implementations.docs_link_audit import audit_repository, markdown_paths


class DocsLinkAuditTests(unittest.TestCase):
    def test_local_relative_links_and_anchors(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs").mkdir()
            (root / "docs" / "target.md").write_text("# Target", encoding="utf-8")
            (root / "docs" / "source.md").write_text(
                "[ok](target.md#some-heading) [root](../README.md) "
                "[web](https://example.com/info) [local](#fragment) "
                "![img](../img.svg)",
                encoding="utf-8",
            )
            (root / "README.md").write_text("# Intro", encoding="utf-8")
            (root / "img.svg").write_text("<svg></svg>", encoding="utf-8")
            files, links, broken = audit_repository(root)
            self.assertEqual(files, 3)
            self.assertEqual(links, 3)
            self.assertEqual(broken, [])

    def test_missing_relative_path_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[missing](docs/not-found.md)", encoding="utf-8")
            _, links, broken = audit_repository(root)
            self.assertEqual(links, 1)
            self.assertEqual(len(broken), 1)
            self.assertEqual(broken[0].target, "docs/not-found.md")

    def test_outside_repository_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[escape](../secrets.md)", encoding="utf-8")
            _, links, broken = audit_repository(root)
            self.assertEqual(links, 1)
            self.assertEqual(len(broken), 1)

    def test_scope_keeps_historical_root_notes_out_of_maintained_set(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[ok](README.md)", encoding="utf-8")
            (root / "RESEARCH_ATLAS_v1.md").write_text("[old](missing.md)", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "README.md").write_text("# Docs", encoding="utf-8")
            docs = markdown_paths(root, scope="maintained")
            self.assertEqual(len(docs), 2)
            _, _, broken = audit_repository(root, scope="maintained")
            self.assertEqual(broken, [])
            _, _, all_broken = audit_repository(root, scope="all")
            self.assertEqual(len(all_broken), 1)

    def test_repository_file_links_are_intact(self):
        docs, links, broken = audit_repository(ROOT, scope="all")
        self.assertGreaterEqual(docs, 250)
        self.assertGreaterEqual(links, 2500)
        self.assertEqual(
            broken, [], msg="Broken relative file paths: " + "; ".join(
                f"{b.source}: {b.raw_reference} -> {b.target}" for b in broken[:30]
            )
        )


if __name__ == "__main__":
    unittest.main()
