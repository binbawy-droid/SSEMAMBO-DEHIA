---
name: binbawy-fullstack-engineering
description: Full-stack implementation, TypeScript and Python engineering, database design and optimization, DevOps, and containerized application delivery.
compatibility: opencode
---

# BINBAWY Full-Stack Engineering Skill

Use for scoped feature implementation, bug fixes, data models, backend/frontend work, database optimization, and build/release engineering.

## Professional practice modules
- **fullstack-guardian:** Trace UI-to-API-to-database flows; preserve auth, RBAC, validation, accessibility, observability, and error states.
- **typescript-pro / python-pro:** Use strict typing, small cohesive modules, explicit error handling, dependency pinning, secure defaults, and tests. Match the repository's established language and runtime.
- **database-optimizer / sql-pro:** Use parameterized queries, appropriate indexes, bounded pagination, transaction boundaries, query-plan inspection, RLS, and migration rollback strategy. Prevent N+1 queries and unbounded scans.
- **devops-engineer / container-app:** Build reproducible CI, health checks, graceful shutdown, secret injection, non-root containers, resource limits, and deploy/rollback runbooks.

## Workflow
1. Inspect repository conventions, schema, types, existing tests, and current branch.
2. Write a small implementation plan and acceptance criteria.
3. Implement the narrowest compatible change.
4. Add or update tests for happy paths, failures, authorization, and edge cases.
5. Run the available checks; report exact commands and results.
6. Request independent review before declaring production readiness.

## Controls
Do not deploy, merge to main, publish packages, modify production data, rotate production credentials, or spend money without explicit owner approval. Never run untrusted generated code on the host; use a restricted sandbox. Never write secrets to source, logs, or client-side variables.

## Output
List changed files, design decisions, migrations, tests/checks, observed results, known gaps, and approvals required.
