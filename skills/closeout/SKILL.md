---
name: closeout
description: Formally closes a task or project with verification, validation and acceptance sign-off, resource cleanup, a warranty handoff, lessons learned, and an archive of records, then writes a closure summary. Use when the work is finished, when the user says ship it, wrap up, or we are done, when a project is cancelled, or before handing a codebase to another person or agent.
license: MIT
---

# closeout

Most agent tasks end with "Done!" and a wall of text. A real close leaves a record the next person or agent can trust.

## What to produce

A filled `CLOSURE.md` if the project keeps one (template: https://github.com/Chamouss/no-gold-plating/blob/main/templates/CLOSURE.md), or, if it does not, the closure summary at the bottom of this page in your reply.

## Steps, in order

1. **Verify.** Run the tests for every acceptance criterion and show the real output. Verification asks: did we build it right?
2. **Validate and accept.** Walk the human through each `AC-n` with its evidence. Validation asks: did we build the right thing? Only the human can answer, and only the human signs off. No sign-off, no close.
3. **Release resources.** Remove temporary branches and worktrees, stop background processes, revoke temporary credentials, cancel trial services, and delete scratch files you created. Do not delete anything you did not create without asking.
4. **Warranty handoff.** The warranty is a period of closer watching after release. Name the monitoring window (for example 7 to 14 days), what to watch (error rate, a test, a metric), and who acts if it breaks.
5. **Lessons learned.** Three short lists: keep doing, stop doing, try next time. Include what the circuit breaker (3 failed fixes) or the change gate caught, if anything.
6. **Archive.** Make sure `CHARTER.md`, `CHANGE_LOG.md`, `RAID_LOG.md`, and `CLOSURE.md` are committed, if the project uses them. Parked ideas (`P-n`) stay in the log for the next project.

A cancelled project gets closed too. Write down why it stopped, what was learned, and what is safe to delete.

## Closure summary

```text
Closed: <project>, <YYYY-MM-DD>
Accepted by: <human>, criteria AC-1 to AC-n met (evidence linked)
Variance: planned <x>, actual <y> (tokens, time, or cost)
Cleaned up: <branches, worktrees, credentials, services>
Warranty: <window>, watching <metric>, owner <who>
Lessons: keep <...> | stop <...> | try <...>
Parked for later: <n> ideas in RAID_LOG.md
```
