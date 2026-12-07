#!/usr/bin/env python3
"""Scaffold a new agent skill folder from a name and description.

Usage:
    python3 scripts/new_skill.py --name my-first-skill --description "Turn a note into a checklist"

Creates:
    my-first-skill/SKILL.md
    my-first-skill/skill.yaml
"""
import argparse
import pathlib
import sys


SKILL_TEMPLATE = """# {title}

## Clarify the idea first

- Ask the user for the outcome in one sentence when it is missing, and restate it back in your own words before writing code.

- List what is in scope and what is out of scope in two short bullet lists.

## Make a small plan

- Break the work into 3 to 5 steps, each with a visible result the user can check.

- Put the smallest working version first, and put polish after it.

## Build small, then iterate

- Write the smallest code that satisfies the first step, and run it before adding the next step.

## Check before calling it done

- Run the code from a clean state, and read the actual output instead of assuming it worked.

- List what works, what is still untested, and the next step the user can take.
"""

YAML_TEMPLATE = """name: "{name}"
title: "{title}"
description: "{description}"
category: "Work and knowledge"
include_in_prompt: true
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new skill folder.")
    parser.add_argument("--name", required=True, help="snake_case folder name, e.g. my-first-skill")
    parser.add_argument("--description", required=True, help="One-sentence description of the skill")
    parser.add_argument("--out", default=".", help="Parent directory for the new folder")
    args = parser.parse_args()

    title = args.name.replace("-", " ").replace("_", " ").title()
    folder = pathlib.Path(args.out) / args.name
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "SKILL.md").write_text(SKILL_TEMPLATE.format(title=title), encoding="utf-8")
    (folder / "skill.yaml").write_text(
        YAML_TEMPLATE.format(name=args.name.replace("-", "_"), title=title, description=args.description),
        encoding="utf-8",
    )
    print(f"Created {folder}/SKILL.md")
    print(f"Created {folder}/skill.yaml")
    return 0


if __name__ == "__main__":
    sys.exit(main())
