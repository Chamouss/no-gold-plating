---
name: gap-analysis
description: Compares the current state with the desired future state in a four-column table (area, current, future, bridge action) across features, skills and tooling, and capacity, with evidence for every row. Use at the start of a project or migration, when the user asks what is missing or what it would take to get from here to there, or when an agent keeps getting stuck and the cause may be a missing tool, context, or permission.
license: MIT
---

# gap-analysis

Before building, list what is missing. Many "the agent is bad at this" problems are really a missing tool, missing context, or missing capacity.

## What to produce

One table, then a one-line list of bridge actions that need the change gate.

| Area | Current state | Future state | Bridge action |
| :--- | :--- | :--- | :--- |
| ... | What is true today, with evidence | What must be true when done | The smallest step that closes the gap |

- Every row needs evidence in "Current state": a file, a command output, or a metric. No evidence, no row.
- Every "Future state" should trace to an acceptance criterion (`AC-n`). A row that does not is out of scope: park it as `P-n` in `RAID_LOG.md`.
- Bridge actions that add dependencies, permissions, or scope go through the change gate.

## The three gaps to check

### 1. Feature and functionality

What the product does today vs. what the charter says it must do.

### 2. Skills and tooling

What the agent needs but does not have:

- a library, CLI, or SDK
- an MCP server or API access
- domain context: a spec, a schema, a glossary, an example
- permissions or credentials (ask for them; never grant them to yourself)

### 3. Utilization and capacity

- Over-allocated: one agent, file, or reviewer is the bottleneck.
- Under-used: work that could run in parallel is queued (see `parallel-agents`).
- Context: the task needs more context than fits in one session, so split it.

## Example

| Area | Current state | Future state | Bridge action |
| :--- | :--- | :--- | :--- |
| Feature | Export only to JSON (`src/export.ts`) | Export to CSV (AC-2) | Add `toCsv()` and a unit test |
| Tooling | No CSV library in `package.json` | CSV with quoted fields | Write a small encoder, no new dependency |
| Context | No sample of the customer's CSV format | Output matches their importer | Ask the human for one sample file |
| Capacity | One agent, one session | Same | No change needed |

Needs the change gate: none.
