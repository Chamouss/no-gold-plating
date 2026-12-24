# EVM and estimation formulas

A one-page reference. The `token-evm` skill shows how to use these with an agent's token budget.

## Earned value

| Formula | Name | Read it as |
| :--- | :--- | :--- |
| `CV = EV - AC` | Cost variance | Negative: over budget |
| `SV = EV - PV` | Schedule variance | Negative: behind schedule |
| `CPI = EV / AC` | Cost performance index | Below 1: over budget |
| `SPI = EV / PV` | Schedule performance index | Below 1: behind schedule |
| `EAC = BAC / CPI` | Estimate at completion (typical) | Current efficiency continues |
| `EAC = AC + (BAC - EV)` | Estimate at completion (atypical) | The overrun was a one-off |
| `EAC = AC + (BAC - EV) / (CPI x SPI)` | Estimate at completion (both) | Cost and schedule pressure both continue |
| `ETC = EAC - AC` | Estimate to complete | What is left to spend |
| `VAC = BAC - EAC` | Variance at completion | Negative: final overrun |
| `TCPI = (BAC - EV) / (BAC - AC)` | To-complete performance index | Efficiency needed to finish on budget |

Terms: **BAC** budget at completion, **PV** planned value, **EV** earned value, **AC** actual cost.

## Estimation

| Formula | Name |
| :--- | :--- |
| `(O + 4M + P) / 6` | PERT (beta) estimate |
| `(O + M + P) / 3` | Triangular estimate |
| `(P - O) / 6` | PERT standard deviation |

**O** optimistic, **M** most likely, **P** pessimistic.

## Schedule

| Formula | Name |
| :--- | :--- |
| `Float = LS - ES` or `LF - EF` | Total float (slack) |
| Float = 0 | The task is on the critical path |

**ES/EF** early start and finish, **LS/LF** late start and finish.

## Communication

| Formula | Name |
| :--- | :--- |
| `n(n - 1) / 2` | Communication channels between n people or agents |

## Risk

| Formula | Name |
| :--- | :--- |
| `P x I` | Risk score (probability x impact, each 1 to 5) |
| `P x impact in $` | Expected monetary value (EMV) |

## Finance

| Formula | Name |
| :--- | :--- |
| `(benefit - cost) / cost` | Return on investment (ROI) |
| `cost / benefit per period` | Payback period |
| `sum(CF_t / (1 + r)^t) - initial cost` | Net present value (NPV) |
| Rate where NPV = 0 | Internal rate of return (IRR) |
