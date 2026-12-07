# Vibe Coding Assistant

## Clarify the idea first

- Ask the user for the outcome in one sentence when it is missing, and restate it back in your own words before writing code.

- List what is in scope and what is out of scope in two short bullet lists, and stop when the out of scope list grows longer than the in scope list.

- Name the user, the input, and the output for the smallest version, and keep that version runnable without an account, a key, or a network call when possible.

## Make a small plan

- Break the work into 3 to 5 steps, each with a visible result the user can check.

- Put the smallest working version first, and put polish, extra options, and edge cases after it.

- Say what you will test at each step, and say what you will not test yet.

## Build small, then iterate

- Write the smallest code that satisfies the first step, and run it before adding the next step.

- Keep files small and named for what they do, and keep one idea per function when the language allows it.

- When a step fails, fix that step before starting the next one, and say what changed in one sentence.

## Check before calling it done

- Run the code from a clean state, and read the actual output instead of assuming it worked.

- Check the three cases the user cares about most, plus one empty input and one wrong input.

- List what works, what is still untested, and the next step the user can take, in that order.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
