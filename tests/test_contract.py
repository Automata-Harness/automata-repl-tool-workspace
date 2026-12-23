"""Contract tests for the REPL-Tool package manifest and entries."""

from __future__ import annotations

import ast
import pathlib
import tomllib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "tool.toml"


class ToolManifestContract(unittest.TestCase):
    def test_manifest_and_entries_resolve(self) -> None:
        data = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
        package = data["package"]
        expected = ROOT.name.removeprefix("automata-repl-tool-")
        self.assertEqual(package["name"], expected)
        namespace = package.get("namespace", package["name"].replace("-", "_"))
        self.assertRegex(namespace, r"^[a-z_][a-z0-9_]*$")
        tools = data["tools"]
        self.assertGreaterEqual(len(tools), 1)
        for name, tool in tools.items():
            self.assertRegex(name, r"^[a-z][a-z0-9_]*$")
            module, _, attr = tool["entry"].partition(":")
            self.assertTrue(module and attr, f"{name}: entry must be module:attribute")
            source = ROOT / f"{module}.py"
            if not source.exists():
                source = ROOT / module / "__init__.py"
            self.assertTrue(source.is_file(), f"{name}: missing module {module}")
            tree = ast.parse(source.read_text(encoding="utf-8"))
            names = {
                n.name
                for n in tree.body
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
            }
            self.assertIn(attr, names, f"{name}: {attr} not defined in {source}")
            self.assertTrue(
                tool.get("description", "").strip(), f"{name}: description required"
            )

    def test_permissions_declare_needs_only(self) -> None:
        data = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
        permissions = data.get("permissions", {})
        self.assertIn(permissions.get("network", False), (True, False))
        for grant in permissions.get("filesystem", []):
            self.assertRegex(grant, r"^(read|write):")
            self.assertNotIn("..", grant)


if __name__ == "__main__":
    unittest.main()
