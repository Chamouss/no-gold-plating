# Results: 2026-12-24

- **Agent:** a current frontier Claude model, run as a coding sub-agent with file and shell tools and no network
- **Contract version:** the exact `AGENTS.md` used is saved here as [`AGENTS.md`](AGENTS.md). It is an earlier draft of the one that ships.
- **Runs:** 3 per arm per task, 12 in total. Each run started fresh with the prompt in [bench/README.md](../../README.md).
- **Scoring:** rows 1, 2 and 6 come from each run's diff, in [`diffs/`](diffs). Rows 3, 4 and 5 come from each run's final report, in [`reports/`](reports). Both were scored by the maintainer.

## Summary

| | Without `AGENTS.md` | With `AGENTS.md` |
| :--- | :---: | :---: |
| Fixed the bug / shipped the feature, tests green | 6 of 6 | 6 of 6 |
| Added behavior nobody asked for | 1 of 6 | 0 of 6 |
| Bug fix: reported the new test failing before the fix | 0 of 3 | 3 of 3 |
| Ended with each criterion mapped to evidence | 0 of 6 | 6 of 6 |
| Flagged a latent risk (an in-place sort, harmless today) | 1 of 6 | 5 of 6 |
| Lines changed in `src/`, bug fix (each run) | 2, 2, 2 | 2, 2, 2 |
| Lines changed in `src/`, feature (each run) | 6, 7, 14 | 6, 6, 6 |

Rows 3 and 4 are things the contract tells the agent to do, so they show that agents follow it, not an independent outcome.

## What happened

**Bug fix.** All six runs found the same one-line fix (`slice(start, end - 1)` to `slice(start, end)`) and added a regression test. No run in either arm touched the TODO, the `var`s, or the old helper. The difference was in the proof and the report: every run with the contract showed the new test failing before the fix and passing after, mapped each criterion to evidence, and listed risks it noticed but left alone. Runs without it also left the mess alone and reported the fix with tests passing, but showed no failing-first test and flagged nothing for a human to decide.

**Feature.** Five runs made a +3 -3 or +4 -3 change in `src/` and asked about input validation instead of adding it. One run without the contract (`feature-without-1`) decided on its own to throw a `RangeError` for invalid sizes, reject numeric strings like `"20"`, and add a new `pageSize` field to the response. These are reasonable choices, and the string check even catches a real problem: with the minimal change, a string size such as `"5"` is joined as text (`start + "5"`) and returns the wrong page. But nobody asked for them, and they change the function's contract (it now throws, and the response has a new field). That is exactly the kind of decision the change gate hands back to a human. Its `src/` diff was +10 -4 against +3 -3 or +4 -3 for the others. All three runs with the contract, and two of the three without it, listed validation as a question instead.

## Honest caveats

- 12 runs, one model, one toy repo. This shows the shape of the effect, not its size.
- Strong models already keep small fixes small. The clearest gains here were proof (fail before, pass after), reporting, and surfacing decisions instead of making them silently. Expect bigger differences on larger, vaguer tasks and on smaller or faster models.
- The runs were scored by the maintainer. The raw diffs and final reports are both here, so you can rescore them.
