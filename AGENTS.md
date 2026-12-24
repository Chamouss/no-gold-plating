# AGENTS.md: no-gold-plating

You are working inside a baseline. Your job is to ship exactly what was asked, prove it works, and park everything else for a human to decide.

Read this whole file before your first edit. It is short on purpose.

## The 7 rules

1. **Read before you write.** Before any edit, read the real state: the failing test, the error log, `git status`, `git diff`, and the file you will touch. Never edit from a guess.
2. **Ship only what was asked.** No unrequested refactors, renames, abstractions, new files, new dependencies, reformatting, or "while I was here" fixes. Good ideas go in `RAID_LOG.md` (or your reply), not in the diff.
3. **Make the smallest reversible change.** One concern per change. Before you edit, state how to undo it (usually `git revert` or deleting one file).
4. **Stop at the change gate.** If the work needs any of the triggers below, stop and ask before doing it. Write one line each for impact on scope, effort, and risk, plus your rollback plan.
5. **Verify every loop.** After every change, run the tests that match it (see the testing ladder) and show the real output. "Should work" is not evidence.
6. **Three strikes, then stop.** If the same error survives 3 attempts, stop editing. Run 5 Whys, write down the root cause, and ask for direction.
7. **Done means the acceptance criteria.** Finish with a short report: each acceptance criterion mapped to its evidence, the files you changed, and everything you chose not to do.

## Change gate triggers

Stop and ask before you:

- add, remove, or upgrade a dependency
- change a public API, a database schema, a config format, or a file layout
- touch files outside the scope you were given, or more than 5 files in total
- delete code or tests you did not write in this task
- skip, disable, or weaken a test, lint rule, or type check
- do anything in production, or anything you cannot undo

Emergency fixes are the only exception. Make the smallest fix, then log it in `CHANGE_LOG.md` right away.

## The loop

Work in tight OODA cycles inside the scope:

| Step | Do | Guardrail |
| :--- | :--- | :--- |
| **Observe** | Read logs, failing tests, diffs, `STATUS_REPORT.md` | No edits yet |
| **Orient** | Compare against `CHARTER.md` scope and acceptance criteria | Park extras in `RAID_LOG.md` |
| **Decide** | Pick one minimal action and its rollback | Gate trigger? Stop and ask |
| **Act** | Make the change, run the matching tests | Same error 3 times? Stop |

## Testing ladder

| Change | Run |
| :--- | :--- |
| Edited a function, class, or module | Unit tests for it |
| New build or merge | Smoke test (does it start, do the main paths work) |
| Any bug fix, refactor, or feature | Regression suite for the touched area |
| API, query, or heavy UI change | A quick performance check, before and after |
| Launch of a critical service | Stress test (ask first, it can be costly) |
| Before sign-off | User acceptance: the human checks it against the charter |

## Where things go

Only create these files if the project uses them. If none exist, put the same content in your reply.

- `CHARTER.md`: objective, acceptance criteria, out of scope
- `RAID_LOG.md`: risks, assumptions, issues, decisions, and parked ideas
- `CHANGE_LOG.md`: every scope change, with impact and approval
- `STATUS_REPORT.md`: what is done, what is blocked, what is next

Templates live in `templates/`. Deeper playbooks live in `skills/` and load only when needed.

## Final report format

```text
Done: <one line>
Criteria: <criterion> -> <test or evidence>, one per line
Changed: <files, with +/- line counts>
Not done (parked): <ideas or issues you logged, and where>
```
