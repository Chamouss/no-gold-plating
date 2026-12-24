# Work breakdown structure: <project>

Rules:

- **100% rule:** the packages add up to all of the scope in `CHARTER.md`, and nothing outside it.
- **No overlap:** no two packages change the same file.
- **Right size:** the classic 8/80 rule says a work package takes 8 to 80 hours of effort. For agents: more than one short loop, less than one session, 1 to 5 files, one testable outcome.

| ID | Package | Traces to | Files | Test | Budget | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1.1 | <...> | AC-1 | <...> | <...> | <tokens or time> | <one owner> | To do |
| 1.2 | <...> | AC-1 | <...> | <...> | <...> | <...> | To do |
| 2.1 | <...> | AC-2 | <...> | <...> | <...> | <...> | To do |

Status: To do, In progress, Done (meets the Definition of Done), Blocked. The Budget column sums to the budget at completion (BAC) used by the `token-evm` skill.

## Dependencies

| From | To | Type | Lag |
| :--- | :--- | :--- | :--- |
| 1.1 | 1.2 | FS | 0 |

Types: FS finish to start (the default), SS start to start, FF finish to finish, SF start to finish (rare). Lag is a wait after the predecessor; a negative lag is a lead (overlap).
