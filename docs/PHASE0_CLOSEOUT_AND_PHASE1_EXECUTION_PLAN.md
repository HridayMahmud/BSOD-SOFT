# Phase 0 Closure Worklist and Phase 1 Execution Plan

Date: 2026-11-29
Branch: cto-phase0-final-gate
Status: CTO proposal; Owner approval is still required before Phase 1 execution.

## A. Proposed policy defaults for Owner decision
Recommendations only; none become product policy until Owner approves.

| Policy | CTO recommended default | Rationale |
|---|---|---|
| Popup configuration sync | Local-only initially; cloud sync later as opt-in | Minimize initial privacy/server scope |
| Trial | No trial in Foundation; define before commercial release | Keep licensing out of foundation |
| Device transfer | Recovery workflow with cooldown and support override; define limits before licensing | Balance recovery and abuse control |
| Lifetime license | Lifetime access to purchased version; major upgrades separately defined | Avoid entitlement ambiguity |
| Refunds | Written policy before payment integration | Avoid implementation assumptions |
| Payments | No provider commitment; manual workflow only if Owner chooses | Budget/provider remain unconfirmed |
| Support | Best-effort published response target, no SLA commitment | Establish expectations |
| Telemetry | Opt-in, minimal diagnostics, no personal content | Privacy by design |
| Localization | English first; Bangla considered later | Keep MVP scope controlled |
| Windows architecture | x64 initially; ARM64 later unless Owner needs it | Simplify build/test matrix |

## B. Phase 0 closeout checklist
- [x] Windows 11, MySQL and 14-day lease Owner decisions recorded.
- [x] Phase 0 documents merged to main and reviewed at document level.
- [x] CTO baseline and Phase 1 scope recorded in branch.
- [ ] Owner policy decisions reviewed and recorded.
- [ ] Repository-wide structure and consistency pass completed.
- [ ] OAuth, signing, SQLite and hosting assumptions explicitly marked unvalidated.
- [ ] Owner authorizes Phase 1.

## C. Phase 1 sequence
### P1-01 Repository and development environment
Deliverables: repo layout, branch/PR rules, README setup, gitignore, environment templates, no committed secrets. Acceptance: clean clone instructions work; structure/conventions documented.
### P1-02 Backend foundation
Deliverables: Laravel scaffold, API v1 routing, environment configuration, exception handling, logging, health endpoint. Acceptance: local backend starts; health endpoint works; secrets not in Git.
### P1-03 Database foundation
Deliverables: MySQL dev connection, migration baseline, schema conventions and rollback workflow. Acceptance: fresh migration and rollback verified.
### P1-04 Web foundation
Deliverables: Next.js TypeScript scaffold, routing/layout, lint/type-check configuration, API client boundary. Acceptance: local app starts and checks pass.
### P1-05 Desktop foundation
Deliverables: WPF solution, MVVM structure, application shell, configuration and logging/error boundary. Acceptance: Windows 11 development build starts; no simulator/license features yet.
### P1-06 Local persistence
Deliverables: SQLite provider selection, connection/configuration and migration approach. Acceptance: dev/test sample record persists across restart; provider decision documented.
### P1-07 Test groundwork
Deliverables: backend test scaffold, web checks, desktop tests where practical and test guidance. Acceptance: test commands documented and baseline tests run with evidence.
### P1-08 CI groundwork
Deliverables: free-tier CI workflow if feasible. Acceptance: CI run evidence; platform limits reported.
### P1-09 Foundation review
Deliverables: build/test report, tracker, learning notes and walkthrough for code actually written, handover. Acceptance: CTO review and Owner gate for next phase.

## D. Agent assignment draft (only after Owner approval)
- BACKEND-01: P1-02; no licensing/payment features.
- DB-ENGINEER-01: P1-03 and SQLite validation assistance; no production data.
- FRONTEND-01: P1-04.
- DESKTOP-01: P1-05 and P1-06.
- QA-01: P1-07, acceptance evidence; not release approver.
- DEVOPS-01: P1-08, only free/approved resources.
- DOCS-01: setup docs and P1-09 evidence.
- SECURITY-01: foundation security review, no unsupported claims.
- ARCHITECT-01: review deviations and maintain diagrams/decisions; not gate approver.
CTO owns sequencing and integration review; Owner alone authorizes Phase 1.

## E. Phase 1 exclusions
No popup product features, cloud sync, payment processing, production license issuance, updater, telemetry collection, deployment, purchases, real OS crash behavior, lockout or destructive features.

## F. Owner approval record
- [ ] Approve CTO architecture baseline.
- [ ] Approve Phase 1 Foundation scope.
- [ ] Confirm/revise policy defaults in section A.
- [ ] Authorize Phase 1 agents.
Nothing is considered approved until Owner explicitly approves in conversation.
