# Change control: the 7-step gate

Scope creep is not one big decision. It is twenty small ones nobody approved. The change gate makes every one of them visible.

## The zero gold plating rule

**Gold plating** is adding anything the requester did not ask for: an extra feature, a refactor, a new abstraction, a dependency, a rename, a reformat. It feels helpful. It is untested scope, unreviewed risk, and a bigger diff to read.

The rule: if it is not needed to meet an acceptance criterion, it does not go in the diff. Write it down instead.

## When the gate applies

Stop and run the gate before you:

- add, remove, or upgrade a dependency
- change a public API, a database schema, a config format, or a file layout
- touch files outside the given scope, or more than 5 files in total
- delete code or tests you did not write in this task
- skip, disable, or weaken a test, lint rule, or type check
- do anything in production, or anything you cannot undo

A casual "oh, and can you also..." from the human still goes through the gate. It just goes fast.

## The 7 steps

```mermaid
flowchart TD
    A["1 Log the request"] --> B["2 Analyze impact"]
    B --> C["3 Escalate to the human"]
    C --> D{"4 Approve?"}
    D -->|yes| E["5 Update baseline + log"]
    D -->|no| R["Log as rejected, carry on"]
    E --> F["6 Tell everyone affected"]
    F --> G["7 Implement + validate<br/>with rollback ready"]
```

1. **Log it.** Add a row to `CHANGE_LOG.md` (or your reply): what, why, who asked.
2. **Analyze impact first.** One line each: scope, effort or tokens, schedule, quality, risk. Always before any code.
3. **Escalate.** Ask the human (the sponsor and the change control board in one person, usually). Give the impact, a recommendation, and the cheapest alternative.
4. **Approve or reject.** Only the human decides. Silence is not approval.
5. **Update the baseline.** Change `CHARTER.md` scope or acceptance criteria, `WBS.md`, and the change log status.
6. **Communicate.** Tell anyone or any agent whose work this touches.
7. **Implement and validate.** Make the change with a written rollback (backout) plan, then run the testing ladder.

**Emergency changes:** make the smallest fix that stops the damage, then do steps 1, 2, 5, and 6 right after. Never skip the paperwork, only delay it.

## What a good escalation looks like

```text
Change request CR-003: add lodash for chunk()
Impact: scope +1 dependency (70 KB), effort ~5 min, risk: new supply chain surface
Recommendation: reject; a 4-line helper in src/paginate.ts does the same
Rollback if approved: npm uninstall lodash && git revert <sha>
Approve? (yes / no / do the 4-line helper)
```
