#!/usr/bin/env python3
"""Give every repository of the organization the labels in labels/labels.json.

Without --apply nothing changes: it only says what would. It creates what is missing and corrects
colour and description. It never deletes or renames a label, so a repository keeps its own.

  scripts/labels.py                      # dry run, every public repository
  scripts/labels.py --apply apiary-build # one repository, for real

Each line names the time, the signed-in account, the repository, the action and the result.
Needs the GitHub CLI, signed in.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ORG = "Xore-Inc"
LABELS = Path(__file__).resolve().parent.parent / "labels" / "labels.json"


def gh(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["gh", *args], check=False, capture_output=True, text=True)


def answer(*args: str) -> str:
    done = gh(*args)
    if done.returncode:
        raise SystemExit(f"gh {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def plan(wanted: list[dict], present: list[dict]) -> list[tuple[str, dict]]:
    have = {label["name"].lower(): label for label in present}
    steps = []
    for label in wanted:
        old = have.get(label["name"].lower())
        if old is None:
            steps.append(("create", label))
        elif (
            old["color"].lower() != label["color"]
            or (old["description"] or "") != label["description"]
        ):
            steps.append(("update", label))
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "repositories", nargs="*", help="names; default: all public, not archived"
    )
    parser.add_argument("--apply", action="store_true", help="make the changes")
    args = parser.parse_args()

    account = answer("api", "user", "--jq", ".login").strip()
    repositories = (
        args.repositories
        or answer(
            "repo",
            "list",
            ORG,
            "--visibility",
            "public",
            "--no-archived",
            "--limit",
            "200",
            "--json",
            "name",
            "--jq",
            ".[].name",
        ).split()
    )
    wanted = json.loads(LABELS.read_text())
    failed = 0
    for name in sorted(repositories):
        repo = f"{ORG}/{name}"
        present = json.loads(
            answer(
                "label",
                "list",
                "-R",
                repo,
                "--limit",
                "500",
                "--json",
                "name,color,description",
            )
        )
        steps = plan(wanted, present)
        for action, label in steps:
            result = "dry run"
            if args.apply:
                # --force creates the label or updates it.
                done = gh(
                    "label",
                    "create",
                    label["name"],
                    "-R",
                    repo,
                    "--force",
                    "--color",
                    label["color"],
                    "--description",
                    label["description"],
                )
                result = (
                    "ok" if done.returncode == 0 else f"failed: {done.stderr.strip()}"
                )
                failed += done.returncode != 0
            stamp = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
            print(
                f"{stamp} account={account} repo={repo} action={action} label={label['name']!r} result={result}"
            )
        print(f"# {repo}: {len(steps)} change(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
