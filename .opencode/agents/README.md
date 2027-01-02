# BINBAWY OpenCode Agent Workforce

These seven native OpenCode agents operate inside the existing BINBAWY TECH UG Command Centre. Their canonical skill assignments are recorded in `.opencode/skills.yaml`.

## Specialist roster

| Agent | Assigned native skill profile | Focus |
|---|---|---|
| `binbawy/orchestrator` | `binbawy-executive-operations` | Strategy, architecture, delegation, risk, approvals |
| `binbawy/researcher` | `binbawy-technical-research` | Specifications, APIs, RAG, MCP, documentation |
| `binbawy/implementer` | `binbawy-fullstack-engineering` | Full-stack, TypeScript/Python, SQL, DevOps |
| `binbawy/reviewer` | `binbawy-quality-security` | Code review, security, testing, resilience |
| `binbawy/growth-researcher` | `binbawy-growth-intelligence` | Customer research, revenue, SEO, product growth |
| `binbawy/security-auditor` | `binbawy-security-compliance` | Threat modeling, OWASP, cloud identity, compliance evidence |
| `binbawy/automation-engineer` | `binbawy-cloud-automation` | Cloud workers, CI/CD, monitoring, MCP, realtime |

## Skill loading

OpenCode discovers project skills from `.opencode/skills/<skill-id>/SKILL.md`. Each agent has a least-privilege `skill` permission for its assigned profile and is instructed to load it with the native skill tool at the start of a task. Skills are loaded on demand; the manifest is an assignment registry, not a mechanism that injects all skill text into every prompt.

The profile skills consolidate the requested professional practice modules. The names in `.opencode/skills.yaml` are module labels and taxonomy, not claims that separate third-party packages with those names were installed. Domain-specific applicability is documented in each profile (for example, token economics only applies to a real token product, and Azure compliance only applies to Azure environments).

## Use

Select `binbawy/orchestrator` as the primary agent. It can delegate bounded tasks to the other six specialists. Each specialist must load its assigned skill and report if that skill is unavailable.

## Controls

- Researcher, reviewer, growth-researcher, and security-auditor are read-only. Automation-engineer can edit scoped automation files; shell actions require approval.
- Implementer can edit scoped files, but shell actions ask and publishing/deployment commands are denied.
- Orchestrator delegation is limited to the named specialist IDs.
- Production deployment, merge to `main`, spending, publishing, customer contact, financial actions, destructive changes, and production credential changes require explicit owner approval.
- Every specialist starts with a deny-all permission rule, then receives only explicitly listed capabilities (including scoped file discovery and its assigned skill). Unlisted tools and connected MCP actions remain denied unless explicitly granted.
- A skill profile is professional guidance, not a tool grant. Tool permissions and server-side RBAC remain authoritative.
- The Command Centre API bridge and cloud worker still require live end-to-end verification; do not claim task execution is synchronized until the backend confirms it.
