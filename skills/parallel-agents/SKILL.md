---
name: parallel-agents
description: Decides whether and how to split work across several coding agents at once (crashing), start a dependent step early (fast-tracking), and cap work in progress, using one git worktree and one accountable owner per package. Produces a short plan for the human to approve. Use when the user asks to parallelize, spawn sub-agents, run multiple agents, or speed up, when work is behind schedule, or when several agents edit the same codebase and merge conflicts appear.
license: MIT
---

# parallel-agents

More agents is not automatically faster. Parallel work pays off only when the packages are independent and one owner merges.

Terms used here:

- **Work package:** one unit from the WBS (work breakdown structure), usually 1 to 5 files with one test.
- **Critical path:** the longest chain of dependent tasks. It sets the end date.
- **Float:** how long a task can slip without moving the end date. Critical tasks have zero.
- **SPI and CPI:** schedule and cost efficiency from `token-evm`. Below 1 means behind schedule or over budget.

## What to produce

A short plan, approved by the human before any agent starts:

```text
Compression: crash / fast-track / none
Why: <how far behind, from SPI or the Gantt chart>
Packages: <WBS ID> -> agent <n>, worktree <path>, owner <one name>   (one line each)
Shared files: none   (or: list them and run those packages in sequence)
Extra cost: <tokens or dollars> | Extra risk: <rework, conflicts>
Merge order: <WBS IDs>, regression suite after each
```

## Crashing vs. fast-tracking

| | Crashing | Fast-tracking |
| :--- | :--- | :--- |
| **What** | Add agents to critical-path work, split into independent packages | Start a dependent step before its predecessor is done |
| **Costs** | More tokens or money | More risk of rework and merge conflicts |
| **Use when** | Behind schedule and the budget can grow | Behind schedule and the budget cannot grow |
| **Example** | Three agents on three separate modules of the same feature | Build the UI against a mocked API while the API is built |

- Compress only tasks on the critical path. Speeding up a task that has float does not move the end date.
- Crash first the task with the lowest extra cost per unit of time saved.
- Spending more budget is a change request. Ask before crashing.

## The coordination tax

Communication channels grow as `n(n-1)/2`. Count the human as one of n.

```text
2 agents + 1 human = 3 ->  3 channels
3 agents + 1 human = 4 ->  6 channels
7 agents + 1 human = 8 -> 28 channels
```

Every channel is a chance for two parties to disagree about the same file. Default to 2 or 3 parallel agents.

## How to run it

1. **Split by WBS package, not by file type.** Packages must not overlap: no two agents touch the same file.
2. **One worktree and branch per agent:**
   ```bash
   git worktree add ../wt-search  -b pkg/search
   git worktree add ../wt-billing -b pkg/billing
   ```
3. **Exactly one Accountable owner per package.** (RACI: Responsible does it, Accountable owns it, Consulted, Informed.) The lead agent or the human merges.
4. **Give every agent the same contract:** `AGENTS.md`, its package, its acceptance criterion (`AC-n`), and its test.
5. **Merge one package at a time** and run the regression suite after each merge.
6. **Clean up** worktrees and branches when the package is merged (`git worktree remove`).

## WIP limits and leveling

- **WIP (work in progress) limit:** at most one package in progress per agent. Pull a new one only when the current one is done.
- **Resource leveling:** when one agent, file, or reviewer is over-allocated, delay work until it is free. The end date may slip.
- **Resource smoothing:** move work only within its float. The end date does not move, but some overload may remain.

Context windows are a resource too. An agent juggling five packages is over-allocated even if nothing is "running".

## Stop signs

- Two agents need the same file: combine their packages and run them in sequence.
- Merge conflicts on more than one package: stop crashing and go back to one agent.
- Combined CPI falls below 0.8 (see `token-evm`): the parallel work is not paying for itself.
