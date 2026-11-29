# P1-02 — Backend Foundation Implementation Handoff

## Assignment
BACKEND-01 / coding agent. This task is Phase 1 foundation only. Work on a dedicated branch and open a PR to main. Do not merge your own PR.

## Goal
Generate a clean Laravel API project scaffold under `api/` for BSOD Popup Pro. Do not hand-author an incomplete framework skeleton when the official Composer scaffold can be used in a local environment. Record exact Laravel and PHP versions.

## Required scope
1. Generate a fresh Laravel application under `api/` using supported Composer tooling and document exact commands/versions.
2. Configure API-only initial structure and versioned `/api/v1` route namespace; do not add business features.
3. Add a safe health/status endpoint (`GET /api/v1/health`) returning minimal application status, without secrets, host details, filesystem paths, DB credentials or stack traces.
4. Add structured application logging defaults and safe error-handling conventions; no secret or sensitive payload logging.
5. Provide `.env.example` only with placeholders. Do not commit `.env`, tokens, keys or credentials.
6. Add setup instructions, run instructions, and basic automated tests for the health endpoint and failure behavior where applicable.
7. Keep authentication, licensing, payments, customer data, updater and production deployment out of scope.
8. Maintain docs/LEARNING_NOTES.md and docs/CODE_WALKTHROUGH.md with Bangla explanations of actual scaffold components. Do not describe code that does not exist.
9. Update tracker with verifiable evidence (command output summaries, versions, tests).

## Security and architecture constraints
- Laravel modular monolith; API prefix `/api/v1`.
- MySQL is the planned central DBMS, but this task must not require a production DB or insert customer data.
- Do not introduce a global desktop client secret or authentication implementation in this task.
- Safe visual-only simulator; no real Windows bugcheck, lockout, destructive or deceptive behavior.
- No paid dependencies, service, purchase or deployment.
- Avoid unnecessary dependencies and commit only generated project files and task-relevant docs.

## Acceptance criteria
- [ ] Fresh clone setup documented and reproducible.
- [ ] PHP and Composer requirements documented.
- [ ] API scaffold is a real official Laravel scaffold, not a mocked skeleton.
- [ ] `/api/v1/health` responds with minimal safe payload.
- [ ] Test suite passes in the local environment and evidence is recorded.
- [ ] `.env.example` is safe; secrets are absent.
- [ ] Learning notes and code walkthrough explain actual code in simple Bangla.
- [ ] PR opened; task not marked done until review.

## Report back
Summarize files added, commands run, versions, tests and results, limitations, security review notes, and what the learner should understand. Keep task status 'in progress' until evidence and review are complete.
