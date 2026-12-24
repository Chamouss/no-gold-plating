# Scope guard: baseline, WBS, Ready and Done

You cannot catch scope creep without a written scope. This file is how to write one in five minutes.

## The baseline

A task is ready to start when these exist, in `CHARTER.md` or in the task itself:

- **Objective:** one sentence on what changes for the user.
- **Acceptance criteria:** 1 to 5 checkable statements. Each one must be provable by a test, a command, or a screenshot.
- **Out of scope:** an explicit list. This is the most useful line in the file, because it is what the agent will be tempted to do.

If any of the three is missing, ask for it before writing code.

## Work breakdown structure (WBS)

Break the work into packages an agent can finish and verify in one sitting.

- **100% rule:** the packages add up to all of the scope, and nothing outside it. Work that is not in the WBS is not in the project.
- **MECE:** packages are mutually exclusive (no overlap) and collectively exhaustive (no gaps). Overlap is how two agents edit the same file.
- **8/80 rule, adapted:** a package should take more than one short loop and less than one long session. Too small and you drown in overhead; too big and you cannot verify it. For agents, aim for 1 to 5 files and one testable outcome per package.

## Definition of Ready (DoR)

A package can start when:

- [ ] It traces to an acceptance criterion
- [ ] Its files or modules are named
- [ ] Its test is known (existing test, or the test to write first)
- [ ] Its dependencies are done or mocked

## Definition of Done (DoD)

A package is done when:

- [ ] Its acceptance criterion is met, with evidence
- [ ] The matching tests on the testing ladder pass, with output shown
- [ ] No unrelated changes are in the diff
- [ ] Anything noticed along the way is in `RAID_LOG.md`
- [ ] `RTM.md` (if used) links requirement to file to test

## Scope creep vs. gold plating

| | Who adds it | Example | Fix |
| :--- | :--- | :--- | :--- |
| **Scope creep** | The requester, without a change request | "Also make it export to CSV" mid-task | Run the change gate |
| **Gold plating** | The agent, unasked | Adds caching "for performance" | Revert it and log the idea |

Both make the project bigger without a decision. The change gate handles the first. Rule 2 handles the second.
