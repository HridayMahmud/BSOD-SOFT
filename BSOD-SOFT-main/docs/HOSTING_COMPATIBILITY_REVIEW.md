# Hosting Compatibility Review — Phase 0

**Status:** Requirements-based assessment. No provider or hosting plan supplied; no live account test performed.

## 1. Laravel 13 API requirements
Official Laravel 13 deployment documentation specifies PHP >= 8.3 and required extensions including Ctype, cURL, DOM, Fileinfo, Filter, Hash, Mbstring, OpenSSL, PCRE, PDO, Session, Tokenizer and XML. Also verify PDO MySQL driver, Composer deployment, writable `storage` and `bootstrap/cache`, correct document root to Laravel `public`, HTTPS, environment configuration and supported database connectivity.

## 2. Next.js website / portal
Next.js Node.js server and Docker deployment support all features; static export has limited feature support. Self-hosting guidance recommends a reverse proxy such as Nginx in front of the Node server. A shared host that only offers PHP/MySQL does not automatically meet Next.js server requirements.

## 3. Worker and scheduler
Confirm whether product features require queues (email, payment evidence processing, notifications) and scheduled tasks (lease cleanup, expiry notices, reports). If required, hosting must support reliable long-running queue workers and cron/scheduler execution. A web-only PHP request environment is insufficient for reliable background jobs.

## 4. Hosting capability matrix

| Capability | Laravel API | Next.js portal | Assessment |
|---|---|---|---|
| PHP 8.3+ and required extensions | Required | Not applicable | Must verify |
| MySQL 8.4-compatible server | Required | Not applicable | Must verify exact DB version/features |
| Node.js server process | Not required | Required for full feature set | Shared hosting may restrict |
| Nginx/reverse proxy | Recommended | Recommended for self-host | VPS typically offers control |
| Composer/SSH deployment | Strongly recommended | Build/deploy toolchain required | Verify plan |
| Cron/scheduler | Conditional/likely | Conditional | Verify |
| Persistent queue worker | Conditional/likely | Not typical Next.js requirement | Verify |
| Private file storage | Required for protected assets | Not applicable | Verify ACL and capacity |
| Backups + restore access | Required | App files/config also require backup | Verify policy and test |
| TLS/custom domains | Required | Required | Verify |

## 5. Preliminary conclusion
A Linux VPS with Nginx, PHP-FPM, Node.js process management, MySQL and private storage is the most controllable deployment candidate. This is not a purchase recommendation and no provider has been selected.

A cPanel/shared-hosting plan may host Laravel only if all requirements are supported; it may not host a full Next.js server or persistent queue worker. Static-exporting Next.js could reduce hosting needs but only if selected app features permit it.

## 6. Exact checks before selecting a plan
Request written answers from provider:
1. PHP 8.3+ and all Laravel-required extensions?
2. PDO MySQL driver and exact MySQL version?
3. Can document root point to Laravel `/public`?
4. SSH and Composer available?
5. Node.js version and persistent process support?
6. Can Next.js `npm run start` remain running?
7. Cron and supervised queue workers supported?
8. Private storage outside public web root?
9. Automated backups, retention, downloadable restore and restore cost?
10. CPU/RAM/process limits, bandwidth, inode and storage limits?
11. TLS, custom subdomains, firewall and outbound SMTP restrictions?
12. Renewal price, support, migration/export and cancellation terms?

**Owner action needed only when choosing a hosting plan:** provide provider name and plan details for a concrete compatibility check. Do not buy yet.
