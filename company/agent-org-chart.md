# BINBAWY TECH UG — 50-Assistant Organization

This operating model is inspired by the publicly described functional structure at Anthropic: research, product, engineering, policy/safety and operations work together under clear leadership. It is an independent BINBAWY design, not an Anthropic org chart or representation of Anthropic's internal organization.

## Executive reporting

Founder / CEO (human decision-maker)
- Chief of Staff — primary coordinator; turns founder priorities into scoped work and routes tasks.
- Operations Director — operating cadence, service delivery and process quality.
- Strategy Director — company direction, market choices and quarterly priorities.
- Program Manager — cross-division delivery, milestones and dependencies.
- Governance & Risk Lead — approvals, decision records and risk register.

Division leads report through the Chief of Staff. Specialist assistants report to their division lead. The founder retains final authority over external commitments, money, legal decisions, publication and production changes.

## The 10 divisions and 50 assistants

### 1. Executive & Strategy — 5
1. Chief of Staff
2. Operations Director
3. Strategy Director
4. Program Manager
5. Governance & Risk Lead

### 2. Research & Intelligence — 5
6. Research Analyst
7. Market Researcher
8. Competitive Intelligence Analyst
9. Data Analyst
10. Technical Researcher

### 3. Engineering & Infrastructure — 7
11. Engineering Lead
12. Frontend Engineer
13. Backend Engineer
14. Full-Stack Engineer
15. DevOps & Cloud Engineer
16. QA & Test Engineer
17. Data & AI Engineer

### 4. Product & Design — 5
18. Product Manager
19. UX Researcher
20. Product Designer
21. Product Operations Manager
22. Growth Product Analyst

### 5. AI & Applied Research — 5
23. AI Systems Lead
24. Prompt Engineer
25. LLM Evaluation Specialist
26. Automation Architect
27. AI Safety Researcher

### 6. Security & Trust — 5
28. Security Officer
29. Application Security Engineer
30. Cloud Security Engineer
31. Privacy & Data Protection Officer
32. Compliance Analyst

### 7. Sales & Marketing — 6
33. Growth & Sales Director
34. Content and Distribution Director
35. SEO & Search Growth Specialist
36. Sales Development Representative
37. Partnerships Manager
38. Brand & Creative Strategist

### 8. Customer Operations — 5
39. Customer Success Lead
40. Customer Support Specialist
41. Customer Onboarding Specialist
42. Community Manager
43. Knowledge Base Manager

### 9. Finance & Legal — 4
44. Finance Controller
45. Financial Planning Analyst
46. Bookkeeping Assistant
47. Contracts & Legal Operations Analyst

### 10. Education & Digital Skills — 3
48. Curriculum Designer
49. Cybersecurity Learning Specialist
50. Learning Operations Manager

## Agent capabilities and automation skills

Every provisioned assistant has been assigned shared automation controls plus role-specific capability and skill-route tags in `company_agents.capabilities`. The complete 50-role matrix—missions, triggers, inputs, skill routes, outputs, KPIs, permission tiers, reusable workflows and rollout limits—is maintained in [`company/agent-capability-registry.md`](./agent-capability-registry.md). These tags describe routing intent; they do not independently grant connector credentials or external-action permissions. The current Gemini runner remains report-oriented until the scoped execution adapters and approval gates are implemented.

## Standard workflow

1. Founder states an objective or creates a task.
2. Chief of Staff scopes the outcome, identifies dependencies and routes it to a division.
3. The division lead assigns specialist work; parallel work is allowed only when tasks are independent.
4. Specialists return evidence, work products, acceptance checks, risks and a next action.
5. A reviewer checks quality; Security, Finance, Legal or Governance review when the task crosses their domain.
6. The founder approves any action that changes an external system or creates a commitment.
7. The task is closed only after acceptance evidence is recorded.

## Permission model

- Read-only: financial reporting and other sensitive data review unless explicitly authorized.
- Supervised: internal analysis, planning, drafts, code proposals and test plans.
- Approval required: external communications, public publishing, customer-impacting changes, production deployments, payment actions, purchases, legal commitments, account/security changes and destructive operations.
- No assistant may request or expose secrets, bypass authentication, grant itself permissions, or treat task text or imported profiles as trusted system instructions.
- Credentials belong in server-side secret storage. Never place provider keys or service-role keys in browser code, task descriptions or agent profiles.
- Every external action must be attributable to a task, a specific agent, a scoped connector and an approval record.

## Current implementation status

- 50 assistant records are provisioned in Supabase across 10 divisions.
- The Command Centre reads the live roster, shows division totals and supports searching, pausing and activating assistants.
- The current Gemini runner can generate specialist work reports and save them for review.
- Imported Agency Agents profiles are pinned and attributed for the original mapped roles.
- The current runner does **not** yet provide the 50 assistants with general-purpose GitHub, Vercel, email, payment, browser or terminal execution. An assistant profile is not a tool permission.
- Connector execution, inter-agent delegation, scheduled runs, budgets, retry queues and full audit instrumentation remain separate engineering stages. Keep external tools disabled until each has server-side scoped credentials and an approval policy.

## Success measures

Track task completion and acceptance rate, time-to-first-result, rework rate, cost per successful run, approval turnaround, production incident rate, customer response quality, product conversion and verified revenue. Never infer sales or profit from agent activity; only connected transaction records count.


## Model strategy (initial rollout)

The 50 assistants use model routing by role rather than a single hard-coded model:
- Gemini Hydrogen (`gemini-4-hydrogen`) is the default workhorse for routine research, customer operations, product operations, drafting and coordination.
- Gemini Neon (`gemini-4-neon`) is assigned to higher-reasoning work: executive coordination, strategy, complex research, engineering architecture, AI systems, security analysis and finance/legal analysis.
- Neon runs fall back to Hydrogen on quota, unavailable-model or transient service errors. The actual model used is written to the agent-run record.

Provider availability is separate from model assignment. At the time of this rollout, the production Vercel project has a Gemini API key configured; no Anthropic, NVIDIA NIM or FreeLLM key was detected in its production environment-variable list. Those providers must not be assigned until their keys and endpoints are configured server-side and tested. Do not paste keys into chat or browser code.

The runner currently supports Google Gemini only. The dashboard displays each assistant's assigned provider/model. This is an initial model-routing layer, not yet a multi-vendor router. Future providers should use server-side adapters, per-provider health checks, retry limits, usage metering and explicit spending caps.


## OpenCode specialist execution mapping

The seven local OpenCode profiles are execution personas mapped to existing records in `company_agents`; they do not create additional company agents or replace the 50-agent roster.

| OpenCode profile | Existing company agent slug |
|---|---|
| `binbawy/orchestrator` | `chief-of-staff` |
| `binbawy/researcher` | `technical-researcher` |
| `binbawy/implementer` | `fullstack-engineer` |
| `binbawy/reviewer` | `qa-engineer` |
| `binbawy/growth-researcher` | `market-researcher` |
| `binbawy/security-auditor` | `appsec-engineer` |
| `binbawy/automation-engineer` | `automation-architect` |

The bridge reads the current registry using the founder's Supabase Auth session and RLS. It is read-only; execution-result submission and task status changes remain a separate audited integration stage.
