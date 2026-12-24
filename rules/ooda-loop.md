# OODA loop: execution tempo inside the baseline

John Boyd's OODA loop (Observe, Orient, Decide, Act) is about cycling faster than the problem changes. For a coding agent, fast only helps if every cycle stays inside the scope and ends with proof.

```mermaid
flowchart LR
    O["1 Observe<br/>logs, diffs, tests"] --> Or["2 Orient<br/>scope, criteria, RAID"]
    Or --> D["3 Decide<br/>one action + rollback"]
    D -->|gate trigger| G{{"Change gate<br/>ask the human"}}
    D --> A["4 Act<br/>smallest change, run tests"]
    A -->|verify and loop| O
    A -->|same error 3x| B["Circuit breaker<br/>stop, 5 Whys, ask"]
```

## 1. Observe

Read the actual state before touching anything.

- The failing test output or error log, in full
- `git status` and `git diff`
- The file and function you are about to change
- `STATUS_REPORT.md` and `RAID_LOG.md`, if they exist

**Guardrail:** no edits in this step. If you have not read it, you do not know it.

## 2. Orient

Compare what you saw with the baseline.

- Is this inside the scope in `CHARTER.md` (or the task you were given)?
- Which acceptance criterion does it move forward?
- Did you notice anything else that is wrong or could be better?

**Guardrail:** anything that does not serve an acceptance criterion gets one line in `RAID_LOG.md` and is ignored for now. Noticing is good. Fixing it unasked is gold plating.

## 3. Decide

Commit to exactly one minimal action.

- Write the action in one sentence.
- Write the rollback in one sentence.
- Check the [change gate triggers](change-control.md#when-the-gate-applies). If any apply, stop and ask.

**Guardrail:** no plan, no edit. For releases, also name the deployment strategy (see [devsecops-cicd.md](devsecops-cicd.md)).

## 4. Act

- Make the change.
- Run the tests that match it (see the testing ladder in [AGENTS.md](../AGENTS.md#testing-ladder)).
- Update `STATUS_REPORT.md` or your running notes.
- Loop back to Observe and read the new output.

**Guardrail:** never report success without real test output from this loop.

## The circuit breaker

Agents burn the most tokens when they retry the same failing idea with small variations.

| Signal | Action |
| :--- | :--- |
| Same error after **3** attempts | Stop editing. Run 5 Whys (see [root-cause-qc](../skills/root-cause-qc/SKILL.md)). Report the root cause and ask. |
| Fix for A breaks B, then fix for B breaks A | Stop. You are oscillating. Revert to the last green state and ask. |
| Diff keeps growing but tests are not getting greener | Stop. Revert, then shrink the plan. |

Three strikes is a hard limit. The separate "rule of seven" (seven points in a row on one side of the mean) is a control chart signal for spotting a trend across many runs. It is not a retry budget.
