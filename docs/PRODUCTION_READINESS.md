# Production readiness standard

This repository is tracked against the BINBAWY TECH UG production-readiness baseline. This document is a work ledger, not a claim that the project is already production-ready.

## Release gates

- [ ] Product scope, owner, target users, supported regions and acceptance criteria documented.
- [ ] Local development and cloud deployment steps are reproducible from a clean checkout.
- [ ] Required environment variables documented in `.env.example`; real secrets are never committed.
- [ ] CI passes on every pull request: syntax, tests, type checks, build and configuration validation appropriate to this stack.
- [ ] Authentication, authorization and ownership checks verified for every sensitive route and data operation.
- [ ] Database migrations are versioned; backups and restore procedure tested.
- [ ] Input validation, rate limits, safe error responses and abuse controls implemented where applicable.
- [ ] Dependency updates, vulnerability review and secret scanning are part of maintenance.
- [ ] Logs, health checks, alerting and operational runbooks exist.
- [ ] Accessibility, mobile layout, performance and browser/device compatibility checked.
- [ ] Privacy notice, terms, data retention and deletion processes reviewed where user data is handled.
- [ ] Rollback procedure and release notes prepared.
- [ ] Production deployment is approved by the owner after staging verification.

## Evidence required

Record the date, commit SHA, CI run, test results, deployment URL, smoke-test results, known limitations and rollback reference for each release. Mark a gate complete only when evidence exists.

## Safety boundaries

CI may build and test. It must not publish content, send customer communications, move money, change billing, expose private data, or deploy to production without explicit owner approval. Keep GitHub Actions permissions least-privilege and pin third-party actions to reviewed immutable SHAs before treating the workflow as hardened.
