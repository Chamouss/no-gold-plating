---
name: token-evm
description: Tracks an agent task's budget with earned value management (EVM) using tokens, cost, or time as the currency. Use when the user asks whether a task is over budget, how many tokens it will take to finish, whether to keep going or stop, or for CPI, SPI, EAC, or TCPI.
license: MIT
---

# token-evm

Earned value management answers two questions with numbers: are we spending faster than we are finishing, and what will it cost to finish. For agents, the currency is usually tokens (or dollars, or minutes).

## Inputs (all from real data, never guessed)

| Symbol | Meaning | Agent version |
| :--- | :--- | :--- |
| **BAC** | Budget at completion | Total tokens planned for the task |
| **PV** | Planned value | Tokens planned for the work that should be done by now |
| **EV** | Earned value | Planned tokens of the work actually done (done packages x their budget) |
| **AC** | Actual cost | Tokens actually spent so far |

Count EV only for packages that meet their Definition of Done. Half-finished work earns zero.

## Formulas

```text
CV  = EV - AC            cost variance       (negative = over budget)
SV  = EV - PV            schedule variance   (negative = behind)
CPI = EV / AC            cost efficiency     (below 1 = over budget)
SPI = EV / PV            schedule efficiency (below 1 = behind)
EAC = BAC / CPI          estimate at completion, if current efficiency continues
EAC = AC + (BAC - EV)    estimate at completion, if the overrun was a one-off
ETC = EAC - AC           estimate to complete
VAC = BAC - EAC          variance at completion
TCPI = (BAC - EV) / (BAC - AC)   efficiency needed on the remaining work to hit BAC
```

## Example

Plan: 5 packages x 20k tokens, so BAC = 100k. By now 3 should be done (PV = 60k). 2 are done (EV = 40k). Spent so far: 80k (AC).

```text
CPI  = 40 / 80   = 0.50   spending twice the plan
SPI  = 40 / 60   = 0.67   behind schedule
EAC  = 100 / 0.5 = 200k   likely total if nothing changes
TCPI = 60 / 20   = 3.0    would need 3x efficiency to land on budget: not realistic
```

## Decision rules

| Signal | Do |
| :--- | :--- |
| CPI and SPI at or above 0.9 | Keep going |
| CPI below 0.8 | Stop and check for a loop (circuit breaker) or a bad estimate |
| TCPI above 1.2 | The budget will not hold. Ask the human: cut scope or raise BAC (this is a change request) |
| EAC above the human's limit | Stop. Report EAC and options before spending more |

## Report format

```text
Budget: BAC 100k | EV 40k | AC 80k | CPI 0.50 | SPI 0.67 | EAC 200k
Status: spending 2x plan; packages 3-5 are the risky ones
Action: stop and ask whether to cut package 5 or raise the budget
```
