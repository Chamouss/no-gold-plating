---
name: closeout
description: Formally closes a task or project with acceptance sign-off, verification and validation, a warranty handoff, lessons learned, and an archive of records. Use when the work is finished, when the user says ship it or we are done, when a project is cancelled, or before handing a codebase to someone else.
license: MIT
---

# closeout

Most agent tasks end with "Done!" and a wall of text. A real close leaves a record the next person (or agent) can trust.

## Order matters

1. **Acceptance first.** Walk through each acceptance criterion with its evidence. The human signs off. No sign-off, no close.
2. **Verify and validate.** Verification: tests and specs pass (show output). Validation: the human confirms it is the right thing (UAT).
3. **Release resources.** Remove temporary branches and worktrees, stop background processes, revoke temporary credentials, delete scratch files you created.
4. **Warranty handoff.** Name the monitoring window (for example, 7 to 14 days), what to watch (error rate, a specific test, a metric), and who acts if it breaks.
5. **Lessons learned.** Three short lists: keep doing, stop doing, try next time. Include what the circuit breaker caught, if anything.
6. **Archive.** Make sure `CHARTER.md`, `CHANGE_LOG.md`, `RAID_LOG.md`, and `CLOSURE.md` are committed. Parked ideas stay in the log for the next project.

Cancelled projects get closed too. Write down why, what was learned, and what is safe to delete.

## Closure summary

Fill `templates/CLOSURE.md`, or report:

```text
Closed: <project>, <date>
Accepted by: <human>, criteria AC-1..AC-n met (evidence linked)
Variance: planned <x>, actual <y> (tokens, time, or cost)
Warranty: <window>, watching <metric>
Lessons: keep <...> | stop <...> | try <...>
Parked for later: <n> ideas in RAID_LOG.md
```
