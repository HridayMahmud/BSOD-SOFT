# BSOD Popup Pro — Project Master

**Document status:** Phase 0 planning baseline  
**Owner:** Project Owner  
**Technical lead:** CTO (ChatGPT)  
**Architecture agent:** ARCHITECT-01

## 1. Product purpose
BSOD Popup Pro is a Windows desktop application that displays configurable, safe, visual blue-screen-style simulation screens and manages user-created popups. It must never cause a real operating-system crash, alter boot configuration, prevent access to Windows, disable recovery, or mislead users into believing the machine has actually crashed.

## 2. Product surfaces
- **Windows desktop client:** WPF / C# candidate; popup creation, preview, scheduling, history, settings, license status.
- **Public website:** product information, pricing, FAQ, downloads, support and legal/privacy pages.
- **Customer dashboard:** account, licenses, devices, activation transfer requests, downloads, orders/payments and support.
- **Super Admin portal:** user/license/device/order/payment/release/support/settings management and audit trail.
- **Backend:** Laravel REST API candidate, serving web and desktop clients.
- **Central database:** MySQL (Owner-selected DBMS); MySQL 8.4 LTS is the technical baseline candidate.
- **Local database:** SQLite candidate for desktop-only settings and local state.

## 3. Roles and authority
- Project Owner decides product/business policy and approves major scope changes.
- CTO reviews and approves technical architecture and phase gates.
- ARCHITECT-01 researches, inspects, documents, proposes, identifies risks and teaches. It does not declare itself CTO or approve its own architecture proposals.

## 4. Owner decisions recorded
- Windows 11 is the minimum supported OS for initial release. Windows 10 Home/Pro support is not required.
- Offline license lease maximum is 14 days.
- Central DBMS selection is MySQL, not PostgreSQL. The exact server version and operations policy remain technical review items.

## 5. Safety boundaries
- Visual simulation only; no kernel driver, bugcheck trigger, bootloader changes, startup lockout, persistence tricks, destructive payload, credential collection, or anti-uninstall behavior.
- Every simulation must have a visible and accessible exit/close mechanism, except any user-configured presentation duration that still cannot obstruct Windows control.
- No feature may suppress Task Manager, security tools, accessibility controls or Windows recovery.

## 6. Commercial model
- Free, trial, promotional, complimentary, time-limited and lifetime entitlements may be issued.
- Admin-granted complimentary licenses are supported.
- Default policy: one active device per license, with a customer-requestable transfer flow.
- Initial payment verification may be manual. No payment gateway is selected.
- Prices, tax, refunds and regional payment methods require Owner policy.

## 7. Phase policy
Phase 0 covers repository inspection, feasibility, requirements, architecture, security, documentation and planning. Phase 1 is BLOCKED and must not begin until CTO review and explicit Owner approval.

## 8. Acceptance principles
A release candidate must pass documented functional, security, accessibility, compatibility, installer/update and recovery tests. Claims of build/test completion require actual recorded execution evidence.
