# Phase 1 Foundation Tracker

Status: P1-01 repository hygiene and setup documentation underway on branch phase1-foundation. This is not a build-completion report.

| ID | Work | Status | Evidence / acceptance |
|---|---|---|---|
| P1-01 | Repo hygiene, root setup docs, branch workflow and conventions | In progress | PR review; README, .gitignore, this tracker |
| P1-02 | Laravel backend scaffold | Not started | API starts; health check; config/secrets safe |
| P1-03 | MySQL foundation | Not started | Migration/rollback evidence |
| P1-04 | Next.js foundation | Not started | App starts; lint/type checks |
| P1-05 | WPF/MVVM foundation | Not started | Win11 build evidence |
| P1-06 | SQLite persistence foundation | Not started | Persistence tests; provider decision |
| P1-07 | Test groundwork | Not started | Baseline tests and commands |
| P1-08 | CI groundwork | Not started | CI evidence, no secret exposure |
| P1-09 | CTO foundation review | Not started | Build/test report, learning notes and handover |

## Initial conventions

- Task branches and PRs target main.
- Never commit secrets, real customer data, private signing keys or credentials.
- Environment templates use safe placeholders.
- Every implemented task should include evidence, practical tests, Bangla learning notes and a walkthrough of code actually written.
- Do not mark tasks complete without verification.
- Owner policy and approval gates must be respected.
