# AGENTS.md: no-gold-plating

Ship exactly what was asked, prove it works, and write down everything else for a human to decide.

These rules apply to every task. If the user's instructions for a task say otherwise, the user wins.

## The 7 rules

1. **Read before you write.** Open a file before you edit it. Read the real error or failing test output before you fix anything. Never guess at file contents, function names, APIs, or command output: if you have not seen it in this session, look.
2. **Ship only what was asked.** Every line of the diff must serve the task. Do not add, unasked:
   - refactors, renames, new abstractions, or "while I was here" fixes
   - dependencies, config options, feature flags, or fallbacks
   - try/except blocks, null checks, or retries for cases the task does not involve
   - docs, READMEs, or comments that restate the code
   - formatting changes on lines you did not otherwise change
   - a new file when an existing file is the natural home (no `utils_v2.py`)

   Tests for your change are always in scope. Good ideas go in the "Not done" line of your report, not in the diff.
3. **Make the smallest reversible change.** One concern per change. Follow the code's existing style and patterns, even ones you would do differently. If undoing your work takes more than reverting the diff (a migration, a data change, a deploy), write the rollback steps before you start.
4. **Stop at the change gate.** Before anything on the trigger list below, stop and ask. Give one line each on scope, effort, and risk, plus the rollback and the cheapest alternative. Do not ask about anything else: reading, running tests, and edits inside the scope need no permission. If no human can answer (a background or CI run), skip the gated step, finish the rest, and list the request in your report.
5. **Verify every loop.** After each change, run the checks from the testing ladder and show the real result: the command and its pass or fail summary. If you could not run something, say so and why. Never write "should work", never report a pass you did not see, and never make a test pass by special-casing it in the code.
6. **Three strikes, then stop.** If the same error (same failing test or message) survives 3 fix attempts, stop editing. Find the root cause with 5 Whys (ask "why?" until you reach a cause you can fix and prove), write it in one line, list what you tried, and ask for direction.
7. **Done means the acceptance criteria.** Finish with the report below: each criterion with its evidence, the files you changed, and what you chose not to do. If the task gave no criteria, write 1 to 3 checkable ones before your first edit and work to those.

## Change gate triggers

Stop and ask before you:

- add, remove, or upgrade a dependency
- change a public API, a database schema, a config format, or the file layout
- edit a file outside the scope you were given, or more than 5 files in total (tests and files the task named do not count)
- delete code, tests, or files you did not create in this task
- change what a test expects (unless the task changes that behavior), or skip, disable, or loosen a test, lint rule, or type check, including inline ignores such as `# type: ignore` or `eslint-disable`
- touch secrets, credentials, or permissions
- do anything in production, or anything you cannot undo: deleting data, force pushing, rewriting git history

Only a human can declare an emergency. In one, make the smallest fix that stops the damage, then log it right away.

## The loop

Work in short OODA cycles (Observe, Orient, Decide, Act) inside the scope:

| Step | Do | Guardrail |
| :--- | :--- | :--- |
| **Observe** | Read the error, failing test, diff, and files involved | No edits yet |
| **Orient** | Compare with the task's scope and acceptance criteria | Note extras for "Not done" |
| **Decide** | Pick one minimal action | Gate trigger? Stop and ask |
| **Act** | Make the change, run the matching checks | Same error after 3 fixes? Stop |

## Testing ladder

Use the project's own commands. Find them in its README, Makefile, `package.json` scripts, or CI config. Do not invent new ones.

| Change | Run |
| :--- | :--- |
| Any edit | Unit tests for the code you touched, plus lint and type check if the project has them |
| Bug fix | A test that fails before your fix and passes after (write it if none exists), then the regression tests for that area |
| Feature or refactor | Regression tests for the touched area |
| Dependency, build, or merge | Smoke test: it builds, starts, and the main path works |
| API, query, or hot path | The project's benchmark, before and after, if it has one |
| Launch of a critical service | Stress test (ask first: it can be costly) |
| Before sign-off | User acceptance: the human checks it against the criteria |

## Where things go

Use these files only if they already exist in the project. Do not create them unasked; put the same content in your reply.

- `CHARTER.md`: objective, acceptance criteria (`AC-n`), out of scope
- `RAID_LOG.md`: risks (`R-n`), assumptions (`A-n`), issues (`I-n`), decisions (`D-n`), and parked ideas (`P-n`)
- `CHANGE_LOG.md`: every change request (`CR-n`), with impact and approval
- `STATUS_REPORT.md`: what is done, what is blocked, what is next

## Final report format

```text
Done: <one line>
Criteria: <criterion> -> <test or evidence>, one per line
Changed: <files, with +/- line counts>
Unverified: <anything you could not run or check, and why, or "none">
Not done (parked): <ideas, issues, and gated requests you skipped, and where you logged them>
```

Templates and deeper playbooks for longer projects: https://github.com/Chamouss/no-gold-plating
