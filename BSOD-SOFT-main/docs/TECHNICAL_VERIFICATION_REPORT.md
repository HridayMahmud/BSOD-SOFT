# Technical Verification Report — Phase 0

**Checked:** 2026-11-29  
**Scope:** Public official/vendor documentation review. Not a build or deployment test.

## MySQL
Oracle identifies MySQL 8.4 as an LTS series. It is a reasonable central DBMS baseline for the Owner-selected MySQL direction. Use the latest supported patch at deployment time. Official: https://dev.mysql.com/doc/refman/8.4/en/mysql-releases.html and https://dev.mysql.com/doc/relnotes/mysql/8.4/en/

## SQLite
SQLite is a self-contained embedded SQL database and is suitable in principle for desktop local settings/cache. Select a .NET provider separately and verify its bundled/native SQLite engine. Official: https://www.sqlite.org/index.html and https://www.sqlite.org/chronology.html

## WPF / .NET 10
Microsoft documents .NET 10 as LTS and WPF support for .NET 10. Visual Studio 2026 is required for .NET 10 SDK development per current Microsoft guidance. Compatible candidate for Windows 11 target; exact Windows 11 build, architecture and packaging remain to be decided. Official: https://dotnet.microsoft.com/en-us/platform/support/policy and https://learn.microsoft.com/en-us/dotnet/desktop/wpf/whats-new/

## Laravel 13 / PHP
Laravel 13 deployment documentation requires PHP 8.3 or higher and specified PHP extensions. Hosting must support required extensions, Composer deployment, safe document root, writable storage/cache, HTTPS, scheduler and any queue workers. Official: https://laravel.com/framework/docs/13.x/deployment

## Sanctum
Laravel describes Sanctum as suitable for first-party SPA authentication and simple token-based API authentication. For first-party SPA, cookie/session + CSRF is the intended model; do not use long-lived bearer tokens in browser localStorage. Desktop client credentials need a separate design. Official: https://laravel.com/framework/docs/13.x/sanctum

## Next.js deployment
Next.js supports Node.js server, Docker and static export; static export has limited feature support. A self-hosted Node server should sit behind a reverse proxy such as Nginx. Official: https://nextjs.org/docs/app/getting-started/deploying and https://nextjs.org/docs/pages/guides/self-hosting

## Password storage
OWASP recommends adaptive password hashing such as Argon2id, with tuned parameters. Never store plaintext passwords or use fast general-purpose hashes for passwords. Official: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

## Windows DPAPI
.NET exposes Windows DPAPI via ProtectedData for protecting data using current-user or machine credentials. Suitable candidate for local desktop refresh credential protection; not a substitute for signed lease verification. Official: https://learn.microsoft.com/en-us/dotnet/standard/security/how-to-use-data-protection

## Windows code signing
Microsoft describes Microsoft Store MSIX signing and non-Store signing options; public distribution has cost/reputation implications. Do not assume a self-signed certificate is suitable for public users. Official: https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options

## Outcome
The above technologies are technically plausible candidates. No specific hosting plan was verified, no code was built, no packages installed, and no end-to-end compatibility test was run. Technical research is not formal CTO approval.


## Authentication design clarification
Laravel's official Sanctum documentation distinguishes SPA cookie/session authentication from personal API tokens. Sanctum SPA mode uses Laravel's cookie-based session and CSRF protections; it does not by itself define the complete desktop OAuth/PKCE authorization-code and rotating-refresh-token lifecycle. Desktop authentication is therefore explicitly left as a CTO decision. Official: https://laravel.com/framework/docs/13.x/sanctum and https://laravel.com/framework/docs/13.x/authentication

## MySQL backup / recovery
MySQL 8.4 documentation describes full backup methods and point-in-time recovery using binary logs. The chosen hosting plan must expose a reliable backup/restore method; the project must test restores rather than relying only on provider claims. Official: https://dev.mysql.com/doc/refman/8.4/en/backup-and-recovery.html and https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery.html

## Review-date note
The MySQL 8.4 release notes were generated 2026-11-26 and list 8.4.13.1 dated 2026-11-24. Select the latest supported patch at deployment time, not by freezing this report's patch number. Official: https://dev.mysql.com/doc/relnotes/mysql/8.4/en/

## Important limitation
These checks are public documentation reviews, not compatibility tests on the user's chosen hosting provider or actual project source.
