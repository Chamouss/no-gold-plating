---
name: pm-charts
description: Draws project charts (burndown, burnup, velocity, Pareto, control chart, Gantt, fishbone) as Mermaid or ASCII from real project data. Use when the user asks how the work is going, whether it will finish on time, about scope creep, which bugs matter most, why something spiked, the schedule or critical path, or the root cause of a failure.
license: MIT
---

# pm-charts

Turn real project data into one chart and one decision. Never draw a chart from numbers you made up.

## Hard rules

1. **No fabricated data.** Pull numbers from `STATUS_REPORT.md`, `TASK_BOARD.md`, `RAID_LOG.md`, `DEFECT_LOG.md`, `WBS.md`, test output, or `git log`. If a number is missing, ask for it or say the chart cannot be drawn yet.
2. **Cite the source.** Under the chart, one line: `Source: <file or command>`.
3. **End with two lines:**
   ```text
   Status: <what the chart shows, in plain words>
   Action: <the one thing to do next>
   ```
4. **One chart per question.** Pick from the routing table. Do not add bonus charts.

## Routing table

| The user asks | Chart | Renderer |
| :--- | :--- | :--- |
| "How much is left?", "Will we finish on time?" | Burndown | ASCII in a terminal, otherwise Mermaid `xychart-beta` |
| "Is scope growing?", "Show scope creep" | Burnup (done vs. total scope) | Mermaid `xychart-beta` |
| "How fast are we?", "Sprint throughput" | Velocity | Mermaid `xychart-beta`. Flag a drop of 25% or more. |
| "Which bugs matter most?", "80/20" | Pareto | ASCII bars sorted descending, with cumulative % |
| "Is the process stable?", "Why the spike?" | Control chart | ASCII or `xychart-beta`, with mean, UCL, LCL |
| "Schedule", "Dependencies", "Critical path" | Gantt | Mermaid `gantt`, critical tasks marked `crit` |
| "Root cause", "Why did this break?" | Fishbone (Ishikawa) | Mermaid `flowchart LR` |

## Templates

### Burnup (shows scope creep)

```mermaid
xychart-beta
    title "Burnup: done vs. total scope (story points)"
    x-axis [D1, D2, D3, D4, D5]
    y-axis "Points" 0 --> 40
    line [20, 20, 26, 30, 34]
    line [2, 7, 11, 15, 18]
```

The first line is total scope, the second is completed work. A rising scope line means scope creep: check `CHANGE_LOG.md` for each jump.

### Burndown (ASCII)

```text
Remaining work packages
D1 | ########## 10
D2 | ########   8
D3 | #######    7   ideal: 6
D4 | ####       4   ideal: 4
D5 |
```

### Pareto (ASCII)

```text
Defects by cause (sorted)            count  cum%
Null handling      ################   16    40%
Timezone math      ##########         10    65%
Off-by-one         ######              6    80%
Encoding           ####                4    90%
Other              ####                4   100%
```

Fix the causes above the 80% line first.

### Control chart

Mean and control limits: `UCL = mean + 3σ`, `LCL = mean - 3σ`. Flag the process as out of control when:

- any point is above UCL or below LCL, or
- **seven points in a row** fall on the same side of the mean (the rule of seven).

### Gantt with critical path

```mermaid
gantt
    title Release plan
    dateFormat YYYY-MM-DD
    section Build
    Schema migration   :crit, a1, 2027-01-04, 2d
    API endpoints      :crit, a2, after a1, 3d
    UI forms           :a3, after a1, 4d
    section Verify
    Regression suite   :crit, a4, after a2, 1d
```

Tasks marked `crit` have zero float. A slip there slips the whole release.

### Fishbone

```mermaid
flowchart LR
    M1["Method: no retry on timeout"] --> P
    M2["Machine: CI runner out of memory"] --> P
    M3["Material: stale fixture data"] --> P
    M4["Measurement: flaky assertion"] --> P
    M5["Manpower: unclear ownership"] --> P
    M6["Environment: TZ differs in CI"] --> P
    P(["Problem: checkout test fails 1 in 5 runs"])
```

Use the six M's (Method, Machine, Material, Measurement, Manpower, Mother Nature or Environment) as the bones. Then run 5 Whys on the most likely bone (see `root-cause-qc`).
