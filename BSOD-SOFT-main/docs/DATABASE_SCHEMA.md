# Database Schema — Conceptual MySQL Design

**Status:** Conceptual proposal, not migrations or approved physical schema.

## 1. Conventions
Use InnoDB, utf8mb4, UTC timestamps, primary keys, foreign keys and explicit indexes. Use decimal integer minor units for money (e.g. cents/paisa) with currency code; never float for money. Define deletion/retention rules before production. Avoid storing raw passwords, payment card data, signing private keys or full secrets.

## 2. Core entities

| Table | Purpose | Important fields / relations |
|---|---|---|
| users | Customer/admin identity | id, email unique, password_hash, status, email_verified_at |
| roles | Named roles | id, name unique |
| permissions | Permission catalog | id, key unique |
| role_user | User-role mapping | user_id, role_id |
| permission_role | Role-permission mapping | role_id, permission_id |
| user_sessions | Session metadata if custom-managed | user_id, token_hash, expires_at, revoked_at |
| products | Product catalog | id, slug, name, status |
| plans | Commercial plan definitions | product_id, name, duration, device_limit |
| entitlements | Feature grants | plan_id, feature_key, value |
| licenses | License records | user_id, product_id, plan_id, status, starts_at, expires_at, source |
| devices | Registered device records | user_id, public device identifier, label, first_seen_at, last_seen_at |
| activations | License-device binding | license_id, device_id, status, activated_at, deactivated_at |
| offline_leases | Lease issuance metadata | activation_id, lease_id, issued_at, expires_at, key_id, payload_hash |
| license_events | License lifecycle history | license_id, event_type, actor_id, reason, created_at |
| transfer_requests | Customer device transfer workflow | license_id, from_device_id, to_device_id, status, reviewed_by |
| orders | Purchase intent | user_id, order_number unique, currency, total_minor, status |
| order_items | Purchased products/plans | order_id, product_id, plan_id, quantity, unit_minor |
| payments | Payment verification record | order_id, method, reference, amount_minor, status, verified_by |
| payment_evidence | Restricted evidence metadata | payment_id, storage_key, mime, size, checksum |
| releases | Desktop versions | version, channel, platform, status, published_at |
| release_assets | Installer/artifact metadata | release_id, storage_key, sha256, signature_info, size |
| download_grants | Expiring authorized download | user_id, release_asset_id, token_hash, expires_at, used_at |
| popup_templates | Optional server templates | owner/admin, title, config_json, visibility |
| support_tickets | Customer support | user_id, subject, status, priority |
| support_messages | Ticket conversation | ticket_id, author_id, body, created_at |
| announcements | Notices | title, body, starts_at, ends_at, status |
| settings | Controlled configuration | key, value_json, updated_by |
| audit_logs | Security/admin audit | actor_id, action, target_type/id, reason, metadata_json, occurred_at |

## 3. Key constraints
- `users.email`, `products.slug`, `orders.order_number`, role/permission keys unique.
- Enforce one active activation per license with transactional locking and an appropriate unique constraint strategy.
- Do not rely only on application-side checks for device limits.
- License state transitions must be validated in a transaction.
- Audit records for privileged actions should be append-only to normal application roles.
- Store only hashes of bearer/download tokens where feasible.
- Index foreign keys, status/date search fields and frequently queried license/device keys.

## 4. Sensitive data
- No card PAN/CVV storage.
- Payment evidence stored outside public web root with access control and retention limits.
- No private signing key in MySQL tables or desktop app. Use a protected secret/key-management facility.
- Device fingerprinting should be minimal, transparent and not depend solely on MAC address.

## 5. MySQL design notes
Use InnoDB transactions and foreign keys. Choose `BIGINT`/UUID strategy consistently before migrations. JSON is suitable for flexible non-critical configuration, not a substitute for relational constraints. Define backup encryption, point-in-time recovery and restore drills.

## 6. Still unresolved
ID strategy; exact enum/reference-table approach; soft-delete policy; data retention; device identifier format; payment evidence retention; audit immutability implementation; MySQL hosting topology and version patch.
