# Development Roadmap — Phase 0 Plan

## Gate 0 — Architecture & Feasibility (current)
- Inspect full repository and verify current files/branch/history.
- Confirm requirements, system boundaries, technology compatibility and hosting.
- Finalize conceptual database/API/security/licensing designs.
- Complete all Phase 0 documents and consistency review.
- CTO review followed by explicit Owner approval.

**Exit criteria:** documented decisions, unresolved-risk register, architecture approval and Owner go-ahead.

## Phase 1 — Foundation (blocked)
- Create repository structure and coding standards.
- Establish Laravel API, Next.js app and WPF solution.
- Configure MySQL/SQLite, migrations, environments and CI.
- Add logging, error handling, test scaffolding and secure configuration.
- No feature work until Phase 0 gate passes.

## Phase 2 — Identity & Admin foundation
- Registration, verification, login, password reset, roles/permissions, MFA.
- Admin dashboard shell and audit logging.

## Phase 3 — Licensing & Device Management
- License plans and grants, activation, one-device default, transfer workflow.
- Signed 14-day offline leases, refresh, revocation and recovery.

## Phase 4 — Desktop Popup Core
- WPF shell, popup editor, preview, templates, scheduler and history.
- Safe simulation behavior and local SQLite persistence.

## Phase 5 — Customer Portal & Commerce
- Customer dashboard, orders, manual payment verification, downloads and support.

## Phase 6 — Release & Update System
- Signed artifacts, release channels, secure download grants, update verification and rollback policy.

## Phase 7 — QA, Security & Release
- Functional, accessibility, compatibility, security, recovery, installer and restore testing.
- Staging, release candidate, documentation and production readiness review.

## Change control
Any change to approved stack, safety boundary, license policy or supported OS requires a documented proposal and Owner/CTO approval. Keep implementation, test evidence and planning claims distinct.
