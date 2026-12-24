# Methodology router: pick the right way to run the work

Do not run a two-line bug fix like a waterfall project, and do not run a regulated migration like a hackathon. Pick the method from the shape of the work.

```mermaid
flowchart TD
    S["What kind of work?"] --> Q1{"Requirements fixed,<br/>clear, or regulated?"}
    Q1 -->|yes| W["Waterfall"]
    Q1 -->|no| Q2{"Stream of small,<br/>independent items?"}
    Q2 -->|yes| K["Kanban"]
    Q2 -->|no| Q3{"Fixed core with an<br/>evolving edge?"}
    Q3 -->|yes| H["Hybrid"]
    Q3 -->|no| A["Agile / Scrum"]
```

| Method | Use when | How the agent works |
| :--- | :--- | :--- |
| **Waterfall** | Fixed scope, compliance, migrations, anything where a late change is expensive | Full charter and WBS (work breakdown structure) first. Phase gates: sign-off before each next phase. Every change through the gate. |
| **Agile / Scrum** | A goal that is clear but whose details will be discovered | Short iterations (a session, a day, or 1 to 4 weeks). User stories that pass INVEST (below). A [Definition of Ready and Done](scope-guard.md#definition-of-ready-dor) on every story. |
| **Kanban** | Bug fixes, maintenance, support queues | `TASK_BOARD.md` with strict WIP (work in progress) limits. Pull one item, finish it, pull the next. |
| **Hybrid** | A fixed core with an evolving edge | Waterfall for the core (schema, API contract), Agile for the UI and polish. |

## INVEST user stories

A good story is **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, and **T**estable. If a story fails "Small" or "Testable", split it before an agent touches it.

## Default

If you cannot tell, use **Kanban with a WIP limit of 1**. It is the safest default for a single agent: one thing at a time, finished and verified.
