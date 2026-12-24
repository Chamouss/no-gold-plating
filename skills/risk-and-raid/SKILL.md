---
name: risk-and-raid
description: Logs and responds to risks, assumptions, issues, and decisions (RAID), scores risks by probability and impact, and picks a response strategy. Use when the agent notices something that could go wrong, makes an assumption, hits a blocker, parks an idea, or when the user asks about project risks.
license: MIT
---

# risk-and-raid

Noticing a problem is useful. Fixing it unasked is gold plating. Logging it is the move.

## Risk, issue, or bug?

| It is a | When | Goes in |
| :--- | :--- | :--- |
| **Risk** | It might happen in the future | `RAID_LOG.md` (or `RISK_REGISTER.md` on big projects) |
| **Issue** | It is happening now and blocks or slows work | `RAID_LOG.md`, Issues section |
| **Defect** | A test or reviewer found the product doing the wrong thing | `DEFECT_LOG.md` |
| **Assumption** | You are treating something as true without proof | `RAID_LOG.md`, Assumptions section |
| **Decision** | The human chose between options | `RAID_LOG.md`, Decisions section |
| **Parked idea** | A good improvement nobody asked for | `RAID_LOG.md`, Parked section |

## Scoring a risk

`Score = Probability (1-5) x Impact (1-5)`. 15 and up: raise it now. 8 to 14: watch it and name a trigger. Below 8: note it.

## Responses to threats (negative risks)

- **Avoid:** change the plan so the risk cannot happen (do not add the dependency).
- **Mitigate:** make it less likely or less bad (add a test, a feature flag).
- **Transfer:** move it to someone better placed (a managed service, a vendor SLA).
- **Accept:** active (set aside a reserve) or passive (deal with it if it happens).
- **Escalate:** it is above the agent's authority. Tell the human.

## Responses to opportunities (positive risks)

- **Exploit:** make sure it happens.
- **Enhance:** make it more likely or bigger.
- **Share:** bring in someone who can capture more of it.
- **Accept:** take it if it comes.
- **Escalate:** the human decides.

An opportunity outside scope is still a change request. Log it; do not grab it.

## Reserves

- **Contingency reserve:** for known risks (known unknowns). The agent may use it within the plan, for example a few extra loops for a flaky area.
- **Management reserve:** for surprises (unknown unknowns). Only the human can release it. Asking for it is a change request.

## RAID entry format

```text
| R-04 | Risk | Payment sandbox rate-limits CI | P3 x I4 = 12 | Trigger: 429 in CI | Mitigate: mock the client in unit tests | Owner: agent |
```
