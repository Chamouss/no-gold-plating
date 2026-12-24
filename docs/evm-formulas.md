# EVM and estimation formulas

EVM (earned value management) compares the work you planned, the work you finished, and what you spent.

A one-page reference. The `token-evm` skill shows how to use these with an agent's token budget. Every formula works with tokens, dollars, or minutes, as long as you use one currency throughout.

## Earned value

Terms: **BAC** budget at completion, **PV** planned value, **EV** earned value (the planned budget of the work actually done), **AC** actual cost.

| Formula | Name | Read it as |
| :--- | :--- | :--- |
| `CV = EV - AC` | Cost variance | Negative: over budget |
| `SV = EV - PV` | Schedule variance | Negative: behind schedule (in budget units, not days) |
| `CPI = EV / AC` | Cost performance index | Below 1: over budget |
| `SPI = EV / PV` | Schedule performance index | Below 1: behind schedule |
| `EAC = BAC / CPI` | Estimate at completion (typical) | Current cost efficiency continues. The usual default |
| `EAC = AC + (BAC - EV)` | Estimate at completion (atypical) | The overrun was a one-off; the rest goes to plan |
| `EAC = AC + (BAC - EV) / (CPI x SPI)` | Estimate at completion (cost and schedule) | Both cost and schedule pressure continue |
| `EAC = AC + bottom-up ETC` | Estimate at completion (re-estimate) | The original plan is no longer valid |
| `ETC = EAC - AC` | Estimate to complete | What is left to spend |
| `VAC = BAC - EAC` | Variance at completion | Negative: final overrun |
| `TCPI = (BAC - EV) / (BAC - AC)` | To-complete performance index (to BAC) | Efficiency needed on the rest to finish on budget |
| `TCPI = (BAC - EV) / (EAC - AC)` | To-complete performance index (to EAC) | Efficiency needed to hit a new, approved EAC |

A TCPI above 1 means the rest of the work must go better than it has so far. Above about 1.1 to 1.2, that rarely happens.

Example: BAC 100, PV 60, EV 40, AC 80 gives CV -40, SV -20, CPI 0.50, SPI 0.67, EAC 200, ETC 120, VAC -100, TCPI 3.0.

## Estimation

**O** optimistic, **M** most likely, **P** pessimistic.

| Formula | Name |
| :--- | :--- |
| `(O + 4M + P) / 6` | PERT (beta) estimate, weights the most likely value |
| `(O + M + P) / 3` | Triangular estimate, a simple average |
| `(P - O) / 6` | PERT standard deviation (one sigma) |
| `((P - O) / 6)^2` | PERT variance. For a chain of tasks, add variances, then take the square root |

Example: O = 2, M = 4, P = 12 loops. PERT = (2 + 16 + 12) / 6 = 5. Triangular = 18 / 3 = 6. Sigma = 10 / 6 = about 1.7. Assuming a roughly normal spread, about 68% of outcomes fall within 1 sigma (3.3 to 6.7) and about 95% within 2 sigma (1.7 to 8.3).

## Schedule

**ES/EF** early start and finish, **LS/LF** late start and finish.

| Formula | Name |
| :--- | :--- |
| `Total float = LS - ES = LF - EF` | How far a task can slip without moving the end date |
| `Free float = ES of next task - EF of this task` | How far a task can slip without delaying its successor |
| Lowest total float (normally 0) | The task is on the critical path |

Negative float means the plan already misses its deadline.

Dependency types: **FS** finish to start (the default), **SS** start to start, **FF** finish to finish, **SF** start to finish (rare). **Lag** adds a wait between tasks. **Lead** lets the next task start early (a negative lag).

## Communication

| Formula | Name |
| :--- | :--- |
| `n(n - 1) / 2` | Communication channels between n people or agents |

Count the human too. Three agents plus one human is n = 4, so 6 channels.

## Risk

| Formula | Name |
| :--- | :--- |
| `P x I` | Risk score (probability and impact, each rated 1 to 5) |
| `probability (%) x impact ($)` | Expected monetary value (EMV). Threats are negative, opportunities positive |

Example: a 20% chance of a $500 overage has an EMV of -$100. Add the EMVs of all risks to size a contingency reserve.

## Finance

| Formula | Name | Read it as |
| :--- | :--- | :--- |
| `(benefit - cost) / cost` | Return on investment (ROI) | Above 0: it pays back more than it costs |
| `cost / benefit per period` | Payback period | Shorter is better. Assumes even benefit each period |
| `sum of CF_t / (1 + r)^t for t = 1..n, minus the upfront cost` | Net present value (NPV) | Above 0: worth doing at discount rate r |
| Rate r where NPV = 0 | Internal rate of return (IRR) | Higher is better. Compare with your required rate |
