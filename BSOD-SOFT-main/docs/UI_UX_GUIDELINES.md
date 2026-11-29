# UI/UX Guidelines — Phase 0

## 1. Principles
Clear, calm, predictable, accessible and non-deceptive. The visual BSOD effect is a simulation, not a real crash. Never imitate system dialogs in a way that hides the app identity or prevents exit.

## 2. Desktop navigation
Suggested main areas:
- Home / Status
- Popup Manager
- Templates
- Scheduler
- History
- License & Account
- Settings / Help

## 3. Popup editor
Fields: title, message, icon, foreground/background color, position, duration, sound, schedule and template. Provide live preview, validation, reset and cancel. Distinguish Save from Show/Test. Test preview must be clearly labeled.

## 4. Safe BSOD simulation
- Persistent visible label such as “Simulation”.
- Always provide a keyboard-accessible exit route and a visible close/stop control.
- Never suppress Windows controls, Task Manager, Alt+Tab, security tools or accessibility features.
- No fake progress that traps the user; no forced reboot/shutdown.
- Explain the simulation before first use.

## 5. Web portal
- Public pages: Home, Features, Pricing, Download, FAQ, Support, Privacy, Terms.
- Customer pages: Dashboard, Licenses, Devices, Orders, Downloads, Support, Profile/Security.
- Admin pages: Overview, Users, Licenses, Devices, Orders, Payments, Releases, Support, Audit, Settings.

## 6. Admin safety
Destructive actions require confirmation, reason and clear target identity. High-risk operations should show impact summary and require re-authentication/MFA. Never use a single ambiguous “Reset” action for different reset types.

## 7. Accessibility and responsiveness
Keyboard-first interaction, visible focus, semantic labels, sufficient contrast, scalable text, screen-reader names and non-color-only status. Web layouts must support mobile, tablet and desktop. Desktop dialogs should handle high-DPI scaling.

## 8. Design system
Define typography, spacing, color tokens, icon family, component states, empty/loading/error states and validation patterns before implementation. Keep visual design separate from business logic.

## 9. UX questions
Brand identity, light/dark theme, languages, onboarding, first-run consent, exact simulation presentation and support links require Owner input.
