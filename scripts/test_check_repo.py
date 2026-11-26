"""Tests for check_repo.py: python3 -m unittest discover -s scripts

They run on copies of this repository's files in a temporary folder and call no outside service.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_repo  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def readme_names() -> list[str]:
    return check_repo.readme_tool_names((ROOT / "README.md").read_text(encoding="utf-8"))


def tool_list(names: list[str], read_only: bool = True) -> list[dict]:
    return [{"name": n, "annotations": {"readOnlyHint": read_only}} for n in names]


class RepoChecks(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns("_maintainers", ".git"))
        self.tools = self.tmp / "tools.json"
        self.tools.write_text(json.dumps(tool_list(readme_names())), encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def problems(self, tools: Path | None = None, server_json: Path | None = None) -> list[str]:
        return check_repo.check_repo(self.root) + check_repo.check_against(
            self.root, tools, server_json
        )

    def edit_readme(self, old: str, new: str) -> None:
        path = self.root / "README.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_the_repository_passes(self) -> None:
        self.assertEqual(self.problems(tools=self.tools), [])

    def test_this_repository_as_committed_passes_its_own_checks(self) -> None:
        self.assertEqual(check_repo.check_repo(ROOT), [])
        self.assertEqual(len(readme_names()), 7)

    def test_a_renamed_server_tool_is_caught(self) -> None:
        names = readme_names()
        names[2] = "endos_something_new"
        self.tools.write_text(json.dumps(tool_list(names)), encoding="utf-8")
        self.assertTrue(any("names differ" in p for p in self.problems(tools=self.tools)))

    def test_a_server_tool_that_is_not_read_only_is_caught(self) -> None:
        self.tools.write_text(json.dumps(tool_list(readme_names(), False)), encoding="utf-8")
        self.assertTrue(any("not read-only" in p for p in self.problems(tools=self.tools)))

    def test_a_missing_table_row_is_caught(self) -> None:
        self.edit_readme("| `endos_list_changed_tools` |", "| `endos_get_status` |")
        self.assertTrue(any("7 different tools" in p for p in self.problems()))

    def test_missing_markers_are_caught(self) -> None:
        self.edit_readme(check_repo.TABLE_END, "")
        self.assertTrue(any("markers" in p for p in self.problems()))

    def test_a_different_server_json_is_caught(self) -> None:
        other = json.loads((self.root / "server.json").read_text(encoding="utf-8"))
        other["description"] = "Another description."
        released = self.tmp / "released.json"
        released.write_text(json.dumps(other), encoding="utf-8")
        self.assertTrue(any("server.json" in p for p in self.problems(server_json=released)))

    def test_a_download_in_server_json_is_caught(self) -> None:
        path = self.root / "server.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["packages"] = [{"registryType": "npm"}]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(any("packages" in p for p in self.problems()))

    def test_a_second_connection_is_caught(self) -> None:
        path = self.root / "mcp.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["mcpServers"]["other"] = {"type": "http", "url": "https://example.com/mcp"}
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(any("mcp.json" in p for p in self.problems()))

    def test_a_skill_named_after_another_folder_is_caught(self) -> None:
        (self.root / "skills" / "renamed").mkdir()
        (self.root / "skills" / "renamed" / "SKILL.md").write_text(
            "---\nname: something-else\ndescription: x\n---\nbody\n", encoding="utf-8"
        )
        self.assertTrue(any("renamed" in p for p in self.problems()))


if __name__ == "__main__":
    unittest.main()
