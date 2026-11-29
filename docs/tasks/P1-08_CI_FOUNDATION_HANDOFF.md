# P1-08 CI Foundation — Agent Handoff

Add GitHub Actions foundation checks in task branch and PR.
- Workflow on pull requests to main and branch pushes.
- Run checks only for components present: API, web, Windows desktop builds/tests.
- Avoid paid tools, exposing secrets or broad permissions. Least privilege.
- Pin action versions where feasible and note supply-chain limitations.
- Gracefully skip missing scaffolds without labeling skipped checks as passing tests.
- Document workflow and evidence from a real run.

Acceptance: reviewed and executed in GitHub; PR.