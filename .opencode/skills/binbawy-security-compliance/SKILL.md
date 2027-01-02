---
name: binbawy-security-compliance
description: Threat modeling, OWASP-aligned secure development, compliance evidence, cloud identity, secrets governance, and incident readiness.
compatibility: opencode
---

# BINBAWY Security and Compliance Skill

Use for security architecture, threat modelling, secure configuration, compliance mapping, and incident preparedness.

## Professional practice modules
- **secure-code-guardian:** Apply secure design, input validation, output encoding, parameterized queries, safe file handling, and dependency hygiene.
- **security-reviewer:** Review identity, authorization, trust boundaries, session lifecycle, API exposure, and tenant isolation.
- **azure-compliance:** Use as a cloud compliance mapping reference only when Azure services or Azure control frameworks are in scope. Map controls to actual evidence; never claim certification from a checklist.
- **chaos-engineer:** Design controlled resilience tests and incident simulations. Require explicit approval for disruptive tests and production experiments.

## Minimum review checklist
- Authentication verifies issuer, audience, expiry, signature, and token purpose.
- Authorization is enforced server-side for every sensitive route.
- Secrets are server-only, scoped, rotated, and excluded from logs and source.
- Database RLS and grants match intended access.
- Inputs, file paths, URLs, payload sizes, and tool outputs are bounded and validated.
- Dependencies, build pipeline, artifacts, and deployment permissions are reviewed.
- Audit events capture actor, action, target, decision, timestamp, and correlation ID without sensitive payload leakage.
- Backups, restore tests, incident ownership, and recovery procedures are documented.

## Output
Threat model, control mapping, evidence gaps, severity-ranked findings, remediation, verification steps, and residual risk. Never claim compliance certification or penetration-test completion without evidence.
