# DevSecOps and CI/CD discipline

Automate the boring checks so the agent cannot skip them, and build security in from the first commit instead of bolting it on at the end.

## DevOps vs. DevSecOps

- **DevOps:** build, test, and deploy run automatically in CI/CD (continuous integration and continuous delivery) on every change.
- **DevSecOps:** security checks run in the same pipeline, early and every time: secret scanning, dependency audit, least privilege, and data classification.

## Security by default

An agent must never:

- commit secrets, tokens, `.env` files, or private keys
- widen permissions (cloud IAM roles, file modes, CORS rules, firewall rules) without the change gate
- disable or skip a security check to make CI green
- propose a dependency without checking that it is maintained, widely used, and spelled right (typosquatted packages are a real attack)

An agent should:

- run the project's secret scanner and dependency audit if they exist
- prefer the standard library or an existing dependency over a new one
- keep credentials in the platform's secret store, never in code or logs

## Environments

```text
dev  ->  test / QA  ->  staging (mirror of prod)  ->  production
```

An agent never tests in production. It works in dev, proves the change in test, and leaves promotion to production to a human unless the human has explicitly delegated that step.

## Deployment strategies

Pick the one with the smallest exposure and the fastest rollback that the project supports.

| Strategy | Who is exposed at first | Rollback | Use for |
| :--- | :--- | :--- | :--- |
| **Canary** | A small % of traffic | Route traffic back | High traffic services with good monitoring |
| **Blue-green** | Everyone, at the switch | Instant: switch back | Services with two identical environments |
| **Pilot** | One team or site | Move the pilot group back | Internal tools, new workflows |
| **Phased / rolling** | One batch at a time | Stop the rollout, roll back batches | Fleets, mobile staged rollouts |
| **Parallel** | Nobody depends on the new system yet | Keep using the old system | Replacing a system you cannot afford to lose (costly: you run both) |
| **Big bang** | Everyone, at once | Slow and risky | Only with explicit human approval |

## Operational change gate

Before a production change, confirm:

- [ ] It is inside an approved maintenance window, and not inside a change freeze
- [ ] The rollback (backout) plan is written and tested in staging
- [ ] Post-deploy checks are automated (health check, smoke test, error rate)
- [ ] The human approved it in this session
