"""Focused standard-library tests for the context compiler."""
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.context import build_card, check_page, read_source


class ContextTest(unittest.TestCase):
    def test_source_and_stale(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "page.md"
            data = b"---\ntype: Procedure\n---\n# Test\n"
            path.write_bytes(data)
            entry = {"root": "wiki", "path": "page.md",
                     "sha256": hashlib.sha256(data).hexdigest()}
            body = read_source({"wiki": root}, entry)
            check_page(body)
            path.write_text("changed", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "STALE"):
                read_source({"wiki": root}, entry)

    def test_escape(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "page.md"
            path.write_text("data", encoding="utf-8")
            entry = {"root": "wiki", "path": str(path), "sha256": ""}
            with self.assertRaisesRegex(ValueError, "escapes"):
                read_source({"wiki": root}, entry)

    def test_card_gates(self):
        task = dict(issue="DEMO-1", title="Test", status="Todo",
                    observed_at="2026-12-14T00:00:00Z", next_action="Test",
                    expected_head="abc", expected_branch="feature")
        observed = dict(head="abc", branch="feature", dirty=False)
        first = build_card(task, observed, ["source"], 6000)
        self.assertEqual(first, build_card(task, observed, ["source"], 6000))
        self.assertIn("NOT live", first)
        with self.assertRaisesRegex(ValueError, "byte budget"):
            build_card(task, observed, ["source"], 10)
        with self.assertRaisesRegex(ValueError, "DIRTY"):
            build_card(task, dict(observed, dirty=True), [], 6000)
        with self.assertRaisesRegex(ValueError, "STALE"):
            build_card(task, dict(observed, head="def"), [], 6000)
        with self.assertRaisesRegex(ValueError, "STALE"):
            build_card(task, dict(observed, branch="other"), [], 6000)

    def test_missing_type(self):
        with self.assertRaisesRegex(ValueError, "missing OKF type"):
            check_page("---\ntitle: Test\n---\n")
