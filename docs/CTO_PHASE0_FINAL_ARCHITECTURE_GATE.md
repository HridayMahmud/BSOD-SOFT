# CTO Final Architecture Gate — Phase 0

**Date:** 2026-11-29  
**Reviewer:** CTO (ChatGPT)  
**Status:** Technical baseline proposed; Owner approval required to exit Phase 0 and start Phase 1.  
**Scope:** Documentation/architecture only. No implementation, purchases, or deployment authorized.

## 1. Review outcome
The consolidated Phase 0 documentation is present on main and reviewed. The architecture is acceptable as a planning baseline, subject to remaining decisions. Phase 0 is not complete yet.

## 2. Owner-confirmed decisions
- Windows 11 only initially; Windows 10 out of scope.
- Central DBMS: MySQL, not PostgreSQL.
- Maximum offline lease: 14 days.
- Safe visual simulation only: no real OS bugcheck, lockout, destructive behavior, deception, or security-tool interference.
- No paid purchase or service commitment without explicit Owner approval.

## 3. CTO technical baseline
| Area | Recommendation |
|---|---|
| Web/customer/admin | Next.js + TypeScript |
| Backend | Laravel modular monolith, REST API /api/v1 |
| Browser auth | Sanctum SPA cookie/session + CSRF |
| Desktop auth | OAuth 2.0 Authorization Code + PKCE; evaluate Laravel Passport |
| Desktop credential | Windows DPAPI |
| Desktop app | C# + WPF + MVVM |
| Central DB | MySQL 8.4 LTS series; patch chosen at setup |
| Local DB | SQLite; provider must be validated |
| Transport | HTTPS |
| Offline lease | Signed, versioned payload; max 14 days |
| Signature candidate | RSA-3072 + SHA-256 + RSASSA-PKCS1-v1_5; interoperability test required |
| Key custody | Private signing keys protected server-side, never source, DB, web root or client |
| Releases | Signed manifest + SHA-256 + Windows publisher signature verification |
| Hosting candidate | Linux VPS + Nginx; provider validation pending |
| Architecture | Modular monolith; no microservices absent approved change |

## 4. Authentication
**Browser:** First-party Next.js portal uses compatible domain arrangement and Sanctum session-cookie model, CSRF, secure/HttpOnly/SameSite cookies, session rotation and server-side authorization.

**Desktop:** Treat client as public; never embed a global client secret. Authorization Code + PKCE via system browser. Specify and test callback method, scopes, token lifetimes, refresh rotation/reuse detection, revocation and OAuth server configuration before production. DPAPI protects refresh credentials. Authentication is separate from license entitlement.

## 5. License and recovery guardrails
- Online activation required; enforce entitlement and device limit transactionally.
- Lease includes version, key ID, license/activation/device binding, entitlement and validity fields.
- Validity cannot exceed 14 days or license expiry.
- Verify signature and fields before trust; define rotation and compromise response.
- Clock anomaly should trigger conservative online validation and a recovery path, not permanent lockout.
- Offline revocation is delayed until reconnect or lease expiry.
- Reinstall, transfer and lost-device recovery are supported and audited.

## 6. Data/security guardrails
- MySQL/InnoDB, utf8mb4, UTC, FKs, indexes, transactions, consistent ID strategy, monetary amounts as integer minor units.
- Enforce device caps transactionally, not application-only.
- Hash refresh/download tokens; adaptive password hashing.
- Server-side RBAC; MFA and re-auth for privileged operations.
- Audit privileged action actor, target, timestamp, reason and trace ID.
- Restrict payment evidence/release artifacts; validate uploads.
- Encrypted backups where feasible and restore drills.
- Minimize device/personal data; define retention/deletion.

## 7. Owner business decisions still open
1. Popup sync: local-only, optional cloud sync, or mandatory cloud sync?
2. Trial duration, eligibility and reset policy?
3. Device transfer frequency/limits and overrides?
4. Lifetime-license meaning and version entitlement?
5. Refund/cancellation policy and entitlement effects?
6. Payment methods, evidence retention, dispute workflow?
7. Support SLA and release-channel policy?
8. Telemetry opt-in, data collected and retention?
9. Initial localization/language?
10. Windows 11 architecture support: x64 only or ARM64 too?

These do not block a generic foundation scaffold, but they must be resolved before relevant feature phases.

## 8. Validation work required during implementation
- Test PKCE and rotating refresh token/revocation in selected Laravel OAuth solution.
- Select SQLite provider and validate packaging.
- Cross-language signature test vectors, lease verification and key rotation.
- Schema constraints, concurrent activation race test and migration strategy.
- Installer/update/signing options and cost; no assumption of free public signing.
- Verify VPS plan supports PHP extensions, Node, DB, backups, storage, queue/scheduler, TLS and budget.
- Test manifest verification, updater recovery and rollback.
- CI and secret-handling checks.

## 9. Phase 1 Foundation (not authorized yet)
Upon Owner approval, Phase 1 scope is limited to:
1. Repository layout and coding conventions.
2. Laravel API scaffold and /api/v1.
3. Next.js TypeScript scaffold.
4. WPF MVVM solution scaffold.
5. MySQL dev configuration and migration tooling.
6. SQLite desktop integration with provider decision recorded.
7. Environment templates; secrets excluded from Git.
8. Logging, exception handling and health checks.
9. Test scaffolding across components.
10. CI build/test groundwork within free-runner limits.
11. Developer setup guide and diagrams.
12. Evidence report: builds, tests, repo structure and risks.

No customer-facing features, payments, licensing issuance, updater, production deployment or paid purchases in Phase 1.

## 10. Phase 0 exit gate
- Owner confirms relevant remaining business-policy choices.
- Owner reviews/accepts or requests changes to this baseline.
- Documentation consistency is checked and decision recorded.
- Owner explicitly authorizes Phase 1.

**Owner action:** approve baseline and Phase 1, or request changes. CTO approval alone does not authorize implementation.
