"""Check this repository's files against each other, and (for maintainers) against the server.

    python3 scripts/check_repo.py
    python3 scripts/check_repo.py --tools TOOLS.json --server-json SERVER.json

With no option it checks the files in this repository only: the README's tool table names the
seven endos_ tools once each; server.json points to the hosted endpoint and lists no download;
mcp.json holds one connection to the same address; and each
skill names its own folder.

The two options are for Endos maintainers. ``--tools`` takes the server's own tool list (the
JSON array of MCP ``Tool`` objects the server lists) and checks that the README's table names
exactly those tools, in the same order, and that all of them are read-only. ``--server-json``
takes the Registry entry the server's release step writes and checks that this repository's
server.json is the same.

Standard library only. It reads local files and calls no outside service.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ENDPOINT = "https://app.endos.io/mcp"
TOOL_COUNT = 7
TABLE_START = "<!-- tools:start (names checked by scripts/check_repo.py) -->"
TABLE_END = "<!-- tools:end -->"


class CheckError(Exception):
    """A file is not in the shape the checks need."""


# --- the table --------------------------------------------------------------------------------


def readme_tool_names(readme: str) -> list[str]:
    """The tool names in the first column of the README's table, between the markers."""
    if readme.count(TABLE_START) != 1 or readme.count(TABLE_END) != 1:
        raise CheckError("README.md: the tool table markers must appear exactly once")
    body = readme.split(TABLE_START, 1)[1].split(TABLE_END, 1)[0].strip().splitlines()
    rows = [line for line in body[2:] if line.startswith("|")]  # skip the header and divider
    return [row.split("|")[1].strip().strip("`") for row in rows]


# --- the repository's own checks --------------------------------------------------------------


def _load_json(path: Path, label: str, problems: list[str]) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        problems.append(f"{label}: missing")
    except json.JSONDecodeError as exc:
        problems.append(f"{label}: not valid JSON ({exc})")
    return None


def _one_connection(label: str, data: Any, problems: list[str]) -> None:
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict) or len(servers) != 1:
        problems.append(f"{label}: needs exactly one server under mcpServers")
        return
    (server,) = servers.values()
    if not isinstance(server, dict) or server.get("url") != ENDPOINT:
        problems.append(f"{label}: the one server's url must be {ENDPOINT}")


def check_repo(root: Path) -> list[str]:
    problems: list[str] = []

    try:
        names = readme_tool_names((root / "README.md").read_text(encoding="utf-8"))
    except (CheckError, FileNotFoundError) as exc:
        problems.append(str(exc))
    else:
        if len(names) != TOOL_COUNT or len(set(names)) != TOOL_COUNT:
            problems.append(f"README.md: the tool table needs {TOOL_COUNT} different tools")
        if any(not name.startswith("endos_") for name in names):
            problems.append("README.md: every tool name in the table starts with endos_")

    server = _load_json(root / "server.json", "server.json", problems)
    if isinstance(server, dict):
        if server.get("remotes") != [{"type": "streamable-http", "url": ENDPOINT}]:
            problems.append(f"server.json: needs one streamable-http remote at {ENDPOINT}")
        if "packages" in server:
            problems.append("server.json: this entry is online-only and lists no packages")
        if len(server.get("description", "")) > 100:
            problems.append("server.json: the description is over 100 characters")

    data = _load_json(root / "mcp.json", "mcp.json", problems)
    if data is not None:
        _one_connection("mcp.json", data, problems)

    for skill in sorted((root / "skills").glob("*/SKILL.md")):
        label = str(skill.relative_to(root))
        parts = skill.read_text(encoding="utf-8").split("---", 2)
        meta = parts[1].splitlines() if len(parts) == 3 and parts[0].strip() == "" else []
        if f"name: {skill.parent.name}" not in meta:
            problems.append(f"{label}: the frontmatter name must be the folder's name")
        if not any(line.startswith("description:") for line in meta):
            problems.append(f"{label}: the frontmatter needs a description")

    return problems


# --- the maintainers' checks ------------------------------------------------------------------


def check_against(root: Path, tools: Path | None, server_json: Path | None) -> list[str]:
    problems: list[str] = []
    if tools is not None:
        listed = json.loads(tools.read_text(encoding="utf-8"))
        try:
            names = readme_tool_names((root / "README.md").read_text(encoding="utf-8"))
        except CheckError as exc:
            problems.append(str(exc))
        else:
            if names != [tool["name"] for tool in listed]:
                problems.append("README.md: the tool table's names differ from the server's tools")
        if any(t.get("annotations", {}).get("readOnlyHint") is not True for t in listed):
            problems.append("the server lists a tool that is not read-only; the README says all are")
    if server_json is not None:
        ours = json.loads((root / "server.json").read_text(encoding="utf-8"))
        if ours != json.loads(server_json.read_text(encoding="utf-8")):
            problems.append("server.json: differs from the Registry entry the release wrote")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="check_repo")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--tools", type=Path, help="the server's tool list as JSON")
    parser.add_argument("--server-json", type=Path, help="the Registry entry the release wrote")
    args = parser.parse_args(argv)

    problems = check_repo(args.root) + check_against(args.root, args.tools, args.server_json)
    for problem in problems:
        print(f"FAIL {problem}", file=sys.stderr)
    if not problems:
        print("ok: all checks passed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
