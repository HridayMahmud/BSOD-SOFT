# P1-08 CI Workflow Notes

## Status and scope
GitHub Actions workflow at `.github/workflows/foundation-ci.yml`. CI conditions use step-level `hashFiles()`. Repository integrity checks fetch full history and validate the PR base-to-head diff for whitespace errors (or the previous commit range on pushes).

## Jobs
- **Repository integrity:** checks whitespace in the change range and guards against commonly named tracked secret files.
- **Backend:** Laravel/Composer validation, install and tests when `api/composer.json` exists; otherwise reports skip.
- **Web:** npm install, optional lint and build when `web/package.json` exists; otherwise reports skip.
- **Desktop:** .NET 8 build when a WPF solution or project exists; otherwise reports skip.

## Caveats
- Configuration is not proof that an Actions run passed; inspect a run after merging.
- Secret detection is a filename heuristic, not a secret scanner.
- Scaffold-specific checks require adapting to the actual scaffold and lockfiles.

## Learning note (Bangla)
CI (Continuous Integration) GitHub-এ code push বা PR হলে স্বয়ংক্রিয় checks চালায়। PR-এর ক্ষেত্রে base branch থেকে PR head পর্যন্ত পরিবর্তন যাচাই করা হয়, শুধু সর্বশেষ commit নয়। Scaffold না থাকলে নির্দিষ্ট checks skip করে পরিষ্কার বার্তা দেবে; scaffold তৈরি হলে checks চলবে।

## First observed CI run
- PR #9's Foundation CI run (run ID `46282555109`) completed all four jobs successfully.
- Repository integrity checks (whitespace and filename-based secret heuristic) executed and passed.
- Backend, web, and desktop jobs completed successfully by reporting scaffold-absent skips; no application build/tests ran because these scaffold directories/files do not yet exist.
- This is workflow verification only, not application validation.

## Filename-check refinement
The integrity scan now exempts conventional safe `.env.example` and `.env.template` files from the generic `.env*` filename rule, while continuing to flag actual `.env` files and private-key/certificate filenames. This remains a filename heuristic, not content-based secret scanning.

## Workflow repair follow-up
A subsequent repository inspection found the workflow file malformed in the secret-file scan block. The workflow was rewritten as a complete file to restore valid shell structure and implement the template exemption safely. Verification pending a new Actions run.

## Repository documentation guardrail tests
The integrity job also runs a lightweight Python unittest suite to check that the Phase 1 tracker retains all task IDs, workpack handoff files exist, and P1-02 through P1-07 are not falsely labeled as completed implementations. These checks validate repository documentation consistency only; they do not validate application code.
