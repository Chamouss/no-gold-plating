---
name: root-cause-qc
description: Finds the root cause of a repeated failure with 5 Whys, a fishbone diagram, and Pareto analysis, then proposes one fix. Use when the same error survives 3 attempts (the circuit breaker), when a test is flaky, when bugs keep coming back, or when the user asks why something broke.
license: MIT
---

# root-cause-qc

When the circuit breaker trips, stop changing code and start asking why. This skill turns "try another tweak" into one verified fix.

## Step 1: freeze

- Stop editing. Note the last green commit.
- Write down the exact error, the command that produces it, and what you already tried (one line each).

## Step 2: 5 Whys

Ask "why" until the answer is something you can change and verify. Usually 3 to 5 levels.

```text
Problem: checkout test fails 1 in 5 runs
Why 1: the order total is sometimes off by one cent
Why 2: tax is rounded before the discount is applied
Why 3: two code paths compute tax, and one rounds early
Why 4: the second path was copied from an old helper
Root cause: duplicated tax logic with different rounding
Fix: route both paths through calculateTax(); add a regression test for the 1-cent case
```

Each "why" must be backed by evidence (a log line, a test, a debugger value). A guess is not a why.

## Step 3: fishbone (if the cause is not obvious)

Sort candidate causes into the six M's: Method, Machine, Material (data), Measurement (tests), Manpower (ownership), and Mother Nature (environment). Draw it with the fishbone template in `pm-charts`. Test the most likely bone first.

## Step 4: Pareto (if there are many defects)

Count defects by cause from `DEFECT_LOG.md`, sort descending, and fix the few causes that make up 80% of the count. Draw it with the Pareto template in `pm-charts`.

## Step 5: one fix, verified

- Propose one fix that addresses the root cause, not the symptom.
- If the fix triggers the change gate, ask first.
- Add a regression test that fails before the fix and passes after.
- Log the defect and the root cause in `DEFECT_LOG.md`.

## QA vs. QC

- **QA (quality assurance)** checks the process: linting, CI gates, review checklists. It prevents defects.
- **QC (quality control)** checks the product: running tests and inspecting output. It finds defects.

A root cause in the process (no test for rounding) needs a QA fix too, not just a code fix.
