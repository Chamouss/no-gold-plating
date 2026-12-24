# Requirements traceability matrix: <project>

Every requirement links to the work package that builds it, the code that implements it, and the test that proves it. A changed file with no row here is a red flag for gold plating.

| Req | Requirement | WBS | Implemented in | Test | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AC-1 | <...> | 1.1 | `src/<file>` (PR #<n>) | `<test name>` | Pass |
| AC-2 | <...> | 2.1 | <...> | <...> | Not started |

Status: Not started, In progress, Pass, Fail. A requirement added by a change request keeps its `AC-n` and notes the `CR-n` that added it.
