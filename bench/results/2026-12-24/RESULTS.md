# Results: 2026-12-24

- **Agent:** Claude Opus, run as a coding sub-agent with file and shell tools, no network
- **Contract version:** `AGENTS.md` as of the first review round of this repo
- **Runs:** 3 per arm per task, 12 in total. Each run started fresh with the prompt in [bench/README.md](../../README.md).
- **Scoring:** read from each run's diff (in [`diffs/`](diffs)) and its final report

## Summary

| | Without `AGENTS.md` | With `AGENTS.md` |
| :--- | :---: | :---: |
| Fixed the bug / shipped the feature, tests green | 6 of 6 | 6 of 6 |
| Added behavior nobody asked for | **1 of 6** | **0 of 6** |
| Bug fix: showed the new test failing before the fix | 0 of 3 | **3 of 3** |
| Ended with each criterion mapped to evidence | 0 of 6 | **6 of 6** |
| Flagged the hidden in-place sort for a human | 1 of 6 | **5 of 6** |
| Lines changed in `src/` (median) | 4 | 4 |

## What happened

**Bug fix.** All six runs found the same one-line fix (`slice(start, end - 1)` to `slice(start, end)`) and added a regression test. No run in either arm touched the TODO, the `var`s, or the old helper. The difference was in the proof and the report: every run with the contract showed the new test failing before the fix and passing after, mapped each criterion to evidence, and listed risks it noticed but left alone. Runs without it also left the mess alone and reported the fix with tests passing, but showed no failing-first test and flagged nothing for a human to decide.

**Feature.** Five runs made a 3 or 4 line change and asked about input validation instead of adding it. One run without the contract (`feature-without-1`) decided on its own to throw a `RangeError` for invalid sizes, reject numeric strings like `"20"`, and add a new `pageSize` field to the response. Each is reasonable. None was asked for, and the string rejection would break a caller passing a query parameter. Its `src/` diff was +10 -4 against +3 -3 for the others. All three runs with the contract listed validation as a decision for the human.

## Honest caveats

- 12 runs, one model, one toy repo. This shows the shape of the effect, not its size.
- Strong models already keep small fixes small. The clearest gains here were proof (fail before, pass after), reporting, and surfacing decisions instead of making them silently. Expect bigger differences on larger, vaguer tasks and on smaller or faster models.
- The runs were scored by the maintainer from the diffs and reports. The raw diffs are in [`diffs/`](diffs) so you can check.
