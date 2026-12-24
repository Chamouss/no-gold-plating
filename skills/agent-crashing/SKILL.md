---
name: agent-crashing
description: Decides when and how to run multiple coding agents in parallel (crashing), overlap dependent steps (fast-tracking), and set WIP limits, using git worktrees and one accountable owner per package. Use when work is behind schedule, when the user asks to parallelize, spawn sub-agents, or speed up, or when several agents are editing the same codebase.
license: MIT
---

# agent-crashing

More agents is not automatically faster. Parallel work pays off only when the packages are independent and someone owns the merge.

## Crashing vs. fast-tracking

| | Crashing | Fast-tracking |
| :--- | :--- | :--- |
| **What** | Add more agents to independent packages | Start a dependent step before its predecessor is fully done |
| **When** | Behind schedule and there is token budget to spend | Behind schedule and no extra budget |
| **Cost** | More tokens | More rework and merge conflicts |
| **Example** | Three agents on three separate modules | Build the UI against a mocked API while the API is built |

Spending more budget is a change request. Ask before crashing.

## The coordination tax

Communication channels grow as `n(n-1)/2`:

```text
2 agents ->  1 channel
4 agents ->  6 channels
8 agents -> 28 channels
```

Every channel is a chance for two agents to disagree about the same file. Default to 2 or 3 parallel agents.

## How to run it

1. **Split by WBS package, not by file type.** Each package must be MECE: no two agents touch the same file.
2. **One worktree per agent:**
   ```bash
   git worktree add ../wt-search  -b pkg/search
   git worktree add ../wt-billing -b pkg/billing
   ```
3. **One accountable owner per package (RACI).** Exactly one Accountable per task. That owner, usually the lead agent or the human, merges.
4. **Each agent gets the same contract:** `AGENTS.md`, its package, its acceptance criterion, and its test.
5. **Merge one at a time,** running the regression suite after each merge.

## WIP limits and leveling

- **WIP limit:** at most N packages in progress at once (start with N = number of agents, and 1 per agent).
- **Resource leveling:** if one agent or one file is overloaded, delay work until it is free, even if the end date slips.
- **Resource smoothing:** shift work only within available float, so the end date does not move.

Context windows are a resource too. An agent juggling five packages is over-allocated even if nothing is "running".

## Stop signs

- Two agents need the same file: merge their packages, run them in sequence.
- Merge conflicts on more than one package: stop crashing, go back to one agent.
- Combined CPI (see `token-evm`) falls below 0.8: the parallelism is not paying for itself.
