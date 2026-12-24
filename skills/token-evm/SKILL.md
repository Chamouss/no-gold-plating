---
name: token-evm
description: Tracks an agent task's budget with earned value management (EVM), using tokens, dollars, or minutes as the currency, and says whether to continue, re-plan, or stop. Needs real numbers for the budget, the plan, work done, and spend so far. Use when the user asks if a task is over budget or behind, how many tokens or how much money it will take to finish, whether to keep going, or asks for CV, SV, CPI, SPI, EAC, ETC, VAC, or TCPI.
license: MIT
---

# token-evm

EVM (earned value management) answers two questions with numbers: are we spending faster than we are finishing, and what will it cost to finish. For an agent the currency is tokens, dollars, or minutes. Pick one and use it for every number.

## What to produce

A three-line budget report (format at the bottom), plus a decision from the table. Nothing else.

## Step 1: collect four inputs from real data

| Symbol | Meaning | Where it comes from |
| :--- | :--- | :--- |
| **BAC** | Budget at completion | The total budget in `CHARTER.md`, or the sum of package budgets in `WBS.md` |
| **PV** | Planned value | Budget of the packages that should be done by now, per the plan |
| **EV** | Earned value | Budget of the packages that are actually done |
| **AC** | Actual cost | What was really spent so far (token counter, billing, clock) |

- EV uses the **planned** budget of done work, not what it cost.
- Count a package as done only when it meets its Definition of Done. Half-finished work earns zero (the 0/100 rule). This keeps EV honest.
- If any input is missing, ask for it. Never estimate AC or EV from memory.

## Step 2: compute

```text
CV   = EV - AC                 cost variance        negative = over budget
SV   = EV - PV                 schedule variance    negative = behind plan
CPI  = EV / AC                 cost efficiency      below 1 = over budget
SPI  = EV / PV                 schedule efficiency  below 1 = behind plan
EAC  = BAC / CPI               forecast total, if the current CPI continues (default)
EAC  = AC + (BAC - EV)         forecast total, if the overrun was a one-off
ETC  = EAC - AC                what is left to spend
VAC  = BAC - EAC               final over or under run (negative = over)
TCPI = (BAC - EV) / (BAC - AC) efficiency needed on the rest to land on BAC
```

- Use `EAC = BAC / CPI` unless you can name the one-off cause of the overrun.
- If `AC` has already reached `BAC`, TCPI to BAC is impossible: report that the budget is spent.
- SV here is in the budget currency, not in days.

## Worked example

Plan: 5 packages x 20k tokens, so BAC = 100k. By now 3 should be done, so PV = 60k. Only 2 are done, so EV = 40k. The counter says 80k spent, so AC = 80k.

```text
CV   = 40 - 80          = -40k   over budget by 40k
SV   = 40 - 60          = -20k   behind plan by 20k of work
CPI  = 40 / 80          = 0.50   each token buys half the planned work
SPI  = 40 / 60          = 0.67   two thirds of the planned pace
EAC  = 100 / 0.50       = 200k   likely total if nothing changes
ETC  = 200 - 80         = 120k   still to spend
VAC  = 100 - 200        = -100k  final overrun
TCPI = (100-40)/(100-80) = 60 / 20 = 3.0   needs 3x efficiency: not realistic
```

## Step 3: decide

| Signal | Do |
| :--- | :--- |
| CPI and SPI both 0.9 or above | Keep going |
| CPI or SPI between 0.8 and 0.9 | Keep going, name the cause in the report, check again after the next package |
| CPI below 0.8 | Stop. Check for a retry loop (the circuit breaker) or a bad estimate before spending more |
| SPI below 0.8 | Tell the human the end date will slip. Offer to cut scope or run packages in parallel (`parallel-agents`) |
| TCPI above 1.2 | The budget will not hold. Ask the human to cut scope or raise BAC. Raising BAC is a change request |
| EAC above the human's limit | Stop. Report EAC and the options before spending more |

When several rows match, follow the strictest one.

## Report format

```text
Budget: BAC 100k | PV 60k | EV 40k | AC 80k | CPI 0.50 | SPI 0.67 | EAC 200k | TCPI 3.0
Status: spending 2x plan and behind; packages 3 to 5 not done
Action: stop and ask whether to cut package 5 or raise the budget to about 200k
```

Full formula list, including the EAC variant for combined cost and schedule pressure: https://github.com/Chamouss/no-gold-plating/blob/main/docs/evm-formulas.md
