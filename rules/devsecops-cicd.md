# DevSecOps and CI/CD discipline

Automate the boring checks so the agent cannot skip them, and build security in from the first commit instead of bolting it on at the end.

## DevOps vs. DevSecOps

- **DevOps:** build, test, and deploy run automatically in CI/CD on every change.
- **DevSecOps:** security checks run in the same pipeline, early and every time: secret scanning, dependency audit, least privilege, and data classification.

## Security by default

An agent must never:

- commit secrets, tokens, `.env` files, or private keys
- widen permissions (IAM roles, file modes, CORS, firewall rules) without the change gate
- disable a security check to make CI green
- add a dependency without checking that it is maintained and widely used

An agent should:

- run the project's secret scanner and dependency audit if they exist
- prefer the standard library or an existing dependency over a new one
- keep credentials in the platform's secret store, never in code

## Environments

```text
dev  ->  test / QA  ->  staging (mirror of prod)  ->  production
```

Never test in production. An agent works in dev, proves it in test, and only a human promotes to production unless the human has explicitly delegated that step.

## Deployment strategies (lowest risk first)

| Strategy | Blast radius | Use for |
| :--- | :--- | :--- |
| **Blue-green** | Very low; instant switch back | Services with two identical environments |
| **Canary** | Very low; small % of traffic first | High traffic services with good monitoring |
| **Phased / rolling** | Low to medium | Fleets, mobile staged rollouts |
| **Pilot** | Low; one team or site | Internal tools, new workflows |
| **Parallel** | Low, but costly | Replacing a system you cannot afford to lose |
| **Big bang** | Highest | Only with explicit human approval |

## Operational change gate

Before a production change, confirm:

- [ ] It is inside an approved maintenance window, and not inside a change freeze
- [ ] The rollback (backout) plan is written and tested in staging
- [ ] Post-deploy checks are automated (health check, smoke test, error rate)
- [ ] The human approved it in this session
