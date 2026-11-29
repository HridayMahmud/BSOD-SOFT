# Product Requirements — Phase 0 Baseline

## 1. Scope
A safe Windows 11 desktop utility for creating and presenting visual BSOD-style screens and configurable popups, supported by a website, customer portal, admin portal and licensing API.

## 2. Functional requirements

### Desktop
- Create, edit, duplicate, preview and delete popup configurations.
- Configure title, message, icon, colors, position, duration, sound and display behavior.
- Provide built-in templates and a safe visual BSOD simulation mode.
- Schedule popup display and view local history.
- Provide visible Stop/Close controls and predictable exit behavior.
- Display account, license, activation and offline lease status.
- Work offline within a valid server-signed lease and supported local functionality.
- Recover gracefully from network failure, app restart and Windows restart.

### Customer portal
- Register/login, verify email, reset password and manage profile.
- View owned licenses, entitlements, active devices and lease/activation status.
- Submit device transfer requests and view request outcomes.
- View orders, payment status, authorized downloads and support tickets.

### Admin portal
- Search/manage customers, licenses, devices, orders, payments and releases.
- Grant free/trial/complimentary/time-limited/lifetime licenses.
- Extend, suspend, revoke, reset activation and approve/reject transfer requests.
- Manually verify payments with evidence and reason.
- Manage support, announcements and controlled settings.
- Require a reason and audit event for sensitive operations.

### Backend
- Provide versioned REST API, validation, authorization, rate limiting and audit logging.
- Enforce entitlement and active-device rules server-side.
- Issue signed offline leases with maximum 14-day validity.
- Provide expiring download authorization and release metadata.

## 3. Non-functional requirements
- Security: least privilege, secure password hashing, MFA for admins, TLS, secrets separation, signed leases and release integrity.
- Reliability: transactions for activation/payment/admin operations; backup and restore procedures.
- Privacy: collect only necessary personal/device information; document retention and deletion.
- Performance: define measurable API/UI targets before release; avoid claiming targets until tested.
- Accessibility: keyboard operation, readable contrast, screen-reader labels and non-color-only status.
- Maintainability: modular code, automated tests, migrations, versioned API and documented decisions.
- Compatibility: Windows 11 only for initial release; exact minimum build and x64/ARM64 support to be decided.

## 4. Safety requirements
The application must not trigger an actual Windows bugcheck, modify boot configuration, block access to Windows, disable security/recovery tools, hide itself deceptively, or collect credentials. Simulated screens must remain user-exitable.

## 5. Business rules
- Default one active device per license.
- Device transfers use customer request and server-side approval/reset rules.
- Offline lease maximum: 14 days.
- Revocation cannot be immediate while the device is fully offline.
- Free/complimentary licenses are first-class entitlements, not payment bypass hacks.
- Manual payment verification is the initial proposal; no gateway has been selected.

## 6. Open questions
Popup cloud sync vs local-only; exact trial rules; refund policy; license transfer frequency/limits; supported Windows 11 build; x64/ARM64; installer format; localization; telemetry opt-in; support SLA; data retention.
