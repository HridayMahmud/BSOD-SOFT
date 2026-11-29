# System Architecture — Phase 0 Proposal

## 1. Architecture style
Proposed: **Modular Monolith** backend with clearly separated modules and REST API. This avoids premature microservice operations while allowing future extraction if scale justifies it.

## 2. High-level topology
```mermaid
flowchart LR
  W[WPF Windows Client] -->|HTTPS REST| API[Laravel API]
  WEB[Next.js Website + Customer Portal] -->|HTTPS| API
  ADMIN[Admin Portal] -->|HTTPS| API
  API --> DB[(MySQL)]
  W --> LOCAL[(SQLite)]
  API --> STORE[Private Release Storage]
  API --> MAIL[Email Provider]
  API --> AUDIT[Audit Events]
```

## 3. Logical modules
- Identity & Access: registration, login, email verification, password reset, sessions, roles and permissions.
- Customer: profile, account state, support preferences.
- Catalog & Entitlements: products, plans, features, trials and complimentary grants.
- Licensing: licenses, activations, signed offline leases, renewals and revocations.
- Device Management: device registration, active-device cap, transfer requests and admin reset.
- Orders & Payments: orders, manual payment submissions, verification, refunds/status.
- Downloads & Releases: version metadata, release channels, private download authorization, hashes and signatures.
- Popup Content: templates and user settings if cloud sync is in scope; local popup data remains usable offline.
- Support: tickets, replies and attachments with strict validation.
- Admin & Audit: privileged operations, immutable event history, reason fields.
- Notifications & Settings: email notices, system configuration and feature flags.

## 4. Desktop client layers
- Presentation: WPF views, view models, commands and UI state.
- Application: use cases and orchestration.
- Domain: popup, schedule, entitlement and license rules.
- Infrastructure: API client, SQLite repositories, logging, update client.
- Platform: Windows notifications, startup integration only with explicit consent, installer integration.
- Security: lease verification, protected local credentials and signed-update verification.

## 5. Data ownership
- MySQL is authoritative for users, entitlements, licenses, activations, orders, payments, releases and audit records.
- SQLite stores local settings, cached metadata and local popup configuration. It is not authoritative for paid entitlement.
- Desktop cache must never be trusted by the server as proof of payment or license ownership.

## 6. Authentication boundaries
- Browser SPA: Laravel session-cookie authentication with CSRF protection is preferred for first-party web UI.
- Desktop: separate device/client authentication flow; do not reuse browser cookies as desktop credentials.
- Admin: mandatory MFA proposal, least-privilege RBAC and re-authentication for sensitive actions.
- Sanctum is a candidate for SPA/API token support; token lifetime and desktop credential lifecycle require explicit design.

## 7. Network and trust boundaries
All external communication uses HTTPS/TLS. The desktop treats API responses as untrusted until validated. Lease signatures are verified locally using a public key; signing private keys remain server-side. Downloads require authorization and integrity/authenticity verification.

## 8. Deployment topology proposal
- Linux VPS with Nginx reverse proxy.
- Laravel application and queue worker under managed process supervision.
- MySQL database with restricted network access and automated backups.
- Next.js Node.js server behind Nginx, or static export only if selected features permit it.
- Private release object storage or protected server storage, never a public directory with guessable filenames.
- Separate staging and production environments.

## 9. Architecture decisions still requiring CTO review
Exact .NET target and packaging; SQLite provider; API versioning; Sanctum/desktop token design; signature algorithm and lease schema; storage provider; queue/mail provider; logging/monitoring stack; hosting plan and cost; backup RPO/RTO.
