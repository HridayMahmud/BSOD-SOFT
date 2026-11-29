# Authentication & Authorization Design — Phase 0 Technical Review

**Status:** Technical recommendation for CTO review; not implemented.

## 1. Separate browser and desktop trust models

### Browser (Next.js first-party portal)
Recommended model: Laravel Sanctum SPA cookie/session authentication.
- Next.js and API must share the same top-level domain (for example `app.example.com` and `api.example.com`).
- Use HTTPS, secure + HttpOnly + SameSite cookies, session rotation, CSRF token flow and strict allowed-origin configuration.
- Do not store session identifiers or long-lived bearer credentials in `localStorage`.
- Apply session invalidation on password reset, account suspension and admin security events.

This follows Laravel's documented SPA approach; Sanctum SPA mode uses Laravel session cookies rather than API tokens.

### Desktop (WPF public client)
Desktop is a public client: any secret embedded in the installer can be extracted. Never embed a global client secret.
Recommended candidate flow for CTO decision:
1. User selects Sign in.
2. Desktop opens the system browser for account authentication.
3. A short-lived, one-time authorization code is returned to a loopback callback or custom URI.
4. Desktop exchanges it using PKCE (Proof Key for Code Exchange) with a per-attempt verifier.
5. Server issues a short-lived access credential and a rotating refresh credential.
6. Desktop protects refresh credential with Windows DPAPI; access credential stays in memory where practical.
7. Logout/revoke removes server-side refresh session and local protected credential.

**Important:** Laravel Sanctum does not automatically provide a complete OAuth/PKCE desktop flow or refresh-token rotation. Choose a supported OAuth implementation (e.g. Laravel Passport) or design a narrowly scoped first-party desktop device-session protocol and threat-review it. CTO must choose before implementation.

## 2. Authorization model
- Role-Based Access Control (RBAC) is enforced on the server for every admin endpoint.
- Roles are bundles of permissions; do not hardcode role-name checks throughout controllers.
- Suggested roles: customer, support_agent, license_manager, finance_operator, release_manager, super_admin.
- Sensitive actions require permission + reason + audit event; high-risk actions require MFA/re-authentication.
- Customer ownership checks must prevent IDOR (Insecure Direct Object Reference): a user can access only their own license/order/ticket/device.
- Desktop access token identifies the account/device session; license entitlement is still checked independently.

## 3. Credential policy proposal
- Access token lifetime: 10–15 minutes (proposal; CTO to approve).
- Refresh token: opaque random high-entropy value, stored hashed server-side, rotated on every successful refresh.
- Reuse detection: if a previously rotated refresh token is presented, revoke the token family/session and require sign-in.
- Revoke sessions on logout, password reset, account disablement, suspicious reuse and device deactivation.
- Rate-limit login, code exchange, refresh and recovery endpoints.

## 4. Admin account security
- Mandatory MFA for privileged roles.
- Separate privileged account from ordinary customer account where practical.
- Re-authentication for grant/revoke/refund/release publication/role changes.
- Log actor, target, reason, timestamp, source IP (subject to privacy policy) and correlation ID.
- No shared admin accounts.

## 5. Recovery
- Lost device: customer signs in to web portal and requests transfer; server invalidates old activation/refresh session according to policy.
- Lost local credential: sign in again; old refresh session can be revoked.
- Password reset: revoke sessions according to policy and require fresh authentication.
- Admin recovery: documented break-glass account, offline recovery codes, alerting and audit trail; never bypass MFA silently.

## 6. Open CTO decisions
OAuth/PKCE implementation choice; desktop callback method; access-token lifetime; refresh-token lifetime/rotation; MFA provider and recovery; session revocation semantics; account deletion and retention.
