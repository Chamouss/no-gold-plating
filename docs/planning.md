# Planning, people, and vendors

The rest of the project management toolkit, adapted for agent work. Reach for these on bigger projects; skip them for a bug fix.

## Estimation

Ask for three numbers instead of one: optimistic (O), most likely (M), pessimistic (P).

- PERT (program evaluation and review technique): `(O + 4M + P) / 6`. Triangular: `(O + M + P) / 3`. PERT standard deviation: `(P - O) / 6`.
- Example: O = 2, M = 4, P = 12 loops. PERT is 5, triangular is 6, and one standard deviation is about 1.7, so plan on 5 and expect 3 to 7 about two times in three.
- Estimate in the currency that matters: loops, tokens, minutes, or dollars.
- Analogous estimating reuses a similar past task. Parametric estimating scales a known rate (for example tokens per file). Bottom-up estimating adds up the WBS packages.

## Critical path

- The critical path is the longest chain of dependent tasks. It sets the shortest possible end date. Tasks on it normally have zero float.
- Total float (slack): `LS - ES` or `LF - EF`, where ES and EF are the earliest start and finish, and LS and LF the latest. A task with float can slip that much without moving the end date. Free float is how far it can slip without delaying the next task.
- Dependencies: FS (finish to start, the default), SS (start to start), FF (finish to finish), SF (start to finish, rare).
- **Lead:** start the next task early (overlap). **Lag:** wait before starting (for example, wait for a deploy to propagate).
- To shorten the schedule, **crash** (add resources to critical tasks, costs more) or **fast-track** (overlap tasks planned in sequence, risks rework). See the `parallel-agents` skill.
- **Resource leveling** delays work until a resource is free and can move the end date. **Resource smoothing** moves work only within float and keeps the end date.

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

Channels grow as `n(n - 1) / 2`, where n counts every person and agent. Two parties share 1 channel; four share 6; eight share 28. This is why more agents can make a project slower.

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

- **Firm fixed price (FFP):** one agreed price, so the cost risk sits with the seller. Like a flat-rate plan.
- **Cost plus (cost-reimbursable):** the buyer pays the seller's actual costs plus a fee, so the cost risk sits with the buyer. Like paying a contractor their cloud bill plus a margin.
- **Time and materials (T&M):** a fixed rate per hour or per unit, with the quantity open. Fits short or unclear scope, and the buyer carries the quantity risk. Like pay-as-you-go usage pricing.

Adding any of them is a dependency change, so it goes through the change gate.
