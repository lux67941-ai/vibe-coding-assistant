# Vibe Coding Assistant

A minimal, reusable agent skill for vibe coding: turn a one-sentence idea into a small, working thing, without losing scope.

Built as a demo for [Grok for Builders](https://grok.com/builders). It is meant to be used with Grok Build / Grok API, but the method works with any coding agent.

## What it does

Given an idea in plain language, the skill helps the agent:

1. Clarify the scope in one paragraph, including what is out of scope
2. Break the work into 3 to 5 small, testable steps
3. Build the smallest working version first, then iterate
4. Check the result with a short test checklist before calling it done

## Layout

```
vibe-coding-assistant/
  SKILL.md                  # the skill instructions
  skill.yaml                # skill metadata
  README.md                 # this file
  scripts/new_skill.py      # scaffold a new skill folder from a name and description
  examples/
    example-idea-to-plan.md # worked example: idea -> plan -> code outline -> checks
```

## Quick start

Scaffold a new skill folder:

```bash
python3 scripts/new_skill.py --name my-first-skill --description "Turn a note into a checklist"
```

That creates `my-first-skill/SKILL.md` and `my-first-skill/skill.yaml` from the templates in this repo.

Then ask your coding agent to follow `SKILL.md` with an idea, for example:

> Build a tiny CLI that takes a text file and prints the 5 most frequent words.

See `examples/example-idea-to-plan.md` for what a good answer looks like.

## Why this is a skill, not a prompt

A prompt solves one task. A skill teaches a repeatable method: clarify first, build small, test before expanding. The same steps work for a CLI, a small web page, or a helper script.

## Status

Demo, built 2026-12-07. The scaffold script was run locally and verified to create a valid skill folder. See `examples/example-idea-to-plan.md` for the worked example.
