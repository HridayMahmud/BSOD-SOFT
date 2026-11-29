# Phase 1 Learning Notes — Foundation

## What Phase 1 means
Phase 1 builds the technical skeleton before customer-facing functionality. The aim is to make components start, configure, log errors, connect to databases, and test safely.

## Component map
- Web (Next.js + TypeScript): browser interface later; currently only its framework skeleton is in scope.
- API (Laravel): centralized business rules and REST API. Clients request server-side operations rather than trust client decisions.
- Desktop (WPF + C# + MVVM): Windows client. MVVM separates screen display (View), screen state/commands (ViewModel), and data/business concepts (Model/Domain).
- MySQL: central server database; authoritative server data in future phases.
- SQLite: local desktop database for limited local state; not a replacement for central authority.
- CI: automated checks on changes so errors are caught before merging.

## Safe engineering habits
- Secrets are not source code. .env.example contains placeholders, not credentials.
- Reports distinguish passed, failed, skipped and not yet available.
- A scaffold is not a finished product; features require separate phases and approval.
- App remains a harmless, clearly labelled visual simulator with visible exit controls.

## Status note
This note explains foundation intent. It does not claim framework code, builds, migrations or tests are already implemented.