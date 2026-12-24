# Planning, people, and vendors

The rest of the project management toolkit, adapted for agent work. Reach for these on bigger projects; skip them for a bug fix.

## Estimation

Ask for three numbers instead of one: optimistic (O), most likely (M), pessimistic (P).

- PERT: `(O + 4M + P) / 6`. Triangular: `(O + M + P) / 3`. Standard deviation: `(P - O) / 6`.
- Estimate in the currency that matters: loops, tokens, minutes, or dollars.

## Critical path

- The critical path is the longest chain of dependent tasks. Tasks on it have zero float.
- Float (slack): `LS - ES` or `LF - EF`. A task with float can slip that much without moving the end date.
- Dependencies: FS (finish to start, the default), SS (start to start), FF (finish to finish), SF (start to finish, rare).
- **Lead:** start the next task early (overlap). **Lag:** wait before starting (for example, wait for a deploy to propagate).

Draw it with the Gantt template in the `pm-charts` skill.

## RACI

For each task, name who is **R**esponsible (does it), **A**ccountable (owns the outcome), **C**onsulted, and **I**nformed.

The one hard rule: **exactly one Accountable per task.** Two owners means no owner, and two agents means a merge conflict.

## Stakeholders

Sort people by power and interest:

| | Low interest | High interest |
| :--- | :--- | :--- |
| **High power** | Keep satisfied | Manage closely |
| **Low power** | Monitor | Keep informed |

For a solo developer working with agents, the "stakeholders" are often just you, your users, and the platform you ship to (an app store, a cloud provider). It still helps to write down what each one expects.

## Communication overhead

Channels grow as `n(n - 1) / 2`. Two agents share 1 channel; eight agents share 28. This is why more agents can make a project slower.

## Procurement, for dependencies and services

Treat every new package, API, MCP server, or SaaS tool as a small procurement:

| Term | Agent-world meaning |
| :--- | :--- |
| **RFI** (request for information) | Read the docs, issues, and changelog |
| **RFQ** (request for quote) | Check the pricing page and usage limits |
| **RFP** (request for proposal) | Compare two or three options against your criteria |
| **SOW** (statement of work) | The exact job the dependency must do for you |
| **SLA** (service level agreement) | Uptime, rate limits, support, deprecation policy |

Contract types as a risk lens:

- **Fixed price:** risk sits with the seller. Like a flat-rate plan.
- **Cost plus:** risk sits with the buyer. Like usage-based pricing that grows with your traffic.
- **Time and materials:** fits short or unclear scope. Like pay-as-you-go while you prototype.

Adding any of them is a dependency change, so it goes through the change gate.
