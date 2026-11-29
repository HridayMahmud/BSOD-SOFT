# P1-08 CI Workflow Notes

## Status and scope
A GitHub Actions workflow has been added at `.github/workflows/foundation-ci.yml`. This is actual workflow configuration, not evidence that its jobs have run successfully.

## Jobs
- **Repository integrity:** whitespace check and a guard against commonly named tracked secret files.
- **Backend:** conditionally runs when `api/composer.json` exists; Composer validation, dependency install and Laravel tests.
- **Web:** conditionally runs when `web/package.json` exists; npm install, optional lint, and build.
- **Desktop:** conditionally runs on Windows when a WPF solution or project exists; builds it using .NET 8.

## Important caveats
- These jobs have not been verified in GitHub Actions yet.
- The secret-file check is only a basic filename heuristic, not a full secret scanner.
- The backend, web and desktop jobs may need adjustments to align with the eventual scaffold layout and toolchain.
- P1-08 must not be marked verified until an Actions run has been inspected.

## Learning note (Bangla)
CI (Continuous Integration) হলো GitHub-এ code push/PR হলে স্বয়ংক্রিয়ভাবে কিছু check চালানো। এই workflow-তে project scaffold এখনো না থাকলে backend/web/desktop job skip হবে; scaffold যুক্ত হলে job-গুলো build/test চালানোর চেষ্টা করবে। Repository-integrity job প্রতিবার চলবে।
