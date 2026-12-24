---
name: qa-and-cicd
description: Picks which tests to run for a given change (unit, smoke, regression, performance, stress, user acceptance) and sets KPIs and OKRs for quality. Use after any code change, before claiming a task is done, before a release, or when the user asks what to test, how to verify a change, or how to measure quality.
license: MIT
---

# qa-and-cicd

Run the tests that match the change. Not fewer (you miss breakage), not all of them every time (you burn time and tokens).

## The testing ladder

| You just... | Run | Why |
| :--- | :--- | :--- |
| Added or edited a function, class, or module | **Unit** tests for it | Proves the piece works alone |
| Built or merged | **Smoke** test | Proves it starts and the main paths work |
| Fixed a bug, refactored, or changed a feature | **Regression** suite for the touched area | Proves you did not break what worked |
| Changed an API, a query, or a heavy UI | **Performance** check, before and after | Catches slowdowns early |
| Are about to launch a critical service | **Stress** test (ask first) | Finds the breaking point |
| Are about to sign off | **UAT** (user acceptance testing) | The human checks it against the charter |

Climb only as high as the change needs. Always show the real output.

## Bug fix protocol

1. Write a test that reproduces the bug. Run it and show it failing.
2. Fix the bug.
3. Run the new test and show it passing.
4. Run the regression suite for the area.

## Verification vs. validation

- **Verification:** did we build it right? Specs and tests pass.
- **Validation:** did we build the right thing? It meets the acceptance criteria, confirmed by the human (UAT).

An agent can verify. Only the human can validate.

## Never

- skip, delete, or `.skip()` a failing test to get green
- loosen an assertion so it passes
- mark a task done with tests "not run" unless you say so plainly and why

All three trigger the change gate.

## KPIs and OKRs

Pair an outcome goal (OKR) with numbers you can measure (KPIs).

```text
Objective: releases stop breaking checkout
  KR1: zero checkout regressions in the next 4 releases
  KR2: regression suite runs on every PR
KPIs: escaped defects per release, CI pass rate, mean time to restore
```

## Audits and the warranty period

- Schedule periodic reviews of code, security, and docs. Log findings in `DEFECT_LOG.md` or `RAID_LOG.md`.
- After launch, keep a **warranty period** (for example, 7 to 14 days) of closer monitoring. Regressions found in this window go straight to the top of the queue.
