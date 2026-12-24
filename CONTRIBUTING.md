# Contributing

Thanks for helping. This repo practices what it preaches, so the bar is simple: **change only what your pull request is about.**

## Good pull requests

- Fix one thing: a wrong formula, an unclear rule, a broken link, a skill that misfires.
- Explain the problem in one or two sentences, with an example if you can: the prompt, what the agent did, and what it did with your change.
- Keep the core small. A new rule or gate trigger in `AGENTS.md` needs a strong case, because every line costs context in every session. A new skill or template needs a real use.

## Before you open one

```bash
python3 scripts/validate.py
```

It needs only Python 3.9 or later. It checks skill frontmatter against the [Agent Skills spec](https://agentskills.io/specification), that the 7 rule titles match across files, that links resolve, that SVGs parse, and the house style (no em dashes).

## House style

- Plain words, short sentences, active voice.
- No em dashes. Use a colon, a comma, or a period.
- Tables over paragraphs when comparing things.
- Every chart, number, or example must be labeled as illustrative or come from real data.

## Changing the rules

The 7 rules live in four places: `AGENTS.md` (the source of truth), `README.md`, `llms.txt`, and `.cursor/rules/no-gold-plating.mdc`. Change a title in all four; CI fails if they drift.

The change gate triggers and their numbers (more than 5 files, 3 fix attempts) live in `AGENTS.md`, `llms.txt`, and `rules/change-control.md`, with a short form in `README.md` and the Cursor rule. CI does not check these, so update every copy by hand.

## Adding or renaming a skill

- The folder name and the `name` field in `SKILL.md` must match.
- The `description` says what the skill does and when to use it, in under 1024 characters. Agents pick skills from this line alone.
- Update the skill count and list in `README.md`, `llms.txt`, and both files in `.claude-plugin/`.

## Changing the Claude Code plugin

If you edit `.claude-plugin/` or `hooks/hooks.json`, also run:

```bash
claude plugin validate .
```
