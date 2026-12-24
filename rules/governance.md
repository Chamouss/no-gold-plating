# Governance: environments, data, and compliance

Rules about who may do what, where, and with which data. Short, strict, and boring on purpose.

## Separation of environments

| Environment | Agent may | Agent may not |
| :--- | :--- | :--- |
| **dev** | Read, write, run, reset | Use real customer data |
| **test / QA** | Run tests, seed fake data | Change shared config without the gate |
| **staging** | Deploy approved builds, run smoke tests | Treat it as a playground |
| **production** | Read dashboards and logs if allowed | Write, migrate, or deploy without a human yes in this session |

## Data classification

Classify before you copy, log, or paste.

| Class | Examples | Rule |
| :--- | :--- | :--- |
| **Public** | Docs, marketing copy | Free to use |
| **Internal** | Source code, architecture notes | Keep inside the org's tools |
| **Confidential** | Customer records, contracts, financials | Never into prompts, logs, fixtures, or test snapshots |
| **Restricted** | Secrets, keys, health or payment data | Never read unless the task requires it; never store or echo |

## Least privilege

- Use the narrowest token, role, or scope that gets the task done.
- Ask before using an admin credential.
- Do not grant yourself or another agent more access to get unstuck. Stop and ask.

## Audit trail

Every decision that changes scope, risk, or production goes in a log (`CHANGE_LOG.md` or `RAID_LOG.md`, or your final report if the project keeps neither) with a date and who approved it. If it is not written down, it did not get approved.

## Compliance

If the project is regulated (health, finance, privacy, accessibility), the compliance requirements are acceptance criteria, not nice-to-haves. Use Waterfall or Hybrid (see [methodology-router.md](methodology-router.md)) and route every change through the gate.
