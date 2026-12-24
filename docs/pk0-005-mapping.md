# Where the ideas come from

no-gold-plating borrows from two places: the project management body of knowledge covered by the CompTIA Project+ exam (PK0-005), and John Boyd's OODA loop. This page maps each idea to where it lives in this repo.

> This project is independent. It is not affiliated with, endorsed by, or sponsored by CompTIA. CompTIA and Project+ are trademarks of CompTIA, Inc. Nothing here is exam material or a study guide.

## Project management concepts

| Concept | What it means for an agent | Where |
| :--- | :--- | :--- |
| Charter, scope statement | A written objective, acceptance criteria, and out-of-scope list | [templates/CHARTER.md](../templates/CHARTER.md) |
| Scope creep and gold plating | Unapproved additions from the requester or the agent | [rules/scope-guard.md](../rules/scope-guard.md) |
| Work breakdown structure | Packages of 1 to 5 files with one testable outcome | [templates/WBS.md](../templates/WBS.md) |
| Change control process | Log, analyze, escalate, decide, update, communicate, implement | [rules/change-control.md](../rules/change-control.md) |
| Requirements traceability | Requirement to file to test | [templates/RTM.md](../templates/RTM.md) |
| Methodologies | Waterfall, Agile, Kanban, Hybrid, picked by the shape of the work | [rules/methodology-router.md](../rules/methodology-router.md) |
| Earned value management | Token budgets with CPI, SPI, EAC, TCPI | [skills/token-evm](../skills/token-evm/SKILL.md), [docs/evm-formulas.md](evm-formulas.md) |
| Schedule compression | Crashing and fast-tracking with parallel agents | [skills/agent-crashing](../skills/agent-crashing/SKILL.md) |
| Risk management | Scoring, threat and opportunity responses, reserves | [skills/risk-and-raid](../skills/risk-and-raid/SKILL.md) |
| Quality tools | Pareto, control charts, fishbone, 5 Whys | [skills/root-cause-qc](../skills/root-cause-qc/SKILL.md), [skills/pm-charts](../skills/pm-charts/SKILL.md) |
| Testing and QA vs. QC | The testing ladder; verification vs. validation | [skills/qa-and-cicd](../skills/qa-and-cicd/SKILL.md) |
| Discovery, business case | ROI, NPV, payback, make vs. buy | [skills/feasibility-check](../skills/feasibility-check/SKILL.md) |
| Gap analysis | Current vs. future state, bridge actions | [skills/gap-analysis](../skills/gap-analysis/SKILL.md) |
| Estimation, critical path, RACI, stakeholders, procurement | Planning on bigger projects | [docs/planning.md](planning.md) |
| DevOps, deployment strategies, change windows | Pipeline discipline and safe releases | [rules/devsecops-cicd.md](../rules/devsecops-cicd.md) |
| Governance, data classification | Environments, least privilege, audit trail | [rules/governance.md](../rules/governance.md) |
| Closing | Sign-off, warranty, lessons learned, archive | [skills/closeout](../skills/closeout/SKILL.md) |

## The OODA loop

John Boyd, a US Air Force colonel and military strategist, described decision-making as a loop of Observe, Orient, Decide, Act. The side that cycles faster, with better orientation, wins. Here it sets the tempo of every change: read the real state, compare it with the baseline, choose one action, act and verify. See [rules/ooda-loop.md](../rules/ooda-loop.md).

## Why combine them

- Project management without OODA turns into paperwork that stalls the agent.
- OODA without project management is fast in the wrong direction: scope creep at full speed.
- Together: the agent moves quickly, but only inside the scope, and every loop ends with proof.
