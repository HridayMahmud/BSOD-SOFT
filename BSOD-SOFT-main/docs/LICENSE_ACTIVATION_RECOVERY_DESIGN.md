# License, Activation & Recovery Design — Phase 0 Technical Review

**Owner policy:** Offline lease maximum 14 days.  
**Status:** Detailed technical proposal; CTO approval required.

## 1. Core concepts
- **License:** customer entitlement to use a product/plan.
- **Device:** registered installation/device record.
- **Activation:** server-side binding between a license and a device.
- **Offline lease:** time-limited, server-signed proof of entitlement.
- **Refresh session:** credential allowing the desktop to re-authenticate; not itself proof of license ownership.

## 2. Activation sequence
1. Desktop authenticates the account/device session.
2. Client submits product ID, license key or selected entitlement, device installation ID and supported client version.
3. Server validates account status, license state, product, start/end dates and policy.
4. Server begins a DB transaction and locks the license/activation scope.
5. Server enforces the one-active-device default. Concurrent activation attempts must not both succeed.
6. Server creates/updates activation and writes audit event.
7. Server issues a signed lease with expiry no later than `issued_at + 14 days` and no later than license expiry.
8. Client verifies signature and fields before storing lease.

## 3. Lease envelope recommendation
Transport envelope:
```json
{
  "schema": "bsod.lease.v1",
  "key_id": "lease-signing-2026-01",
  "payload_b64url": "<exact UTF-8 payload bytes, base64url>",
  "signature_b64url": "<signature over decoded payload bytes>"
}
```
The signature covers the exact decoded payload bytes. The client verifies those bytes before parsing JSON. This avoids needing PHP and .NET to independently serialize JSON into identical canonical byte sequences.

Suggested payload fields:
- `schema_version`
- `lease_id`
- `license_id`
- `activation_id`
- `product_id`
- `device_binding_id`
- `issued_at_utc`
- `not_before_utc`
- `expires_at_utc`
- `entitlements`
- `key_id`

Use UTC Unix timestamps or strict RFC 3339 UTC strings consistently. Reject unknown critical schema versions, missing required fields, invalid times, mismatched product/device/activation and expired leases.

## 4. Signature algorithm candidate
Recommended interoperability candidate: **RSA 3072 + SHA-256 + RSASSA-PKCS1-v1_5** for the initial PHP OpenSSL ↔ .NET implementation, because both ecosystems expose mature support for this established format. This is a proposal, not an approved cryptographic decision. Keep algorithm and key ID explicit in a versioned envelope; do not silently accept algorithm downgrade.
- Private key stored only in protected server-side key storage, not source code, database rows or desktop package.
- Desktop embeds one or more public verification keys.
- Key rotation supports current and next public keys during transition.
- Emergency key compromise requires server-side issuance stop, client update/recovery plan and incident communication.

Do not choose Ed25519 merely because it is modern: verify first-party PHP/OpenSSL and target .NET runtime support and interoperability before adopting it.

## 5. Offline time and clock rollback
- Persist last successfully verified server time and lease metadata in DPAPI-protected local state.
- On each launch, compare system UTC with the last trusted observation and lease boundaries.
- A material backward clock jump should mark the lease state as suspicious and require online revalidation; do not permanently lock the user out based only on a clock anomaly.
- Offline elapsed time cannot be perfectly trusted against a device owner with local administrator control. Document this limitation honestly.
- Do not invent a grace duration; Owner/CTO must define it.

## 6. Recovery cases
| Case | Proposed behavior |
|---|---|
| Internet unavailable, valid lease | Continue permitted offline functionality |
| Lease expired, internet available | Revalidate and issue a new lease if eligible |
| Lease expired, still offline | Restrict licensed features; preserve user data and show reconnect instructions |
| App reinstall, same device | Re-authenticate and recover activation/lease from server |
| Device replacement | Customer transfer request; server deactivates old binding before new activation |
| Device lost/stolen | Customer/admin revokes activation and refresh session |
| Clock rollback suspected | Ask for online revalidation; provide support recovery path |
| Signing key rotated | Accept trusted current/previous public keys according to signed rotation policy |

## 7. Abuse and concurrency controls
- Enforce active-device cap in a database transaction with row-level locking or equivalent uniqueness strategy.
- Idempotency key for activation retries.
- Rate-limit activation and lease issuance.
- Audit all grant, activate, refresh, transfer, reset, suspend and revoke events.
- Never rely solely on MAC address or a single easily changed hardware attribute.
- Device fingerprinting must be minimal, transparent and privacy-documented.

## 8. Unresolved policy choices
Transfer frequency/limits; grace behavior; device identifier composition; license key display/recovery; exact clock tolerance; support override; trial reset policy; lifetime-license meaning; revocation and refund interaction.
