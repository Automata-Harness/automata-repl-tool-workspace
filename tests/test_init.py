# SPDX-License-Identifier: MIT OR Apache-2.0
"""Tests for automatic workspace initialization in the workspace tool."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import workspace_tool  # noqa: E402


class InitTests(unittest.TestCase):
    def setUp(self) -> None:
        self._cwd = os.getcwd()
        self._tmp = tempfile.TemporaryDirectory(
            prefix="automata-workspace-init-", dir="/tmp/opencode"
        )
        self.workspace = Path(self._tmp.name) / "my-repo"
        (self.workspace / "src").mkdir(parents=True)
        (self.workspace / "src" / "lib.rs").write_text(
            "pub fn open() {}\n", encoding="utf-8"
        )
        os.chdir(self.workspace)

    def tearDown(self) -> None:
        os.chdir(self._cwd)
        self._tmp.cleanup()

    def test_init_seeds_vault_and_valid_registry_idempotently(self) -> None:
        first = workspace_tool.init()
        self.assertTrue(first["registry_seeded"])
        info = workspace_tool.info()
        self.assertTrue(info["registry"]["valid"])
        self.assertEqual(info["registry"]["project_count"], 1)
        self.assertTrue(all(info["vault"]["folders"].values()))
        self.assertEqual(info["vault"]["path"], ".automata/vault")
        second = workspace_tool.init()
        self.assertFalse(second["registry_seeded"])
        self.assertEqual(second["created"], [])

    def test_init_preserves_an_existing_registry(self) -> None:
        marker = self.workspace / ".automata"
        marker.mkdir()
        original = 'version = "1.0"\n\n[[project]]\nid = "custom"\nname = "Custom"\nroot = "."\nlanguages = ["rust"]\n'
        (marker / "projects.toml").write_text(original, encoding="utf-8")
        result = workspace_tool.init()
        self.assertFalse(result["registry_seeded"])
        self.assertEqual(
            (marker / "projects.toml").read_text(encoding="utf-8"), original
        )


if __name__ == "__main__":
    unittest.main()
