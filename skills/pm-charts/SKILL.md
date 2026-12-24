---
name: pm-charts
description: Draws one project chart (burndown, burnup, velocity, Pareto, control chart, Gantt with critical path, fishbone) as Mermaid or ASCII from real project data, then states the status and the next action. Use when the user asks how the work is going, whether it will finish on time, about scope creep, sprint velocity, which bugs matter most, why a metric spiked, the schedule or critical path, or for a fishbone diagram. Never invents data. For a full root cause analysis, use root-cause-qc instead.
license: MIT
---

# pm-charts

Turn real project data into one chart and one decision.

## What to produce

1. One chart that answers the question.
2. One source line: `Source: <file or command>`.
3. Two closing lines:
   ```text
   Status: <what the chart shows, in plain words>
   Action: <the one thing to do next>
   ```

## Hard rules

1. **Never fabricate data.** Take every number from `STATUS_REPORT.md`, `TASK_BOARD.md`, `WBS.md`, `RAID_LOG.md`, `DEFECT_LOG.md`, `CHANGE_LOG.md`, test or CI output, or `git log`. If a number is missing, ask for it or say the chart cannot be drawn yet. Do not fill gaps with "typical" values.
2. **One chart per question.** Do not add bonus charts.
3. **Pick the renderer the reader can see.** In a terminal, use ASCII. In Markdown that renders Mermaid (GitHub, many editors), use Mermaid.
4. The numbers in the templates below are examples of the layout only. Replace all of them.

## Routing table

| The user asks | Chart | Renderer |
| :--- | :--- | :--- |
| "How much is left?", "Will we finish on time?" | Burndown, with an ideal line | Mermaid `xychart-beta` or ASCII |
| "Is scope growing?", "Show scope creep" | Burnup (done vs. total scope) | Mermaid `xychart-beta` |
| "How fast are we?", "Sprint throughput" | Velocity per sprint | Mermaid `xychart-beta` bar. Flag a drop of 25% or more from the average |
| "Which bugs matter most?", "80/20" | Pareto | ASCII bars sorted descending, with cumulative % |
| "Is the process stable?", "Why the spike?" | Control chart | Mermaid `xychart-beta` or ASCII, with mean and upper and lower control limits (UCL, LCL) |
| "Schedule", "Dependencies", "Critical path" | Gantt | Mermaid `gantt`, critical tasks marked `crit` |
| "Root cause", "Why did this break?" | Fishbone (Ishikawa) | Mermaid `flowchart LR` |

## Templates

### Burndown

```mermaid
xychart-beta
    title "Burndown: work packages remaining"
    x-axis [D0, D1, D2, D3, D4, D5]
    y-axis "Packages left" 0 --> 10
    line [10, 8, 6, 4, 2, 0]
    line [10, 9, 7, 6]
```

The first line is the ideal pace, the second is actual. Actual above ideal means behind. ASCII version for a terminal:

```text
Packages left   actual  ideal
D0 | ##########   10     10
D1 | #########     9      8
D2 | #######       7      6
D3 | ######        6      4   behind by 2
```

### Burnup (shows scope creep)

```mermaid
xychart-beta
    title "Burnup: done vs. total scope (story points)"
    x-axis [D1, D2, D3, D4, D5]
    y-axis "Points" 0 --> 40
    line [20, 20, 26, 30, 34]
    line [2, 7, 11, 15, 18]
```

The first line is total scope, the second is completed work. A rising scope line is scope growth: match each jump to an approved `CR-n` in `CHANGE_LOG.md`. A jump with no CR is scope creep.

### Velocity

```mermaid
xychart-beta
    title "Velocity: points completed per sprint"
    x-axis [S1, S2, S3, S4]
    y-axis "Points" 0 --> 30
    bar [21, 24, 22, 15]
```

Compare the latest sprint with the average of the earlier ones. Here (21 + 24 + 22) / 3 = 22.3, and 15 is 33% lower: flag it.

### Pareto

The 80/20 view: a few causes usually make up most of the defects.

```text
Defects by cause (sorted)            count  cum%
Null handling      ################   16    40%
Timezone math      ##########         10    65%
Off-by-one         ######              6    80%
Encoding           ####                4    90%
Other              ####                4   100%
```

Sort by count, keep "Other" last, and compute cum% as running total / grand total. Fix the causes at or above the 80% line first.

### Control chart

A control chart shows whether a process is stable or something changed. Set the limits from a baseline: a run of at least 20 points from when the process was stable (for example CI duration per run last month). Then plot new points against them. Limits computed from a short series that includes the spike will hide the spike.

```text
mean  = average of the baseline points
sigma = standard deviation of the baseline points
UCL   = mean + 3 x sigma
LCL   = mean - 3 x sigma   (use 0 if negative and the metric cannot go below 0)
```

In the example below the baseline gave mean 10 and sigma 2, so UCL = 16 and LCL = 4.

```mermaid
xychart-beta
    title "Control chart: CI duration (minutes)"
    x-axis [R1, R2, R3, R4, R5, R6, R7, R8, R9, R10]
    y-axis "Minutes" 0 --> 20
    line [9, 10, 8, 11, 9, 10, 9, 17, 10, 9]
    line [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
    line [16, 16, 16, 16, 16, 16, 16, 16, 16, 16]
    line [4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
```

Lines in order: data, mean, UCL, LCL. Flag the process as out of control when:

- any point is above UCL or below LCL (R8 above), or
- **seven points in a row** fall on the same side of the mean (the rule of seven), even inside the limits.

Control limits come from the process data. Specification limits (what the user requires) are a separate thing; do not mix them. With fewer than 20 baseline points, say the limits are provisional.

### Gantt with critical path

```mermaid
gantt
    title Release plan
    dateFormat YYYY-MM-DD
    section Build
    Schema migration   :crit, a1, 2027-01-04, 2d
    API endpoints      :crit, a2, after a1, 3d
    UI forms           :a3, after a1, 2d
    section Verify
    Regression suite   :crit, a4, after a2 a3, 1d
```

The critical path is the longest chain of dependent tasks: here a1, a2, a4 (6 days). UI forms has 1 day of float because it ends 1 day before API endpoints. Mark only zero-float tasks `crit`. A slip on a `crit` task slips the release.

### Fishbone

```mermaid
flowchart LR
    M1["Method: no retry on timeout"] --> P
    M2["Machine: CI runner out of memory"] --> P
    M3["Material: stale fixture data"] --> P
    M4["Measurement: flaky assertion"] --> P
    M5["People: unclear ownership"] --> P
    M6["Environment: TZ differs in CI"] --> P
    P(["Problem: checkout test fails 1 in 5 runs"])
```

The bones are the six M's: Method, Machine, Material, Measurement, Manpower (people), and Mother Nature (environment). Only list causes you have evidence for. Then run 5 Whys on the most likely bone (see `root-cause-qc`).
