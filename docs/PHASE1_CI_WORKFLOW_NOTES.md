# P1-08 CI Workflow Notes

## Status and scope
GitHub Actions workflow at `.github/workflows/foundation-ci.yml`. Configuration has been reviewed and adjusted to avoid job-level scaffold detection conditions. Checks are guarded at the step level, where `hashFiles()` is supported.

## Jobs
- **Repository integrity:** checks whitespace errors in the latest commit and guards against commonly named tracked secret files.
- **Backend:** Laravel/Composer validation, install and tests when `api/composer.json` exists; otherwise reports skip.
- **Web:** npm install, optional lint and build when `web/package.json` exists; otherwise reports skip.
- **Desktop:** .NET 8 build when a WPF solution or project exists; otherwise reports skip.

## Caveats
- Configuration is not proof that an Actions run passed; inspect a run after merging.
- Whitespace check covers the latest commit only.
- Secret detection is a filename heuristic, not a secret scanner.
- Scaffold-specific checks require adapting to the actual scaffold and lockfiles.

## Learning note (Bangla)
CI (Continuous Integration) GitHub-এ code push বা PR হলে স্বয়ংক্রিয় checks চালায়। এখানে scaffold না থাকলে নির্দিষ্ট checks skip করে পরিষ্কার বার্তা দেবে; scaffold তৈরি হলে checks চলবে। `hashFiles()` condition job-level নয়, step-level ব্যবহার করা হয়েছে।
