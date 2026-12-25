# BINBAWY TECH UG — Company Platform Architecture

## Product boundary

The website has two distinct surfaces backed by shared company services:

- **Visitor platform**: public, indexable and conversion-oriented. Visitors can discover capabilities, products, learning resources, company updates and project enquiry routes.
- **Owner workspace**: private, noindex, founder-only. It manages the company, the 50-agent roster, projects, tasks, approvals, integrations, revenue reporting, security and operational evidence.

## Route map

| Route | Audience | Purpose |
|---|---|---|
| / | Public | Company home, services and product discovery |
| /studio/ | Public | Service and project workspace |
| /apps/ and /products/ | Public | Product and digital resource discovery |
| /digital-skills-kampala.html | Public | Learning and digital skills |
| /insights.html | Public | Existing knowledge journal |
| /updates.html | Public | Public company updates |
| /legal.html | Public | Privacy and terms |
| /owner/ | Founder | Private workspace entry |
| /dashboard.html | Founder only | Company Command Centre |

## Identity and access

- Public pages must never render company secrets, agent instructions, private task data, customer records, financial records or owner controls.
- The owner workspace requires a valid Supabase Auth session and the founder's server-managed `app_metadata.role=admin` claim, plus the expected Google identity.
- Never use editable `user_metadata` for authorization.
- All privileged API routes must independently verify the access token and founder authorization. Hiding a UI section is not an authorization boundary.
- Supabase RLS remains the data boundary. Public-facing enquiry and product pages must use narrowly scoped public access; owner tables remain private.
- Owner routes are marked noindex. This is discoverability control, not a security mechanism.

## Shared services

Supabase remains the system of record for company projects, agents, tasks, approvals, integrations, events and agent runs. Cloud workers consume scoped credentials from server-side secrets. Browser code may use only the publishable Supabase key. Provider and platform credentials must never be sent to the browser or committed to Git.

## Agent operating model

The 50-role roster is organised into ten divisions: Executive & Strategy; Research & Intelligence; Engineering & Infrastructure; Product & Design; AI & Applied Research; Security & Trust; Sales & Marketing; Customer Operations; Finance & Legal; Education & Digital Skills.

Agents can research, draft, analyse, test in isolated environments and prepare pull requests. Publishing, paid spending, financial transfers, legal commitments, destructive changes and production releases require founder approval. All work should produce traceable task, run and event records.

## Release sequence

1. Public/owner route separation and founder-only dashboard gate.
2. Verify login, role claims, API authorization and RLS.
3. Connect integrations through server-side scoped adapters.
4. Enable agent execution in audit and sandbox modes first.
5. Add approval-backed publishing and commercial workflows.
6. Add health checks, alerts, cost controls and scheduled reporting.

## Current implementation boundary

The owner dashboard and 50-agent registry already exist in the repository/database. The cloud autopilot branch is currently an audit-only foundation. This route separation does not claim that all agents or integrations are already executing autonomously.
