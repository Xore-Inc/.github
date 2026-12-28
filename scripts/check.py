#!/usr/bin/env python3
"""Check this repository: issue forms, starter workflows, pictures and links.

A link to a file of this repository on main is checked against the working tree, so that a pull
request may link what it adds. `--offline` skips the links to other places.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OWN = re.compile(
    r"https://(?:github\.com/Xore-Inc/\.github/(?:blob|tree)/main|raw\.githubusercontent\.com/Xore-Inc/\.github/main)/(.+)"
)
URL = re.compile(r"""https://[^\s)"'<>`\]]+""")
FULL_COMMIT = re.compile(r"@[0-9a-f]{40}(\s|$)")
# Not real places: XML namespaces and patterns with a placeholder.
SKIP = (
    "http://www.w3.org/",
    "https://www.w3.org/",
    "https://github.com/Xore-Inc/apiary-build/.github/workflows/",
)

# A pull request can write any address into a file, so the check asks these hosts and no others.
HOSTS = {
    "github.com",
    "docs.github.com",
    "raw.githubusercontent.com",
    "xore-inc.github.io",
}


def tracked() -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [ROOT / line for line in out.splitlines()]


def schema(name: str, files: list[Path]) -> list[str]:
    if not files:
        return []
    done = subprocess.run(
        ["check-jsonschema", "--builtin-schema", f"vendor.{name}", *map(str, files)],
        check=False,
        capture_output=True,
        text=True,
    )
    return [done.stdout + done.stderr] if done.returncode else []


def forms() -> list[str]:
    folder = ROOT / ".github" / "ISSUE_TEMPLATE"
    issue = [p for p in folder.glob("*.yml") if p.name != "config.yml"]
    report = ROOT / ".github" / "VULNERABILITY_REPORT.yml"
    problems = schema("github-issue-forms", [*issue, report])
    problems += schema("github-issue-config", [folder / "config.yml"])
    for path in [*issue, report]:
        body = yaml.safe_load(path.read_text())["body"]
        ids = [field["id"] for field in body if "id" in field]
        if len(ids) != len(set(ids)):
            problems.append(f"{path.name}: the same id twice")
    return problems


def notice() -> list[str]:
    """Every issue form shows the notice of the page, word for word, with a required box."""
    page = (ROOT / "HOW-TO-OPEN-AN-ISSUE.md").read_text()
    part = page.partition("## What happens with what you send us")[2]
    wanted = [line for line in part.splitlines() if line.startswith("- ")]
    box = [{"label": "I have read this and agree", "required": True}]
    folder = ROOT / ".github" / "ISSUE_TEMPLATE"
    problems = [] if wanted else ["HOW-TO-OPEN-AN-ISSUE.md: the notice is missing"]
    if yaml.safe_load((folder / "config.yml").read_text())["blank_issues_enabled"]:
        problems.append("config.yml: blank issues would skip the notice")
    for path in folder.glob("*.yml"):
        if path.name == "config.yml":
            continue
        body = yaml.safe_load(path.read_text())["body"]
        shown = [
            field["attributes"]
            for field in body
            if field["type"] == "checkboxes"
            and field["attributes"].get("options") == box
        ]
        if not shown or shown[0].get("description", "").split("\n")[:-1] != wanted:
            problems.append(f"{path.name}: not the notice of the page with its box")
    return problems


def templates() -> list[str]:
    problems = []
    folder = ROOT / "workflow-templates"
    for path in folder.glob("*.yml"):
        meta = path.with_suffix(".properties.json")
        if not meta.exists():
            problems.append(f"{path.name}: {meta.name} is missing")
            continue
        properties = json.loads(meta.read_text())
        problems += [
            f"{meta.name}: no {key}"
            for key in ("name", "description")
            if not properties.get(key)
        ]
    for path in [
        *folder.glob("*.yml"),
        *(ROOT / ".github" / "workflows").glob("*.yml"),
    ]:
        for line in path.read_text().splitlines():
            used = re.match(r"\s*(?:- )?uses:\s*(\S+)", line)
            if (
                used
                and not used[1].startswith("./")
                and not FULL_COMMIT.search(used[1])
            ):
                problems.append(f"{path.name}: not pinned to a full commit: {used[1]}")
    return problems


def answers(url: str) -> str:
    """Empty when the address answers, else why not. Only the hosts in HOSTS are asked."""
    host = urllib.parse.urlsplit(url).hostname
    if host not in HOSTS:
        return f"host {host} is not in the list in scripts/check.py:"
    reason = ""
    for attempt in range(3):
        request = urllib.request.Request(url, headers={"User-Agent": "link-check"})
        try:
            with urllib.request.urlopen(request, timeout=30):
                return ""
        except urllib.error.HTTPError as error:
            reason = str(error.code)
            if error.code not in (429, 500, 502, 503, 504):
                return reason
        except OSError as error:
            reason = str(error)
        time.sleep(5 * (attempt + 1))
    return reason


def links(offline: bool) -> list[str]:
    problems = []
    seen: dict[str, str] = {}
    for path in tracked():
        if path.suffix not in {".md", ".yml", ".yaml", ".json"}:
            continue
        text = path.read_text()
        where = path.relative_to(ROOT)
        for target in (
            re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
            if path.suffix == ".md"
            else []
        ):
            if (
                not target.startswith(("https://", "mailto:"))
                and not (path.parent / target).exists()
            ):
                problems.append(f"{where}: no such file: {target}")
        for url in URL.findall(text):
            url = url.rstrip(".,;:").split("#")[0]
            own = OWN.match(url)
            if own:
                if not (ROOT / own[1]).exists():
                    problems.append(f"{where}: no such file: {url}")
            elif not offline and not url.startswith(SKIP) and "@" not in url:
                seen.setdefault(url, str(where))
    for url, where in sorted(seen.items()):
        reason = answers(url)
        if reason:
            problems.append(f"{where}: {reason} {url}")
    print(f"{len(seen)} outside links checked")
    return problems


def pictures() -> list[str]:
    done = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "pictures.py"), "--check"],
        check=False,
        capture_output=True,
        text=True,
    )
    return [done.stdout + done.stderr] if done.returncode else []


def main() -> int:
    problems = [
        *forms(),
        *notice(),
        *templates(),
        *pictures(),
        *links("--offline" in sys.argv[1:]),
    ]
    for problem in problems:
        print(f"::error::{problem}")
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
