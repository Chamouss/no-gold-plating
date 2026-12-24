---
name: qa-and-cicd
description: Picks which tests to run for a given change (unit, regression, smoke, benchmark, stress, user acceptance), runs the bug-fix protocol (failing test first), and sets quality KPIs and OKRs. Use after any code change, before claiming a task is done, before a release or merge, when CI fails, or when the user asks what to test, how to verify a change, or how to measure quality.
license: MIT
---

# qa-and-cicd

Run the tests that match the change. Not fewer (you miss breakage), and not everything every time (you burn time and tokens).

## What to produce

After every change, a test line with the real output behind it:

```text
Tests: <command> -> <passed>/<total>, <failed> failed   (output shown above)
Not run: <test level> because <reason>   (only if something was skipped)
```

## The testing ladder

This is the same ladder as in `AGENTS.md`, with the reason for each rung. Use the project's own test commands.

| You just... | Run | Why |
| :--- | :--- | :--- |
| Made any edit | **Unit** tests for the code you touched, plus lint and type check if the project has them | Proves the piece works alone |
| Fixed a bug | A test that **fails before** the fix and passes after, then the **regression** tests for that area | Proves the fix is real and nothing else broke |
| Added a feature or refactored | **Regression** tests for the touched area | Proves you did not break what worked |
| Changed a dependency, the build, or merged | **Smoke** test: it builds, starts, and the main path works | Catches "it does not even start" |
| Changed an API, a query, or a hot path | The project's **benchmark**, before and after, if it has one | Catches slowdowns early |
| Are about to launch a critical service | **Stress** test (ask first: it can be costly) | Finds the breaking point |
| Are about to sign off | **UAT** (user acceptance testing) | The human checks it against the acceptance criteria |

Run every row that matches the change, and no more. Most changes match one or two rows.

## Bug fix protocol

1. Write a test that reproduces the bug. Run it and show it failing.
2. Fix the bug.
3. Run the new test and show it passing.
4. Run the regression suite for the area.
5. Log it as `BUG-n` in `DEFECT_LOG.md` if the project keeps one.

## Verification vs. validation

- **Verification:** did we build it right? Specs and tests pass.
- **Validation:** did we build the right thing? It meets the acceptance criteria, confirmed by the human (UAT).

An agent can verify. Only the human can validate.

## Never, without asking first

- skip, delete, or `.skip()` a failing test to get green
- loosen an assertion, or change what a test expects, so it passes (unless the task changes that behavior)
- disable a lint rule, type check, or CI step, including inline ignores such as `# type: ignore`
- special-case the code so one test passes

Each of these is a change gate trigger. Also never report a task as done with tests not run, unless you say so plainly and why.

## KPIs and OKRs

An OKR (objective and key results) is one outcome goal with a few measurable results. A KPI (key performance indicator) is a number you track over time. Pair them, and only set targets the human agrees to.

```text
Objective: releases stop breaking checkout
  KR1: zero checkout regressions in the next 4 releases
  KR2: regression suite runs on every PR
KPIs: escaped defects per release, CI pass rate, mean time to restore
```

## Audits and the warranty period

- Schedule periodic reviews of code, security, and docs. Log findings as `BUG-n` in `DEFECT_LOG.md` or `R-n` / `I-n` in `RAID_LOG.md`.
- After launch, keep a **warranty period** (for example 7 to 14 days) of closer monitoring. Regressions found in this window go to the top of the queue.
