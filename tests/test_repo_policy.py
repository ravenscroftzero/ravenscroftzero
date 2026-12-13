"""Failure cases for repository hygiene; no actual secrets are used."""
from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from scripts.check_repo_policy import REQUIRED, forbidden_path, inspect


class RepositoryPolicyTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        for name in REQUIRED:
            item = self.root / name
            item.parent.mkdir(parents=True, exist_ok=True)
            item.write_text("Example document.\n", encoding="utf-8")

    def test_minimum_document_set_passes(self):
        self.assertEqual(inspect(self.root, list(REQUIRED)), [])

    def test_missing_governance_is_detected(self):
        self.assertIn("required-governance-file-missing", inspect(self.root, list(REQUIRED[1:])))

    def test_credential_paths_are_detected_but_placeholder_names_are_allowed(self):
        for name in (".env", "app/.env.production", "device/secret.pem", "device/private.key", "ID_RSA", ".secrets/a", "gl-secret-detection-report.json", "gitleaks-report-local.json"):
            with self.subTest(name=name):
                self.assertTrue(forbidden_path(name))
        for name in (".env.example", ".env.sample", "README.md", "docs/keyboard.md"):
            with self.subTest(name=name):
                self.assertFalse(forbidden_path(name))

    def test_invalid_text_and_conflict_are_detected(self):
        item = self.root / "README.md"
        item.write_bytes(b"example\xff")
        self.assertIn("unreadable-or-non-utf8-text", inspect(self.root, list(REQUIRED)))
        item.write_text("<<<<<<< HEAD\nExample\n>>>>>>> other\n", encoding="utf-8")
        self.assertIn("merge-conflict-marker", inspect(self.root, list(REQUIRED)))

    def test_symlink_is_not_followed(self):
        item = self.root / "README.md"
        item.unlink()
        item.symlink_to(self.root / "LICENSE")
        self.assertIn("tracked-symlink-needs-review", inspect(self.root, list(REQUIRED)))


if __name__ == "__main__":
    unittest.main()
