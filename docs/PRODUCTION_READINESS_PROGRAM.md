# BINBAWY TECH UG — Production Readiness Programme

Updated: 2026-12-28

This register tracks the connected `binbawy-droid` repositories inspected for production-readiness work. Every readiness change is proposed on a separate draft pull request. A successful baseline CI run means the configured checks passed; it does not certify the application as production-ready.

## Repository register

| Repository | Baseline PR | Baseline CI | Current scope / known blocker |
|---|---:|---|---|
| [SSEMAMBO-DEHIA](https://github.com/binbawy-droid/SSEMAMBO-DEHIA) | [#21](https://github.com/binbawy-droid/SSEMAMBO-DEHIA/pull/21) | Passed | Main company site and Command Centre; scheduled executive brief still has an unresolved main-branch failure. Existing import-path repair is draft PR #20. |
| [DEHIAGPT](https://github.com/binbawy-droid/DEHIAGPT) | [#12](https://github.com/binbawy-droid/DEHIAGPT/pull/12) | Passed | Electron installer and app tests/build pass in baseline; formal security audit and signed release remain outstanding. |
| [eslam-billing-system-](https://github.com/binbawy-droid/eslam-billing-system-) | [#16](https://github.com/binbawy-droid/eslam-billing-system-/pull/16) | Passed | Web/desktop/Android billing; package lockfile is inconsistent, so baseline temporarily uses npm install. Review existing release workflows before production release. |
| [ai-creator-hub-app-factory](https://github.com/binbawy-droid/ai-creator-hub-app-factory) | [#6](https://github.com/binbawy-droid/ai-creator-hub-app-factory/pull/6) | Passed | Bun install, type/lint/build checks pass; add automated product-level tests. |
| [snap2youtube](https://github.com/binbawy-droid/snap2youtube) | [#3](https://github.com/binbawy-droid/snap2youtube/pull/3) | Passed | Next.js, Supabase and YouTube OAuth; no committed npm lockfile, so dependency reproducibility remains a release task. |
| [cyberspace-jarvis-desktop](https://github.com/binbawy-droid/cyberspace-jarvis-desktop) | [#3](https://github.com/binbawy-droid/cyberspace-jarvis-desktop/pull/3) | Passed | Node 24 tests/build pass; desktop permission, cloud runtime and signed release gates remain. |
| [eslam-medical-assistant-](https://github.com/binbawy-droid/eslam-medical-assistant-) | [#2](https://github.com/binbawy-droid/eslam-medical-assistant-/pull/2) | Passed | Build/type checks pass; health-data privacy, authorization and clinical safety review remain. |
| [PAT-INTERNATIONAL](https://github.com/binbawy-droid/PAT-INTERNATIONAL) | [#1](https://github.com/binbawy-droid/PAT-INTERNATIONAL/pull/1) | Passed | Vite/React build and type checks pass; product acceptance and privacy gates remain. |
| [Hirabah-Application](https://github.com/binbawy-droid/Hirabah-Application) | [#1](https://github.com/binbawy-droid/Hirabah-Application/pull/1) | Passed | Vite/React build and type checks pass; confirm product scope and data model. |
| [Balongo-tech-](https://github.com/binbawy-droid/Balongo-tech-/pull/1) | [#1](https://github.com/binbawy-droid/Balongo-tech-/pull/1) | Passed | Vite/React build and type checks pass; confirm product scope and data model. |
| [BINBAWYTECH-AI](https://github.com/binbawy-droid/BINBAWYTECH-AI) | [#1](https://github.com/binbawy-droid/BINBAWYTECH-AI/pull/1) | Passed | Bun install and build pass; Firebase rules, server authorization and PWA data isolation remain. |
| [Bobi](https://github.com/binbawy-droid/Bobi) | [#2](https://github.com/binbawy-droid/Bobi/pull/2) | Passed | Build/type checks pass; README identifies ISP registration/model-bundle routes as local-only until server-side authorization is added. Package lockfile is inconsistent. |
| [eve-chat-template](https://github.com/binbawy-droid/eve-chat-template) | [#1](https://github.com/binbawy-droid/eve-chat-template/pull/1) | Passed | Node 26/pnpm typecheck and build pass; auth, database and multi-user configuration require deployment-specific verification. |
| [YouTube-clipping-tool](https://github.com/binbawy-droid/YouTube-clipping-tool) | [#2](https://github.com/binbawy-droid/YouTube-clipping-tool/pull/2) | Passed | Python source compile passes; public upload auth, durable jobs/storage and production limits remain. |
| [openultron-skydive](https://github.com/binbawy-droid/openultron-skydive) | [#1](https://github.com/binbawy-droid/openultron-skydive/pull/1) | Baseline passed | Existing project CI/installer workflows still need separate resolution; preserve upstream license and attribution. |
| [kaggle-auto-pipeline](https://github.com/binbawy-droid/kaggle-auto-pipeline) | [#1](https://github.com/binbawy-droid/kaggle-auto-pipeline/pull/1) | Passed | Existing scheduled pipeline fails at model upload because Kaggle credentials are missing; GitHub artifact quota is exhausted. Tracked in [issue #2](https://github.com/binbawy-droid/kaggle-auto-pipeline/issues/2). |
| [student-hub-website](https://github.com/binbawy-droid/student-hub-website) | [#3](https://github.com/binbawy-droid/student-hub-website/pull/3) | Passed | Static HTML/XML checks pass; accessibility, links, privacy and staging smoke tests remain. |
| [binbawy-business-os](https://github.com/binbawy-droid/binbawy-business-os) | [#3](https://github.com/binbawy-droid/binbawy-business-os/pull/3) | Passed | Knowledge Desk and Property Hub builds pass; Property Hub ESLint configuration is still missing and must be added before lint is considered complete. |
| [ai-agency-control-centre](https://github.com/binbawy-droid/ai-agency-control-centre) | [#11](https://github.com/binbawy-droid/ai-agency-control-centre/pull/11) | Documentation only | Repository currently documents a prototype/skill; standalone app source and execution engine are not yet present in the default branch. |
| [CYBERSPASE-BugHunter](https://github.com/binbawy-droid/CYBERSPASE-BugHunter) | [#4](https://github.com/binbawy-droid/CYBERSPASE-BugHunter/pull/4) | Passed | Python tests pass after adding the missing test-client dependency and scoping pytest to `tests`; authorized-scope safeguards remain mandatory. |
| [shipguard](https://github.com/binbawy-droid/shipguard) | [#1](https://github.com/binbawy-droid/shipguard/pull/1) | Passed | FastAPI source compiles; automated test suite and GitHub App webhook replay/security tests are still outstanding. |
| [Alpha-trade-dashboard-](https://github.com/binbawy-droid/Alpha-trade-dashboard-/pull/1) | [#1](https://github.com/binbawy-droid/Alpha-trade-dashboard-/pull/1) | Documentation only | Only a README exists; no dashboard source or defined trading/data scope is present. |
| [the-students-hub](https://github.com/binbawy-droid/the-students-hub) | — | Blocked | Repository is empty; source code is required before CI or production work can be built. |
| [kidds-vedio](https://github.com/binbawy-droid/kidds-vedio) | — | Blocked | Repository is empty; source code is required before CI or production work can be built. |
| [binbawy-droid](https://github.com/binbawy-droid/binbawy-droid) | — | Not an app | GitHub profile repository; excluded from application production-readiness work. |

## Cross-project production gates

1. Merge readiness PRs only after owner review; none of these changes authorizes production deployment.
2. Reconcile missing or inconsistent dependency lockfiles and pin third-party GitHub Actions to immutable commit SHAs.
3. Add meaningful automated tests where baseline checks currently skip tests.
4. Complete project-specific authorization, RLS/Firebase rules, privacy and abuse-control tests.
5. Verify secrets, external providers, cloud storage, backups and restore procedures.
6. Add health checks, structured logs, alerts, staging smoke tests and rollback instructions.
7. Require explicit owner approval before production deployment, payments, external messages, publishing or destructive changes.

## Current programme totals

- 25 repositories inspected.
- 22 draft pull requests opened.
- 18 repositories have a successful configured production-quality baseline run.
- 2 repositories have documentation-only readiness proposals.
- 2 repositories are empty and blocked on source code.
- 1 repository is a GitHub profile, not an application.

These counts describe the GitHub baseline programme only. They are not a count of production-ready products.
