# BSOD Popup Pro

BSOD Popup Pro is a safe, visual-only blue-screen simulator and popup manager. It must never trigger a real Windows bugcheck, disable security/recovery features, lock out users, or perform destructive actions. Simulation must remain clearly identifiable and provide visible exit controls.

## Current status

- Phase 0 architecture documents are preserved in BSOD-SOFT-main/docs/ (legacy archive folder).
- CTO Phase 0 gate and Phase 1 plan are in docs/.
- Phase 1 Foundation has started on branch phase1-foundation; implementation remains foundation-only.
- Windows 11 is the minimum target; Windows 10 is unsupported.
- Central DB: MySQL. Desktop: WPF/C# and SQLite. Web: Next.js/TypeScript. API: Laravel modular monolith.

## Intended workspace layout

- web/: Next.js + TypeScript application
- api/: Laravel API application
- desktop/: WPF desktop application (C# / MVVM)
- docs/: architecture, decisions, guides, reports
- scripts/: non-secret development utilities

The layout is a target structure; directories are created as their respective foundation tasks are implemented.

## Phase 1 scope

Foundation scaffolding, configuration, developer setup, logging, exception boundaries, database tooling, test scaffolds and CI groundwork only. No product features, payment processing, production licensing, updater or production deployment in this phase.

## Owner approval gates

No paid service or purchase without Owner approval. No Phase 2 or feature implementation without a separate review and approval gate.
