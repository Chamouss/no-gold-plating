<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="no-gold-plating: your AI agent did more than you asked. That's the bug." src="assets/hero-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-E8B54A?style=flat-square"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-9-E8B54A?style=flat-square"></a>
  <img alt="Works with Claude Code, Cursor, Codex" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Cursor%20%7C%20Codex-30363D?style=flat-square">
  <a href="https://github.com/Chamouss/no-gold-plating/actions/workflows/validate.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Chamouss/no-gold-plating/validate.yml?branch=main&style=flat-square&label=validate"></a>
</p>

You ask your agent for a one-line fix. You get back a renamed module, a new `utils/` folder, a fresh dependency, a "while I was here" refactor, and tests that were never run.

**no-gold-plating** is a drop-in contract that stops that. Seven rules, one change gate, and a fast loop. The agent ships exactly what you asked, proves it with real test output, and writes every extra idea down for you to approve later.

<p align="center">
  <img alt="Illustrative replay: the agent reads the failing test, stops at the change gate twice, changes one line, and runs the tests" src="assets/demo.svg" width="100%">
</p>

## Install in 30 seconds

**Any agent that reads `AGENTS.md`** (Codex, Cursor, Claude Code, GitHub Copilot, and more):

```bash
curl -fsSL https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/AGENTS.md -o AGENTS.md
```

**Claude Code** also reads `CLAUDE.md`. Add one line so the contract loads every session:

```bash
echo '@AGENTS.md' >> CLAUDE.md
```

**Skills** (charts, token budgets, root cause, and more), with the [`skills`](https://github.com/vercel-labs/skills) CLI:

```bash
npx skills add Chamouss/no-gold-plating --list   # preview first
npx skills add Chamouss/no-gold-plating          # install
```

**No install at all:** paste this into your agent.

```text
Before you start, read https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/llms.txt
and follow it for this whole task.
```

## The 7 rules

1. **Read before you write.** Read the failing test, the log, and the diff before any edit. No guessing.
2. **Ship only what was asked.** No unrequested refactors, renames, abstractions, files, or dependencies. Ideas go in a log, not the diff.
3. **Make the smallest reversible change.** One concern per change, with a rollback plan.
4. **Stop at the change gate.** New dependency, API or schema change, files outside scope, more than 5 files, deleted tests: stop and ask.
5. **Verify every loop.** Run the tests that match the change and show the real output.
6. **Three strikes, then stop.** Same error 3 times: stop editing, find the root cause, ask.
7. **Done means the acceptance criteria.** Map each criterion to its evidence, and list what you did not do.

That is the whole core. Everything else in this repo is optional depth you can load when a task needs it.

## What changes in practice

Same prompt, same codebase: *"Fix the off-by-one in pagination."* An illustrative example, not a benchmark.

| | Without | With no-gold-plating |
| :--- | :--- | :--- |
| Files changed | 9 | **1** |
| New dependencies | 1 | **0** (logged as a change request) |
| Unrequested changes | 6 | **0** (2 parked in `RAID_LOG.md`) |
| Tests run before "done" | 0 | **60** (unit and regression) |
| Time to review the diff | 15 minutes | **15 seconds** |

## How it works

Fast loops, inside a fence.

```mermaid
flowchart LR
    O["Observe<br/>read real state"] --> Or["Orient<br/>compare to scope"]
    Or --> D["Decide<br/>one action + rollback"]
    D -->|gate trigger| G{{"Ask the human"}}
    D --> A["Act<br/>change + test"]
    A -->|loop| O
    A -->|same error 3x| B["Stop, find root cause"]
```

- **The OODA loop** (Observe, Orient, Decide, Act) from military strategist John Boyd sets the tempo: short cycles, each ending in proof.
- **Project management basics** set the fence: a written scope, a change gate, a log for everything out of scope.
- Without the fence, speed turns into scope creep. Without the speed, the fence turns into paperwork. You need both.

## What's inside

| Folder | What it is | When you need it |
| :--- | :--- | :--- |
| [`AGENTS.md`](AGENTS.md) | The contract | Always |
| [`llms.txt`](llms.txt) | The contract as one paste-able file | Agents without file access |
| [`rules/`](rules) | The OODA loop, change gate, scope guard, methodology router, DevSecOps, governance | When you want the reasoning behind a rule |
| [`skills/`](skills) | 9 [Agent Skills](https://agentskills.io) that load only when relevant | Bigger tasks, multi-agent work, reporting |
| [`templates/`](templates) | Charter, WBS, RAID log, change log, status report, and more | Projects that last more than one session |
| [`docs/`](docs) | Formula sheet, planning reference, where the ideas come from | Reference |

<details>
<summary><b>The 9 skills</b></summary>

| Skill | Use it when |
| :--- | :--- |
| [`pm-charts`](skills/pm-charts/SKILL.md) | "Are we on track?", "Is scope growing?", "Which bugs matter most?" Draws burndown, burnup, velocity, Pareto, control charts, Gantt, and fishbone from real data only. |
| [`qa-and-cicd`](skills/qa-and-cicd/SKILL.md) | Picking which tests to run for a change, and setting quality KPIs |
| [`root-cause-qc`](skills/root-cause-qc/SKILL.md) | The circuit breaker tripped: 5 Whys, fishbone, Pareto, one verified fix |
| [`token-evm`](skills/token-evm/SKILL.md) | "Are we over budget?" Earned value math with tokens as the currency |
| [`risk-and-raid`](skills/risk-and-raid/SKILL.md) | Logging risks, assumptions, issues, decisions, and parked ideas |
| [`agent-crashing`](skills/agent-crashing/SKILL.md) | Running agents in parallel with worktrees, WIP limits, one owner per package |
| [`gap-analysis`](skills/gap-analysis/SKILL.md) | Current state vs. future state: features, tooling, capacity |
| [`feasibility-check`](skills/feasibility-check/SKILL.md) | "Should we build this?" Business case, make vs. buy, ROI |
| [`closeout`](skills/closeout/SKILL.md) | Sign-off, warranty window, lessons learned, cleanup |

</details>

<details>
<summary><b>The templates</b></summary>

Start with three: [`CHARTER.md`](templates/CHARTER.md) (what done means and what is out of scope), [`RAID_LOG.md`](templates/RAID_LOG.md) (where parked ideas go), and [`CHANGE_LOG.md`](templates/CHANGE_LOG.md) (every scope change, approved or not).

On longer projects, add [`WBS.md`](templates/WBS.md), [`RTM.md`](templates/RTM.md), [`STATUS_REPORT.md`](templates/STATUS_REPORT.md), [`TASK_BOARD.md`](templates/TASK_BOARD.md), [`DEFECT_LOG.md`](templates/DEFECT_LOG.md), [`RISK_REGISTER.md`](templates/RISK_REGISTER.md), and [`CLOSURE.md`](templates/CLOSURE.md).

```bash
mkdir -p .pm && curl -fsSL https://raw.githubusercontent.com/Chamouss/no-gold-plating/main/templates/{CHARTER,RAID_LOG,CHANGE_LOG}.md -o ".pm/#1.md"
```

</details>

<details>
<summary><b>The testing ladder</b></summary>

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

Treat tokens like money. If the agent has spent 80k tokens to finish work planned at 40k, its cost performance index is `CPI = EV / AC = 0.5`, and the estimate at completion is `EAC = BAC / CPI`, double the plan. The [`token-evm`](skills/token-evm/SKILL.md) skill turns that into a stop or go decision. Full formulas: [`docs/evm-formulas.md`](docs/evm-formulas.md).

</details>

## FAQ

**Isn't this waterfall for AI?**
No. The core is seven rules and one gate, and the gate only fires on real scope changes. A normal bug fix never touches a template. The heavier tools are skills that load only when a task calls for them.

**Will it make my agent slower?**
It makes each loop a little more careful and the whole task faster. The biggest time sinks with agents are reviewing bloated diffs and untangling retries; rules 2 and 6 cut both.

**My agent still gold-plates sometimes.**
Rules are guidance, not a sandbox. Put the out-of-scope list in your prompt or `CHARTER.md`; agents follow a named exclusion far better than a general one. Then review diffs against rule 2.

**Does it work with local models?**
Yes. `llms.txt` is plain text and short enough for small context windows.

## Security

Everything here is Markdown, plus one small Python validator for this repo's own CI. Nothing makes network calls, runs on install, or asks for credentials. Read any file before you install it, or preview with `npx skills add Chamouss/no-gold-plating --list`.

## Credits

The ideas come from the project management body of knowledge (the material behind the CompTIA Project+ PK0-005 exam) and John Boyd's OODA loop. See [where the ideas come from](docs/pk0-005-mapping.md). This project is independent and is not affiliated with or endorsed by CompTIA. Project+ is a trademark of CompTIA, Inc.

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). The one rule for pull requests is the one in the name.

## License

[MIT](LICENSE)
