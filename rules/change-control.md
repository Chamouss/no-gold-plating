# Change control: the 7-step gate

Scope creep is not one big decision. It is twenty small ones nobody approved. The change gate makes every one of them visible.

Rule 4 in [AGENTS.md](../AGENTS.md) is the short form. This page is the full process, for projects that keep a `CHANGE_LOG.md`. Each change request gets an ID, `CR-n`.

## The zero gold plating rule

**Gold plating** is adding anything the requester did not ask for: an extra feature, a refactor, a new abstraction, a dependency, a rename, a reformat. It feels helpful. It is untested scope, unreviewed risk, and a bigger diff to read.

The rule: if it is not needed to meet an acceptance criterion, it does not go in the diff. Write it down instead.

## When the gate applies

Stop and run the gate before you:

- add, remove, or upgrade a dependency
- change a public API, a database schema, a config format, or the file layout
- edit a file outside the scope you were given, or more than 5 files in total (tests and files the task named do not count)
- delete code, tests, or files you did not create in this task
- change what a test expects (unless the task changes that behavior), or skip, disable, or loosen a test, lint rule, or type check, including inline ignores such as `# type: ignore` or `eslint-disable`
- touch secrets, credentials, or permissions
- do anything in production, or anything you cannot undo: deleting data, force pushing, rewriting git history

Everything else needs no permission. Do not ask before reading files, running tests, or making edits inside the scope.

When the human asks for more in the middle of a task ("oh, and can you also..."), that request is the approval. Log it, flag the impact in one line if it is large, and do it.

If no human can answer (a background job or a CI run), skip the gated step, finish the rest, and list the request in your final report.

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
2. **Analyze impact first.** One line each for scope, effort (time or tokens), and risk. Add schedule and quality when they change. Always before any code.
3. **Escalate.** Ask the human. On a big team this is a sponsor or a change control board (the group that approves changes); for an agent it is usually one person. Give the impact, a recommendation, the rollback, and the cheapest alternative.
4. **Approve or reject.** Only the human decides. Silence is not approval.
5. **Update the baseline** (the approved scope, plan, and budget). Change the scope or acceptance criteria in `CHARTER.md`, the work packages in `WBS.md`, the rows in `RTM.md`, and the status in `CHANGE_LOG.md`, in whichever of these the project uses.
6. **Communicate.** Tell anyone or any agent whose work this touches.
7. **Implement and validate.** Make the change with the rollback (backout) plan ready, then run the testing ladder.

**Emergency changes:** only a human can declare one. Make the smallest fix that stops the damage, then do steps 1, 2, 5, and 6 right after. The paperwork is delayed, never skipped.

## What a good escalation looks like

```text
Change request CR-3: add lodash for chunk()
Impact: scope +1 runtime dependency; effort ~5 min; risk: new supply chain surface
Recommendation: reject; a 4-line helper in src/paginate.ts does the same
Rollback if approved: git revert <sha>, then reinstall
Approve? (yes / no / do the 4-line helper)
```
