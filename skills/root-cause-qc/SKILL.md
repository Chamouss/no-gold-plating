---
name: root-cause-qc
description: Finds the root cause of a repeated failure with 5 Whys, a fishbone (Ishikawa) diagram, and Pareto analysis, then proposes one verified fix with a regression test. Use when the same error survives 3 attempts (the circuit breaker, three strikes), when a test is flaky, when bugs keep coming back, when the agent is going in circles, or when the user asks why something broke or for a root cause analysis.
license: MIT
---

# root-cause-qc

When the circuit breaker trips (the same error after 3 fix attempts), stop changing code and start asking why. QC stands for quality control: checking the product to find defects. This skill turns "try another tweak" into one verified fix.

## What to produce

```text
Problem: <exact error and the command that shows it>
Tried: <one line per attempt>
Whys: <the chain, each with its evidence>
Root cause: <one line>
Proposed fix: <one change> | Regression test: <name> | Needs change gate: yes / no
```

Then wait for the human's direction if the fix needs the change gate.

## Step 1: freeze

- Stop editing. Note the last green commit.
- Write down the exact error, the command that produces it, and each attempt so far (one line each).

## Step 2: 5 Whys

Ask "why" until the answer is something you can change and verify. Usually 3 to 5 levels.

```text
Problem: checkout test fails 1 in 5 runs
Why 1: the order total is sometimes off by one cent      (test log, run 4)
Why 2: tax is rounded before the discount is applied     (debugger: tax=1.235 -> 1.24)
Why 3: two code paths compute tax, and one rounds early  (grep: calculateTax, calcTaxLegacy)
Why 4: the second path was copied from an old helper     (git blame)
Root cause: duplicated tax logic with different rounding
Fix: route both paths through calculateTax(); add a regression test for the 1-cent case
```

Each "why" needs evidence: a log line, a test, a debugger value, a commit. A guess is not a why.

## Step 3: fishbone (if the cause is not obvious)

Sort candidate causes into the six M's: Method (process), Machine (tools, CI), Material (data, fixtures), Measurement (tests, assertions), Manpower (people, ownership), and Mother Nature (environment). Draw it with the fishbone template in `pm-charts`. Test the most likely bone first.

## Step 4: Pareto (if there are many defects)

Count defects by cause from `DEFECT_LOG.md`, sort descending, and fix the few causes that make up about 80% of the count. Draw it with the Pareto template in `pm-charts`.

## Step 5: one fix, verified

- Propose one fix that addresses the root cause, not the symptom.
- If the fix hits a change gate trigger, ask first.
- Add a regression test that fails before the fix and passes after. Show both runs.
- Log the defect and its root cause as `BUG-n` in `DEFECT_LOG.md`.

## QA vs. QC

- **QA (quality assurance)** checks the process: linting, CI gates, review checklists. It prevents defects.
- **QC (quality control)** checks the product: running tests and inspecting output. It finds defects.

A root cause in the process (for example, no test for rounding) needs a QA fix too, not just a code fix. Log it as `P-n` if it is out of scope.
