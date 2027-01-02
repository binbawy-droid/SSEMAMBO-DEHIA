---
name: binbawy-quality-security
description: Independent code review, application security, secure coding, test strategy, reliability testing, and chaos engineering.
compatibility: opencode
---

# BINBAWY Quality and Security Review Skill

Use for independent reviews, release readiness, security audits, test design, and resilience checks.

## Professional practice modules
- **code-reviewer:** Review diffs for correctness, maintainability, regressions, compatibility, data integrity, and missing tests. Prioritize actionable findings.
- **security-reviewer:** Threat-model assets, actors, trust boundaries, attack surfaces, authentication, authorization, and abuse cases.
- **secure-code-guardian:** Apply OWASP guidance, validate input, encode output, protect secrets, use least privilege, secure session/token handling, and defend against injection/SSRF/CSRF/XSS.
- **test-master:** Build layered tests: unit, integration, contract, end-to-end, authorization, and regression. Test negative cases and failure modes.
- **chaos-engineer:** Propose safe fault-injection tests for timeouts, retries, worker crashes, duplicate delivery, dependency outages, lease expiry, and partial failure. Never run disruptive tests against production without owner approval.

## Review priorities
Critical: credential exposure, auth bypass, arbitrary code execution, financial/production action without approval, destructive data loss.
High: cross-tenant access, RLS gaps, privilege escalation, unsafe deserialization, unbounded resource consumption, broken transaction/lease semantics.
Medium: weak validation, missing observability, retry/idempotency defects, inadequate test coverage.
Low: maintainability and documentation.

## Output
Return findings by severity with file/line references, exploit or failure scenario, impact, recommended fix, and test to prove remediation. If no findings, state validation limits. Do not approve merely because a build passes.
