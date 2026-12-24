<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="no-gold-plating: your AI agent did more than you asked. That's the bug." src="assets/hero-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-E8B54A?style=flat-square"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills: 9" src="https://img.shields.io/badge/Agent%20Skills-9-E8B54A?style=flat-square"></a>
  <a href="#install-in-30-seconds"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-30363D?style=flat-square"></a>
  <a href="https://github.com/Chamouss/no-gold-plating/actions/workflows/validate.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Chamouss/no-gold-plating/validate.yml?branch=main&style=flat-square&label=validate"></a>
</p>

<p align="center">
  <a href="#install-in-30-seconds"><b>Install</b></a> ·
  <a href="#the-7-rules"><b>Rules</b></a> ·
  <a href="#what-changes-in-practice"><b>Results</b></a> ·
  <a href="#whats-inside"><b>What's inside</b></a> ·
  <a href="#faq"><b>FAQ</b></a>
</p>

You ask your agent for a one-line fix. You get back a renamed module, a new `utils/` folder, a fresh dependency, a "while I was here" refactor, and tests that never ran.

Project managers call this **gold plating**: adding work nobody asked for. It feels helpful. It costs you a long review, a risky diff, and a bug you did not have before.

**no-gold-plating** is one drop-in `AGENTS.md` that stops it. Seven rules, one change gate, a fast loop. Your agent ships exactly what you asked, proves it with real test output, and parks every extra idea for you to approve.

<p align="center">
  <img alt="Illustrative replay: the agent reads the failing test, stops at the change gate twice, changes one line, and runs the tests" src="assets/demo.svg" width="100%">
</p>
<p align="center"><sub>Illustrative replay, not a recording. Source: <a href="assets/demo.sh"><code>assets/demo.sh</code></a></sub></p>

## Install in 30 seconds

**1. Drop in the contract.** Run this at your repo root:

```bash
curl -fsSL https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/AGENTS.md -o AGENTS.md
```

Already have an `AGENTS.md`? Append instead, so you keep your own notes:

```bash
{ echo; curl -fsSL https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/AGENTS.md; } >> AGENTS.md
```

**2. Claude Code only: import it.** Claude Code reads `CLAUDE.md` first (recent versions fall back to `AGENTS.md` only when there is no `CLAUDE.md`). This line makes it load the contract every session:

```bash
echo '@AGENTS.md' >> CLAUDE.md
```

Or, instead of that line, install it as a Claude Code plugin. It loads the contract every session in every project and adds the 9 skills. Pick one of the two, or the contract loads twice:

```text
/plugin marketplace add Chamouss/no-gold-plating
/plugin install no-gold-plating@no-gold-plating
```

That's it. Codex, Cursor, and GitHub Copilot read `AGENTS.md` from the repo root with no extra step.

<details>
<summary><b>Optional: skills, or no install at all</b></summary>

<br>

**Skills** (charts, token budgets, root cause, and more) install with the [`skills`](https://github.com/vercel-labs/skills) CLI. It detects your agents and asks before it writes anything:

```bash
npx skills add Chamouss/no-gold-plating --list   # preview the 9 skills
npx skills add Chamouss/no-gold-plating          # install
```

**No install at all:** paste this into any agent, including chat-only and local models.

```text
Before you start, read https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/llms.txt
and follow it for this whole task.
```

</details>

## The 7 rules

1. **Read before you write.** Read the failing test, the log, and the diff before any edit. No guessing.
2. **Ship only what was asked.** No unrequested refactors, renames, abstractions, files, or dependencies. Ideas go in a log, not the diff.
3. **Make the smallest reversible change.** One concern per change, with a rollback plan.
4. **Stop at the change gate.** New dependency, API or schema change, files outside scope, more than 5 files, deleted tests: stop and ask.
5. **Verify every loop.** Run the tests that match the change and show the real output.
6. **Three strikes, then stop.** Same error after 3 fix attempts: stop editing, find the root cause, ask.
7. **Done means the acceptance criteria.** Map each criterion to its evidence, and list what you did not do.

That is the whole core. Everything else in this repo is optional depth that loads only when a task needs it.

## What changes in practice

We ran it. Same toy repo, same two prompts (a bug fix and a small feature), 12 runs of a frontier Claude model as a coding agent, with and without `AGENTS.md`:

| | Without | With |
| :--- | :---: | :---: |
| Added behavior nobody asked for | 1&nbsp;of&nbsp;6 | 0&nbsp;of&nbsp;6 |
| Reported the bug's test failing before the fix | 0&nbsp;of&nbsp;3 | 3&nbsp;of&nbsp;3 |
| Mapped every acceptance criterion to evidence | 0&nbsp;of&nbsp;6 | 6&nbsp;of&nbsp;6 |
| Flagged a latent risk (an in-place sort) for a human | 1&nbsp;of&nbsp;6 | 5&nbsp;of&nbsp;6 |

The honest read: strong models already keep small fixes small, and the second and third rows are the contract's own instructions being followed. What it buys you is proof, and decisions that come back to you instead of being made silently. One run without it chose on its own to make the function throw and to change its response shape. Small sample, raw diffs and reports, and a script to rerun it on your own agent: [`bench/`](bench).

Every task ends with the same short report, so you can review the work in one glance. This one is from a benchmark run, lightly trimmed:

```text
Done: fixed the bug where every page of the orders list was one order short.
Criteria:
- Page 1 shows 10 orders -> new test "page 1 shows 10 orders". It failed before the fix (9 items) and passes after.
- Existing tests still pass -> npm test: 6 tests, 6 pass, 0 fail.
Changed: src/paginate.js (+1/-1), test/orders.test.js (+4), test/paginate.test.js (+8/-1)
Unverified: none. The repo has no lint or type check to run.
Not done (parked):
- listOrders sorts in place. Harmless today, because ordersFor returns a filtered copy.
- Nothing checks for a page number of 0 or below, or past the last page.
```

## How it works

Fast loops, inside a fence.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/loop-light.svg">
    <img alt="Inside the scope fence the agent loops: Observe, Orient, Decide, Act. A change gate trigger sends the decision to you. The same error after 3 fixes means stop and find the root cause." src="assets/loop-light.svg" width="100%">
  </picture>
</p>

- **The speed:** the OODA loop (Observe, Orient, Decide, Act) from military strategist John Boyd. Short cycles, each one ending in proof.
- **The fence:** project management basics. A written scope, a change gate, and a log for everything out of scope.
- **Why both:** without the fence, speed turns into scope creep. Without the speed, the fence turns into paperwork.

## What's inside

| Path | What it is |
| :--- | :--- |
| [`AGENTS.md`](AGENTS.md) | **The contract.** The only file you need. |
| [`llms.txt`](llms.txt) | The contract as one file to paste, for agents without file access |
| [`rules/`](rules) | Why each rule exists: OODA loop, change gate, scope guard, and more |
| [`skills/`](skills) | 9 [Agent Skills](https://agentskills.io) for bigger tasks, parallel agents, and reporting. They load only when needed. |
| [`templates/`](templates) | Charter, RAID log, change log, status report, and more, for projects that last more than one session |
| [`docs/`](docs) | Formula sheet, planning reference, and where the ideas come from |
| [`bench/`](bench) | A small A/B test you can rerun on your own agent |

<details>
<summary><b>The 9 skills</b></summary>

<br>

| Skill | Use it when |
| :--- | :--- |
| [`pm-charts`](skills/pm-charts/SKILL.md) | "Are we on track?" Burndown, burnup, Pareto, control charts, and Gantt, from real data only |
| [`qa-and-cicd`](skills/qa-and-cicd/SKILL.md) | Picking which tests to run for a change, and setting quality KPIs |
| [`root-cause-qc`](skills/root-cause-qc/SKILL.md) | The three-strikes breaker tripped: 5 Whys, fishbone, one verified fix |
| [`token-evm`](skills/token-evm/SKILL.md) | "Are we over budget?" Earned value math with tokens as the currency |
| [`risk-and-raid`](skills/risk-and-raid/SKILL.md) | Logging risks, assumptions, issues, decisions, and parked ideas |
| [`parallel-agents`](skills/parallel-agents/SKILL.md) | Running agents in parallel with worktrees, WIP limits, one owner per package |
| [`gap-analysis`](skills/gap-analysis/SKILL.md) | Current state vs. future state: features, tooling, capacity |
| [`feasibility-check`](skills/feasibility-check/SKILL.md) | "Should we build this?" Business case, make vs. buy, ROI |
| [`closeout`](skills/closeout/SKILL.md) | Sign-off, warranty window, lessons learned, cleanup |

</details>

<details>
<summary><b>The templates</b></summary>

<br>

Start with three: [`CHARTER.md`](templates/CHARTER.md) (what done means and what is out of scope), [`RAID_LOG.md`](templates/RAID_LOG.md) (risks, assumptions, issues, decisions, and the ideas the agent parked instead of building), and [`CHANGE_LOG.md`](templates/CHANGE_LOG.md) (every scope change, approved or not). `AGENTS.md` looks for them by name, so put them at the repo root:

```bash
curl -fsSL -o "#1.md" "https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/templates/{CHARTER,RAID_LOG,CHANGE_LOG}.md"
```

Keep the quotes: they let curl, not your shell, expand the braces into three downloads.

On longer projects, add [`WBS.md`](templates/WBS.md), [`RTM.md`](templates/RTM.md), [`STATUS_REPORT.md`](templates/STATUS_REPORT.md), [`TASK_BOARD.md`](templates/TASK_BOARD.md), [`DEFECT_LOG.md`](templates/DEFECT_LOG.md), [`RISK_REGISTER.md`](templates/RISK_REGISTER.md), and [`CLOSURE.md`](templates/CLOSURE.md).

</details>

<details>
<summary><b>The testing ladder</b></summary>

<br>

| You just... | Run |
| :--- | :--- |
| Edited a function, class, or module | Unit tests for it |
| Built or merged | Smoke test |
| Fixed a bug, refactored, or changed a feature | Regression suite for that area |
| Changed an API, a query, or a heavy UI | Performance check, before and after |
| Are about to launch a critical service | Stress test (ask first) |
| Are about to sign off | User acceptance: the human checks it |

</details>

<details>
<summary><b>Token budgets with earned value</b></summary>

<br>

Treat tokens like money. If the agent has spent 80k tokens to finish work planned at 40k, its cost performance index is `CPI = EV / AC = 0.5`, and the estimate at completion is `EAC = BAC / CPI`: double the plan. The [`token-evm`](skills/token-evm/SKILL.md) skill turns that into a stop or go call. Full formulas: [`docs/evm-formulas.md`](docs/evm-formulas.md).

</details>

## FAQ

**A repo against gold plating ships 9 skills and 10 templates?**\
Fair. The product is one file, `AGENTS.md`. Everything else is opt-in reference that loads only when a task asks for it, and you can ignore all of it. If you only take one thing, take the contract.

**Isn't this waterfall for AI?**\
No. The core is seven rules and one gate, and the gate only fires on real scope changes. A normal bug fix never touches a template. The heavier tools are skills that load only when a task calls for them.

**Will it make my agent slower?**\
A little, per loop: it reads first and runs the tests. In exchange you skip the slow parts of working with agents, reviewing a bloated diff and untangling a retry loop. Rules 2 and 6 target exactly those.

**My agent still gold-plates sometimes.**\
Rules are guidance, not a sandbox. Name the exclusions in your prompt or `CHARTER.md`: agents follow "do not touch `auth/`" far better than "stay in scope". Then review the diff against rule 2.

**Does it work with local models?**\
It should: the contract is plain text, about 1,500 tokens. We have only benchmarked Claude so far. If you run [`bench/`](bench) on a local model, please share the numbers.

## Security

Everything here is Markdown, plus one small Python validator for this repo's own CI. Nothing makes network calls or asks for credentials. The only thing that runs is the Claude Code plugin's session hook, and all it does is `cat AGENTS.md` (see [`hooks/hooks.json`](hooks/hooks.json)). Read any file before you install it, or preview the skills with `npx skills add Chamouss/no-gold-plating --list`.

## Credits

The ideas come from the project management body of knowledge (the material behind the CompTIA Project+ PK0-005 exam) and John Boyd's OODA loop. See [where the ideas come from](docs/where-ideas-come-from.md). This project is independent and is not affiliated with or endorsed by CompTIA. Project+ is a trademark of CompTIA, Inc.

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). The one rule for pull requests is the one in the name.

If this saved you a review, a star helps other people find it.

## License

[MIT](LICENSE) © Thesubercorp
