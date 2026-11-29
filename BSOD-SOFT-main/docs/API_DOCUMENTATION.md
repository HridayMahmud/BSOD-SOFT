# REST API Contract — Phase 0 Draft

**Base path proposal:** `/api/v1`  
**Transport:** HTTPS only  
**Format:** JSON  
**Status:** Endpoint inventory, not implemented routes.

## 1. API conventions
- Use consistent JSON envelopes and stable error codes.
- Validate all input server-side; reject unknown/invalid fields where practical.
- Use pagination for collections, bounded page sizes, UTC ISO-8601 timestamps and idempotency keys for retryable financial/activation operations.
- Return correct HTTP status codes; never expose stack traces, SQL, secrets or internal paths.
- Apply rate limits to login, password reset, activation, payment submission, download grants and support attachments.
- Version breaking changes under `/api/v2`.

## 2. Identity
| Method | Endpoint | Purpose | Access |
|---|---|---|---|
| POST | `/auth/register` | Create account | Public, rate-limited |
| POST | `/auth/login` | Browser session login | Public, rate-limited |
| POST | `/auth/logout` | End browser session | Authenticated |
| POST | `/auth/forgot-password` | Request reset | Public, rate-limited |
| POST | `/auth/reset-password` | Reset password | Reset token |
| POST | `/auth/verify-email` | Verify address | Signed/limited |
| GET | `/me` | Current account | Authenticated |

## 3. Customer
- `GET /licenses`
- `GET /licenses/{licenseId}`
- `GET /licenses/{licenseId}/devices`
- `POST /licenses/{licenseId}/transfer-requests`
- `GET /orders`
- `POST /orders`
- `POST /orders/{orderId}/payment-submissions`
- `GET /downloads`
- `POST /downloads/{assetId}/grants`
- `GET /support/tickets`
- `POST /support/tickets`
- `POST /support/tickets/{ticketId}/messages`

## 4. Desktop client
- `POST /desktop/activations` — validate account/license/device and register activation.
- `POST /desktop/leases/issue` — issue signed lease for an authorized activation.
- `POST /desktop/leases/refresh` — revalidate and issue updated lease.
- `POST /desktop/activations/{activationId}/heartbeat` — optional last-seen update; must not be required for offline operation.
- `POST /desktop/activations/{activationId}/deactivate` — voluntary deactivation.
- `GET /desktop/releases/{channel}/latest` — release metadata.
- `POST /desktop/download-grants` — create short-lived authorized download grant.

## 5. Admin
- `GET /admin/users`, `GET /admin/licenses`, `GET /admin/orders`, `GET /admin/payments`
- `POST /admin/licenses` — grant license with source, duration and reason.
- `PATCH /admin/licenses/{id}` — controlled status/expiry change.
- `POST /admin/licenses/{id}/revoke`
- `POST /admin/licenses/{id}/reset-activation`
- `POST /admin/transfers/{id}/approve` and `/reject`
- `POST /admin/payments/{id}/verify` and `/reject`
- `POST /admin/releases` and `/publish`
- `GET /admin/audit-logs`

All admin routes require explicit permissions, MFA policy and audit events.

## 6. Activation transaction
1. Authenticate client/account.
2. Validate license status, product, dates and entitlement.
3. Lock license row/activation scope transactionally.
4. Enforce active-device cap.
5. Create or reuse activation; reject conflicts with a clear recovery route.
6. Create signed lease; store lease metadata and audit event.
7. Return lease payload, key identifier and server time.

## 7. Error contract
Suggested stable codes: `AUTH_REQUIRED`, `MFA_REQUIRED`, `VALIDATION_FAILED`, `LICENSE_NOT_FOUND`, `LICENSE_EXPIRED`, `LICENSE_REVOKED`, `DEVICE_LIMIT_REACHED`, `ACTIVATION_CONFLICT`, `LEASE_EXPIRED`, `DOWNLOAD_GRANT_EXPIRED`, `RATE_LIMITED`, `SERVER_ERROR`.

## 8. Security rules
- Browser SPA uses cookie session + CSRF, not long-lived API token in localStorage.
- Desktop secrets are separate from browser sessions and protected at rest.
- Never return private signing keys.
- Download grants are random, short-lived, single-purpose and stored hashed.
- Log correlation IDs but redact passwords, bearer tokens, lease secrets and payment evidence.
- Define CORS allowlist; do not use wildcard credentialed CORS.

## 9. Open items
Exact request/response JSON schemas, pagination envelope, desktop token model, idempotency semantics, API rate thresholds, error mapping, API docs tooling and deprecation policy.
