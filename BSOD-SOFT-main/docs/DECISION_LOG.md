# BSOD Popup Pro — Decision Log

## DEC-014 — Offline License Duration
- **Status:** OWNER APPROVED
- **Decision:** Maximum offline lease duration is **14 days**.
- Initial activation requires online verification.
- Server issues a digitally signed lease after validating account, license and activation.
- Client verifies signature locally with public key.
- Revalidation occurs when connectivity returns.
- Offline revocation cannot be immediate; it takes effect on reconnect or lease expiry.
- Signing private key remains server-side.
- Signature format, clock rollback, key rotation and recovery remain technical design items.

## DEC-015 — Supported Windows Version
- **Status:** OWNER APPROVED
- **Decision:** Windows 11 is the minimum supported OS for initial release. Windows 10 Home/Pro support is not required.

## DEC-016 — Central DBMS
- **Status:** OWNER SELECTED
- **Decision:** Use **MySQL** as the central server DBMS; PostgreSQL is not selected for this project.
- MySQL 8.4 LTS is the technical baseline candidate, subject to CTO confirmation of supported patch, hosting and operations.

## Stack proposals requiring CTO review
- WPF + C# + .NET 10 LTS desktop client.
- SQLite local desktop database and selected .NET provider.
- Laravel 13 REST API.
- Next.js + TypeScript website/customer/admin interface.
- Linux VPS + Nginx deployment.
- Laravel Sanctum for first-party SPA session/API support.

## Other product rules currently recorded
- Safe visual simulation only; never cause a real OS crash or block user control.
- Default one active PC per license.
- Free, trial, promotional and complimentary license grants are supported.
- Manual payment verification is the initial proposal; no payment gateway selected.

## Superseded
- Seven-day offline duration is superseded by DEC-014 and must not be used as current policy.
