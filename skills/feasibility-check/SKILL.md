---
name: feasibility-check
description: Runs a quick discovery check before building something new, covering the business case, current vs. future state, ROI, NPV, payback, and make vs. buy. Use when the user proposes a new feature, tool, or project, asks whether something is worth building, or when the agent is about to write custom code that a library or service might already provide.
license: MIT
---

# feasibility-check

The cheapest code is the code you do not write. Spend five minutes here before you spend five hours building.

## Step 1: one-paragraph business case

- **Problem:** who has it and how often.
- **Current state:** what they do today (with evidence).
- **Future state:** what changes when this exists.
- **Success measure:** one number that would prove it worked.

## Step 2: make vs. buy (or reuse)

Check in this order and stop at the first that works:

1. Already in the codebase? Search first.
2. In the standard library or an existing dependency?
3. A well-maintained, widely used package or service? (Check: recent releases, open issues, license, security history.)
4. Build it.

Choosing 3 adds a dependency, so it goes through the change gate.

When evaluating an outside service, borrow procurement thinking:

- **SLA:** what uptime and support does it promise?
- **Lock-in:** how hard is it to leave?
- **Contract type, as a risk lens:** fixed price puts the risk on the seller, cost plus puts it on the buyer, time and materials fits short or unclear scope. For APIs, a usage-priced service is closer to cost plus: your bill grows with your traffic.

## Step 3: rough numbers (only with real inputs)

```text
ROI      = (benefit - cost) / cost
Payback  = cost / benefit per period
NPV      = sum of (cash flow in period t) / (1 + rate)^t, minus the upfront cost
```

If the user has not given costs or benefits, do not invent them. Ask, or skip this step and say so.

## Step 4: verdict

```text
Verdict: build / buy / reuse / do not do
Why: <one line>
Biggest risk: <one line>
Next step: <one line, usually: write CHARTER.md>
```
