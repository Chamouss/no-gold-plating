---
name: risk-and-raid
description: Logs risks, assumptions, issues, decisions, and parked ideas in a RAID log, scores each risk by probability x impact, and picks a response (avoid, mitigate, transfer, accept, escalate; or exploit, enhance, share for opportunities). Use when the agent notices something that could go wrong, makes an assumption, hits a blocker, finds an out-of-scope improvement, or when the user asks about project risks, a risk register, or contingency.
license: MIT
---

# risk-and-raid

Noticing a problem is useful. Fixing it unasked is gold plating. Logging it is the move.

RAID stands for risks, assumptions, issues, and decisions. This repo adds parked ideas to the same log.

## What to produce

One row per item in `RAID_LOG.md` (or in your reply if the project has no log), using the IDs below. Tell the human about anything scored 15 or more right away.

## Classify it

| It is a | When | ID | Goes in |
| :--- | :--- | :--- | :--- |
| **Risk** | It might happen in the future | `R-n` | `RAID_LOG.md` Risks (or `RISK_REGISTER.md` on large projects) |
| **Assumption** | You are treating something as true without proof | `A-n` | `RAID_LOG.md` Assumptions |
| **Issue** | It is happening now and blocks or slows work | `I-n` | `RAID_LOG.md` Issues |
| **Decision** | The human chose between options | `D-n` | `RAID_LOG.md` Decisions |
| **Parked idea** | A good improvement nobody asked for | `P-n` | `RAID_LOG.md` Parked |
| **Defect** | A test or reviewer found the product doing the wrong thing | `BUG-n` | `DEFECT_LOG.md` |

A risk that happens becomes an issue: close the `R-n` and open an `I-n` that points to it.

## Score a risk

`Score = Probability (1-5) x Impact (1-5)`

| Score | Do |
| :--- | :--- |
| 15 to 25 | Raise it with the human now |
| 8 to 14 | Watch it and name a trigger (the sign it is happening) |
| 1 to 7 | Note it |

## Pick a response

For threats (negative risks):

- **Avoid:** change the plan so it cannot happen (do not add the dependency).
- **Mitigate:** make it less likely or less bad (add a test, a feature flag).
- **Transfer:** move the impact to someone better placed (a managed service, a vendor SLA).
- **Accept:** active (set aside a reserve) or passive (deal with it if it happens).
- **Escalate:** it is outside the agent's authority. Tell the human.

For opportunities (positive risks):

- **Exploit:** make sure it happens.
- **Enhance:** make it more likely or bigger.
- **Share:** bring in someone who can capture more of it.
- **Accept:** take it if it comes.
- **Escalate:** the human decides.

An opportunity outside scope is still a change request. Log it; do not grab it.

## Reserves

- **Contingency reserve:** for identified risks (known unknowns). Part of the plan. The agent may use it as planned, for example a few extra loops for a known flaky area.
- **Management reserve:** for surprises (unknown unknowns). Not part of the plan. Only the human can release it, and asking for it is a change request.

## Entry format

Match the columns of the RAID log template (https://github.com/Chamouss/no-gold-plating/blob/main/templates/RAID_LOG.md):

| ID | Risk | P (1-5) | I (1-5) | Score | Trigger | Response | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R-4 | Payment sandbox rate-limits CI | 3 | 4 | 12 | HTTP 429 in CI | Mitigate: mock the client in unit tests | agent |
