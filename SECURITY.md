# Security Policy

## Supported deployment

The production website is hosted on Vercel and uses Supabase Auth and Postgres. Security is a shared responsibility: platform controls do not replace application authorization, database row-level security, or careful handling of credentials.

## Reporting a vulnerability

Do not publish exploit details, credentials, customer data, or proof-of-concept attacks in a public issue.

Report suspected vulnerabilities privately to the repository owner through GitHub's private vulnerability reporting feature, if enabled. Include:
- Affected page, endpoint, or component.
- Impact and realistic attack prerequisites.
- Minimal reproduction steps using accounts and data you control.
- Suggested remediation, if known.

Do not test against other users, attempt service disruption, access private records, or upload malicious payloads to production.

## Security baseline

- Administrator actions must be authorized by trusted server-side claims and database policies, never by a hidden button or client-side role label alone.
- Public browser code may contain only Supabase publishable keys. Secret and service-role keys belong in server-side secret storage.
- Every exposed table must have deliberate grants and row-level security policies.
- User-supplied content must be rendered as text or safely encoded; URLs must be restricted to HTTP or HTTPS before they become links.
- Changes to authentication, authorization, database policies, secrets, deployment configuration, and security workflows require human review.
- Security checks should run on pull requests and on the default branch before production release.

## Scope

This policy covers this repository and the BINBAWY TECH UG website. Other applications sharing the Supabase project must maintain their own access controls and review their own routes and data models.
