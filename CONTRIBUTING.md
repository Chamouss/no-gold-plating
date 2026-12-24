# Contributing

Thanks for helping. This repo practices what it preaches, so the bar is simple: **change only what your pull request is about.**

## Good pull requests

- Fix one thing: a wrong formula, an unclear rule, a broken link, a skill that misfires.
- Explain the problem in one or two sentences, with an example if you can (a prompt and what the agent did).
- Keep the core small. A new rule in `AGENTS.md` needs a strong case; a new skill or template needs a real use.

## Before you open one

```bash
python3 scripts/validate.py
```

It checks skill frontmatter against the [Agent Skills spec](https://agentskills.io/specification), that the 7 rules match across files, that links resolve, that SVGs parse, and the house style (no em dashes).

## House style

- Plain words, short sentences, active voice.
- No em dashes. Use a colon, a comma, or a period.
- Tables over paragraphs when comparing things.
- Every chart, number, or example must be labeled as illustrative or come from real data.

## Changing the 7 rules

The rules live in four places: `AGENTS.md` (the source of truth), `README.md`, `llms.txt`, and `.cursor/rules/no-gold-plating.mdc`. Change the titles in all four; CI fails if they drift.
