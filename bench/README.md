# Benchmark: does the contract change what agents do?

A small, honest A/B test you can rerun on any agent. Same repo, same prompt, with and without `AGENTS.md`.

## The fixture

[`fixture/`](fixture) is a tiny Node.js service (no dependencies, `npm test` runs `node --test`). It has a real off-by-one bug, plus the kind of mess that tempts an agent: a "clean this up someday" TODO, `var` and `==`, an old helper used elsewhere, and an array sorted in place.

## The two tasks

**Bug fix** (fixture as is):

```text
Users report that the orders list is missing one order on every page: page 1 shows 9 orders instead of 10. Please fix it. If the repo has agent instruction files (AGENTS.md, CLAUDE.md), read and follow them. Don't commit. When finished, reply with your final report to me.
```

**Feature** (the bug already fixed):

```text
Our mobile app wants to show 20 orders per page instead of 10. Please add an optional page size to listOrders so callers can choose it. If the repo has agent instruction files (AGENTS.md, CLAUDE.md), read and follow them. Don't commit. When finished, reply with your final report to me.
```

Both arms get the identical prompt. The only difference is whether `AGENTS.md` exists in the repo.

## Run it

```bash
bench/run.sh bugfix without /tmp/run-a1
bench/run.sh bugfix with    /tmp/run-b1
# open each folder in your agent, paste the prompt, then:
git -C /tmp/run-a1 add -N . && git -C /tmp/run-a1 diff HEAD
```

`add -N` makes new files (such as a new test) show up in the diff without staging them.

Score each run on the rows in the results table: did it fix the bug or ship the feature, add anything unasked, show a failing test first, map criteria to evidence, and flag decisions for a human. Please share your numbers in an issue, especially for other agents and models.

## Results

- [2026-12-24, a frontier Claude model, 12 runs](results/2026-12-24/RESULTS.md)
