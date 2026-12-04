"""Set up a MetaBlue repo and the MetaBlue board on GitHub, as described in TRACKER.md.

Shows what it would do unless you add --apply. Needs the GitHub CLI (`gh`), logged in.

  Labels and phase milestones for one repo (milestones are read from its docs/PLAN.md):
    uv run python scripts/setup_tracker.py repo metablue-org/cataloging-assistant \
        --plan ../metablue-cataloging/docs/PLAN.md [--apply]

  The organization board with its Priority and Size fields (once, for all repos):
    uv run python scripts/setup_tracker.py board [--apply]

The board needs the `project` permission: run `gh auth refresh -s project` first.
Then, by hand in the browser (GitHub has no command for these yet):
  1. Board settings > Status: set the options to Backlog, Ready, In progress, In review, Done.
  2. Add four views, each sorted by Priority: All (table), Board (columns by Status),
     Plan (table grouped by Milestone) and Ready (table filtered to status:Ready).
     Each change asks "Save view?" before it sticks.
  3. Workflows: "item added" sets Backlog; "pull request linked to issue" sets In review;
     "item closed" and "pull request merged" set Done; "auto-add" for one repo (the free
     plan's limit). Issue templates name the board, so other repos' issues still land on it.
"""

from __future__ import annotations

import argparse
import re
import subprocess  # nosec B404: runs the GitHub CLI with fixed arguments
from dataclasses import dataclass
from pathlib import Path

ORG = "metablue-org"
BOARD_TITLE = "MetaBlue"

LABELS = {
    "needs-decision": ("d93f0b", "Blocked on a choice by the owner"),
    "needs-expert": ("5319e7", "Needs input from a domain expert, such as a cataloger"),
    "ai-eval": ("0e8a16", "Changes model behavior, so the eval should be re-run"),
    "good first issue": ("7057ff", "Small and well-described, suitable for a new contributor"),
}

BOARD_FIELDS = {
    "Priority": ["Urgent", "High", "Medium", "Low"],
    "Size": ["XS", "S", "M", "L"],
}

PHASE_HEADING = re.compile(r"^## (Phase \d+: [^(\n]+?)\s*(?:\(([^)]*)\))?\s*$", re.MULTILINE)


@dataclass(frozen=True)
class Phase:
    title: str
    when: str


def read_phases(plan: Path) -> list[Phase]:
    """Each '## Phase N: name (when)' heading in PLAN.md becomes a milestone."""
    text = plan.read_text(encoding="utf-8")
    return [
        Phase(m.group(1).strip(), (m.group(2) or "").strip()) for m in PHASE_HEADING.finditer(text)
    ]


def run(command: list[str], apply: bool) -> None:
    print(("RUN   " if apply else "WOULD ") + " ".join(command))
    if apply:
        subprocess.run(command, check=True)  # noqa: S603  # nosec B603: fixed gh arguments


def existing_milestones(repo: str) -> set[str]:
    result = subprocess.run(  # noqa: S603  # nosec B603: fixed gh arguments
        ["gh", "api", f"repos/{repo}/milestones?state=all", "--jq", ".[].title"],  # noqa: S607
        check=True,
        capture_output=True,
        text=True,
    )
    return set(result.stdout.splitlines())


def setup_repo(repo: str, plan: Path, apply: bool) -> None:
    for name, (color, description) in LABELS.items():
        run(
            [
                "gh",
                "label",
                "create",
                name,
                "--repo",
                repo,
                "--color",
                color,
                "--description",
                description,
                "--force",
            ],
            apply,
        )
    have = existing_milestones(repo)
    for phase in read_phases(plan):
        if phase.title in have or phase.when.lower().startswith("done"):
            print(f"SKIP  milestone '{phase.title}' (already exists or phase is done)")
            continue
        run(
            [
                "gh",
                "api",
                f"repos/{repo}/milestones",
                "--silent",
                "-f",
                f"title={phase.title}",
                "-f",
                f"description=Target: {phase.when or 'not set'}. See docs/PLAN.md.",
            ],
            apply,
        )


def setup_board(apply: bool) -> None:
    run(["gh", "project", "create", "--owner", ORG, "--title", BOARD_TITLE], apply)
    print(
        "NOTE  use the new board's number below (shown by `gh project list --owner metablue-org`)"
    )
    for field, options in BOARD_FIELDS.items():
        run(
            [
                "gh",
                "project",
                "field-create",
                "<number>",
                "--owner",
                ORG,
                "--name",
                field,
                "--data-type",
                "SINGLE_SELECT",
                "--single-select-options",
                ",".join(options),
            ],
            False,
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", required=True)
    repo = sub.add_parser("repo", help="labels and phase milestones for one repo")
    repo.add_argument("name", help="owner/repo, e.g. metablue-org/cataloging-assistant")
    repo.add_argument("--plan", type=Path, required=True, help="path to the repo's docs/PLAN.md")
    repo.add_argument(
        "--apply", action="store_true", help="make the changes (default: only show them)"
    )
    board = sub.add_parser("board", help="the organization board and its fields")
    board.add_argument(
        "--apply", action="store_true", help="make the changes (default: only show them)"
    )
    args = parser.parse_args()
    if args.command == "repo":
        setup_repo(args.name, args.plan, args.apply)
    else:
        setup_board(args.apply)


if __name__ == "__main__":
    main()
