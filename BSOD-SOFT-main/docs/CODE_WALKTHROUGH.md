# Code Walkthrough Plan — No Application Code Yet

## 1. Current state
The supplied ZIP contains documentation only (`demo.txt` in the original archive). No application source code exists in the supplied evidence. Therefore there is no real code to walk through yet.

## 2. Planned solution walkthrough order
When implementation is approved, every feature walkthrough should explain:
1. **WHAT:** Featureটি কী করে?
2. **WHY:** কেন দরকার?
3. **HOW:** ধাপে ধাপে কীভাবে কাজ করে?
4. **FLOW:** UI থেকে API/database পর্যন্ত data flow।
5. **FILES:** কোন file/class-এর দায়িত্ব কী?
6. **SECURITY:** কোন validation/permission দরকার?
7. **TEST:** কীভাবে প্রমাণ করব যে কাজ করছে?

## 3. Proposed first walkthrough topics
- Repository structure and solution projects.
- WPF MVVM: View, ViewModel, Model and command.
- Laravel route → middleware → controller → service → repository/model.
- MySQL migration and relationship.
- API request/response and validation.
- License activation and 14-day signed lease.
- SQLite local settings.
- Unit test and integration test.

## 4. Teaching rule
Explain in simple Bangla with English technical terms and short examples. Do not claim code exists before it is committed. Each feature should be reviewed with the Owner before moving to the next dependent feature.
