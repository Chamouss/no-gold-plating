---
name: feasibility-check
description: Runs a five-minute check before building something new. Produces a one-paragraph business case, a reuse vs. buy vs. build decision, optional ROI, NPV, and payback (only from real numbers), and a four-line verdict. Use when the user proposes a new feature, tool, or project, asks whether something is worth building, or when the agent is about to write custom code, add a dependency, or adopt a service that might already exist.
license: MIT
---

# feasibility-check

The cheapest code is the code you do not write. Spend five minutes here before you spend five hours building.

## What to produce

The four-line verdict at the end of this page, with the business case above it. Keep the whole answer under 20 lines.

## Step 1: one-paragraph business case

- **Problem:** who has it and how often.
- **Current state:** what they do today, with evidence.
- **Future state:** what changes when this exists.
- **Success measure:** one number that would prove it worked.

If you cannot fill "Problem" from the user's words or the repo, ask before going further.

## Step 2: reuse, buy, or build

Check in this order and stop at the first that works:

1. Already in the codebase? Search for it first.
2. In the standard library or an existing dependency?
3. A well-maintained, widely used package or service? Check recent releases, open issues, license, and security history.
4. Build it.

Option 3 adds a dependency, so it goes through the change gate.

For an outside service, check:

- **SLA:** promised uptime, rate limits, support, deprecation policy.
- **Lock-in:** how hard it is to leave, and whether you can export your data.
- **Pricing:** who carries the cost risk, using the classic contract types as a lens:

| Pricing | Contract type it resembles | Who carries the cost risk |
| :--- | :--- | :--- |
| Flat-rate plan | Firm fixed price | The seller |
| Usage pricing (a fixed rate per unit) | Time and materials | You, for how many units you use |
| Their actual costs plus a fee | Cost plus | You, for all of it |

## Step 3: rough numbers (only with real inputs)

```text
ROI     = (benefit - cost) / cost                         above 0: worth it
Payback = cost / benefit per period                       shorter is better
NPV     = sum of benefit_t / (1 + rate)^t, minus cost     above 0: worth it
```

ROI is return on investment. Payback is how many periods until the benefit covers the cost. NPV (net present value) discounts future benefits, because money later is worth less than money now; `rate` is the discount rate per period and `t` counts periods from 1.

If the user has not given costs, benefits, or a discount rate, do not invent them. Ask, or skip this step and say so.

## Step 4: verdict

```text
Verdict: reuse / buy / build / do not do
Why: <one line>
Biggest risk: <one line>
Next step: <one line, usually: write CHARTER.md>
```
