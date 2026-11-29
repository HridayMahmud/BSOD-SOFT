# Deployment Guide — Phase 0 Proposal

## 1. Environments
Maintain separate local development, staging and production environments. Never reuse production secrets or customer data in development. Store secrets in environment/secret management, not source control.

## 2. Proposed topology
- Nginx reverse proxy with HTTPS.
- Laravel API served by PHP-FPM on a supported PHP runtime.
- MySQL database bound to private network/firewall rules.
- Next.js Node.js server behind reverse proxy, unless all required pages/features can safely be statically exported.
- Queue worker and scheduler supervised as separate processes where needed.
- Private artifact storage for installers and payment evidence.

## 3. Laravel host checklist
Confirm PHP >= 8.3 for Laravel 13 and all required PHP extensions; Composer access; writable `storage` and `bootstrap/cache`; correct document root pointing to `public`; HTTPS; cron/scheduler; long-running queue worker support; process limits; database version; backup access; SSH/deployment access; log access; environment variable management.

A generic cPanel label does not prove compatibility. Test the exact hosting plan. Shared hosting may restrict queue workers, process supervision, document-root configuration and Node.js services.

## 4. Next.js hosting
A Node.js server or Docker deployment supports full Next.js feature set. Static export has limited feature support. Self-hosted deployments should use a reverse proxy such as Nginx in front of the Node server.

## 5. Database operations
- Private network access only; least-privilege DB account.
- Automated encrypted backups and documented retention.
- Point-in-time recovery if supported by chosen MySQL setup.
- Scheduled restore drills.
- Schema migrations run through controlled deployment step.
- Never expose DB port publicly without strict reason and controls.

## 6. Desktop release distribution
Use immutable versioned release artifacts. Keep SHA-256 digest and trusted signature/manifest. Use short-lived download grants. Verify downloaded installer authenticity before installation/update. Define signing key custody, timestamping, emergency revocation and rollback.

## 7. Pre-deployment checklist
TLS and domain; secrets; PHP/extensions; Composer; Node version; MySQL; queue/scheduler; storage ACLs; backups; monitoring; error reporting; admin MFA; rate limits; email delivery; download authorization; release verification; restore test.

## 8. Provider selection
No hosting provider or plan has been selected. Do not purchase until the checklist, monthly cost, resource limits, backups, support and renewal terms are reviewed.
