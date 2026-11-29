# Security Plan — Phase 0 Design

## 1. Threat model
Assets: accounts, licenses, device activations, signing keys, payments/evidence, release binaries, support data and admin controls. Threats include credential stuffing, session theft, privilege escalation, forged leases, device-limit bypass, download tampering, malicious uploads, insider misuse, SQL injection, XSS/CSRF, server compromise and data loss.

## 2. Identity and access
- Passwords: adaptive password hashing; Argon2id preferred where supported and benchmarked. Never plaintext or fast SHA-256 password hashes.
- Browser: secure, HttpOnly, SameSite cookies; CSRF protection; session rotation and revocation.
- Admin: MFA required, least privilege, separate permissions, re-authentication for critical operations.
- Desktop: distinct client authentication; short-lived access credential and revocable refresh credential are a proposal, not final.
- Rate limit login, password reset, verification, activation, download and admin endpoints.

## 3. Offline licensing
- Owner policy: max 14-day offline lease.
- Server signs canonical lease payload with asymmetric private key held outside the desktop application.
- Client embeds only public verification key(s); verify signature, product, activation, entitlement and validity window.
- Key identifier and rotation plan required; compromise requires emergency revoke/rollover procedure.
- Fully offline revocation is delayed until reconnect or lease expiry.
- Clock rollback detection must be conservative and include legitimate recovery; never create permanent lockout from ordinary clock correction.
- Bind lease to activation record; do not use MAC address alone.

## 4. Local secrets and data
- Protect refresh credentials with Windows DPAPI, scoped to current user unless a documented machine-wide requirement exists.
- Do not store passwords or server signing keys locally.
- Restrict local database/file ACLs; minimize personal/device data; provide clear uninstall/data retention behavior.

## 5. API and web
- Validate input, parameterize database access, use output encoding, CSRF protection, strict CORS, secure headers and rate limits.
- Admin authorization must be server-side for every action; hiding buttons is not authorization.
- Uploads: allowlist file types, verify content, cap size, randomize storage names, store outside public root, scan where feasible, authorize every retrieval.
- Avoid detailed error disclosure and secret-bearing logs.

## 6. Downloads and updates
- Store immutable release artifacts in protected storage.
- Publish SHA-256 digest and verify downloaded bytes.
- Hash alone does not prove publisher authenticity if both file and hash are compromised; verify a trusted digital signature / signed release manifest.
- Define Authenticode signing or Store distribution; certificate custody, timestamping, verification and incident response required.
- Update client must verify signature before execution/install; define rollback and downgrade policy.

## 7. Operations
- TLS, secret management, least-privilege service accounts, database network isolation, patching, encrypted backups, restore drills, monitoring and incident response.
- Audit privileged actions with actor, target, timestamp, reason and correlation ID.
- Restrict audit log modification to tightly controlled operational role.
- Define retention and privacy notice before collecting telemetry.

## 8. Security acceptance tests
Authentication/session, RBAC matrix, CSRF/XSS/SQLi, rate limits, token revocation, lease tampering/expiry/rollback, device cap races, download tampering, upload abuse, backup restore and admin audit completeness.

## 9. References
OWASP Password Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html  
Laravel Sanctum: https://laravel.com/framework/docs/13.x/sanctum  
Microsoft DPAPI: https://learn.microsoft.com/en-us/dotnet/standard/security/how-to-use-data-protection  
Microsoft Windows code signing: https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options

**Status:** Design plan only. No security implementation or penetration test has been performed.
