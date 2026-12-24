---
name: gap-analysis
description: Compares the current state with the desired future state in a four-column table covering features, skills and tooling, and capacity, then lists the bridge actions. Use at the start of a project or migration, when the user asks what is missing, what it would take to get from here to there, or why an agent keeps getting stuck.
license: MIT
---

# gap-analysis

Before building, list what is missing. Many "the agent is bad at this" problems are really a missing tool, missing context, or missing capacity.

## The table

| Area | Current state | Future state | Bridge action |
| :--- | :--- | :--- | :--- |
| ... | What is true today, with evidence | What must be true when done | The smallest step that closes the gap |

Every row needs evidence in "Current state" (a file, a command output, a metric). No evidence, no row.

## The three gaps to check

### 1. Feature and functionality gap

What the product does today vs. what the charter says it must do. Each row should map to an acceptance criterion. Rows that do not are out of scope: park them.

### 2. Skills and tooling gap

What the agent needs but does not have:

- a library, CLI, or SDK
- an MCP server or API access
- domain context (a spec, a schema, a glossary, an example)
- permissions or credentials (ask, never grant yourself)

### 3. Utilization and capacity gap

- Over-allocated: one agent, file, or reviewer is the bottleneck.
- Under-used: work that could run in parallel is queued (see `agent-crashing`).
- Context: the task needs more context than fits in one session; split it.

## Example

| Area | Current state | Future state | Bridge action |
| :--- | :--- | :--- | :--- |
| Feature | Export only to JSON (`src/export.ts`) | Export to CSV (criterion AC-2) | Add `toCsv()` and a unit test |
| Tooling | No CSV library; stdlib only | CSV with quoted fields | Write a 15-line encoder (no new dependency) |
| Context | No sample of the customer's CSV format | Matches their importer | Ask the human for one sample file |
| Capacity | One agent, one session | Same | No change needed |

Bridge actions that add dependencies or scope go through the change gate.
