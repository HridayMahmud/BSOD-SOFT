# Offline License Policy — Phase 0 Proposal

## Owner-approved policy
Maximum offline lease duration: **14 days**.

## Proposed lifecycle
1. Initial activation requires online server verification.
2. Desktop authenticates the customer/device and requests activation.
3. Server validates license state, product entitlement and active-device limit.
4. Server issues a signed lease with a validity window no longer than 14 days.
5. Desktop verifies signature using embedded public key and stores the lease.
6. Offline use is permitted only within the valid lease and its entitlements.
7. On reconnect, desktop revalidates; server may issue a replacement lease.
8. If lease expires before successful revalidation, paid features are restricted with clear recovery guidance.

## Limitation
A fully offline device cannot receive immediate remote revocation. A revoked license may continue to work under the last valid lease until reconnect or expiry.

## Required design
- Use vetted asymmetric signature implementation and canonical payload serialization.
- Private signing key remains server-side, preferably in protected key storage.
- Lease includes schema version, key id, lease id, license id, activation id, product, entitlements, issued-at, not-before and expiry.
- Validate all fields, signature, expiry, activation binding and supported schema.
- Define public-key rotation, emergency key compromise, clock rollback and legitimate recovery.
- Protect refresh credentials using Windows DPAPI where appropriate.
- Audit activation, issue, refresh, transfer, reset and revoke events.
- Provide recovery after reinstall, hardware replacement or lost local data.

## Unresolved
Exact algorithm/format; key custody; clock strategy; grace period; device binding; recovery workflow; support policy.
