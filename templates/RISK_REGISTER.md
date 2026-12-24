# Risk register: <project>

The full catalog for larger projects. Small projects can keep risks in `RAID_LOG.md` instead.

| ID | Risk (cause, event, effect) | Category | P (1-5) | I (1-5) | Score | Trigger | Response type | Response plan | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R-1 | Because <cause>, <event> may happen, causing <effect> | Technical | 3 | 4 | 12 | <...> | Mitigate | <...> | <...> | Watching |

Score = P x I (probability and impact, each 1 to 5). 15 to 25: tell the human now. 8 to 14: watch the trigger. 1 to 7: note it.

Response types for threats: Avoid, Mitigate, Transfer, Accept, Escalate. For opportunities: Exploit, Enhance, Share, Accept, Escalate.

Status: Watching, Triggered (now an `I-n` in `RAID_LOG.md`), Closed.

When you have real dollar figures, add an EMV (expected monetary value) per risk: probability (%) x impact ($). Threats are negative. The sum of threat EMVs is a starting size for the contingency reserve.

## Reserves

| Reserve | Amount | Controlled by | Used so far |
| :--- | :--- | :--- | :--- |
| Contingency (known risks) | <tokens, time, or cost> | Agent or lead, within plan | <...> |
| Management (surprises) | <...> | Human only | <...> |
