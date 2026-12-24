# OODA loop: execution tempo inside the baseline

John Boyd's OODA loop (Observe, Orient, Decide, Act) is about getting through the cycle faster than the situation changes. Boyd saw Orient as the step that matters most: it is where you match what you see against what you know. For a coding agent, what it knows is the scope. Speed only helps if every cycle stays inside that scope and ends with proof.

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
- `git status` and `git diff`, so you know what is already changed
- The file and function you are about to change, opened, not remembered
- `STATUS_REPORT.md` and `RAID_LOG.md` (risks, assumptions, issues, decisions), if they exist

**Guardrail:** no edits in this step. If you have not read it, you do not know it.

## 2. Orient

Compare what you saw with the baseline: the approved scope and acceptance criteria.

- Is this inside the scope in `CHARTER.md` or the task you were given?
- Which acceptance criterion does it move forward? If the task gave none, write 1 to 3 checkable ones now.
- Did you notice anything else that is wrong or could be better?

**Guardrail:** anything that does not serve an acceptance criterion gets one line in `RAID_LOG.md` as a parked idea `P-n` (or the "Not done" line of your report) and is left alone for now. Noticing is good. Fixing it unasked is gold plating.

## 3. Decide

Commit to exactly one minimal action.

- Write the action in one sentence.
- If undoing it takes more than reverting the diff, write the rollback too.
- Check the [change gate triggers](change-control.md#when-the-gate-applies). If any apply, stop and ask.

**Guardrail:** no plan, no edit. For releases, also name the deployment strategy (see [devsecops-cicd.md](devsecops-cicd.md)).

## 4. Act

- Make the change.
- Run the checks that match it (see the testing ladder in [AGENTS.md](../AGENTS.md#testing-ladder)).
- Update `STATUS_REPORT.md` if the project keeps one.
- Loop back to Observe and read the new output.

**Guardrail:** never report success without real test output from this loop.

## The circuit breaker

Agents burn the most tokens when they retry the same failing idea with small variations.

| Signal | Action |
| :--- | :--- |
| Same error (same failing test or message) after **3** fix attempts | Stop editing. Run 5 Whys: ask "why?" with evidence until you reach a cause you can fix (see [root-cause-qc](../skills/root-cause-qc/SKILL.md)). Report the root cause and what you tried, and ask. |
| Fix for A breaks B, then fix for B breaks A | Stop. You are oscillating. Revert to the last green state and ask. |
| Diff keeps growing but tests are not getting greener | Stop. Revert, then shrink the plan. |

Three strikes is a hard limit. The separate "rule of seven" (seven points in a row on one side of the mean) is a control chart signal for spotting a trend across many runs. It is not a retry budget.
