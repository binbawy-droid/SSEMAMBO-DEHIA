# OpenCode ↔ BINBAWY Command Centre bridge

This integration extends the existing `SSEMAMBO-DEHIA` owner dashboard and its Supabase project. It does not create a second company database or a replacement Command Centre.

## Existing source of truth

- Vercel website: `https://binbawy-tech-ug.vercel.app`
- GitHub repository: `binbawy-droid/SSEMAMBO-DEHIA`
- Supabase project: `sfcricqrwzqzcegfktmc` (`AI & Creator Hub Uganda`)
- Existing registry: `company_agents` (50 agents)
- Existing projects: `company_projects`
- Existing work queue: `company_tasks`
- Existing approvals: `company_approvals`
- Existing execution history: `company_agent_runs`
- Existing events and integrations: `company_events`, `company_integrations`

The bridge uses the signed-in founder's Supabase access token and the existing publishable key. Every query goes through the Supabase Data API as that user, so the existing RLS policies remain in force. It does not use a service-role key.

## Owner authentication

1. Sign in to the existing owner dashboard with the verified Google founder account.
2. In the Command Centre section, click **Copy OpenCode token**.
3. Run `11-TOOLS/opencode/START-BINBAWY-OPENCODE.ps1` from the local workspace.
4. Paste the temporary access token into the secure PowerShell prompt. It is not echoed, written to disk, or committed.
5. The launcher passes it to OpenCode as a process-scoped environment variable and clears it when OpenCode exits.

The token is short-lived. If it expires, sign in again and copy a fresh token. Never paste it into chat, task descriptions, source files, `opencode.json`, or GitHub.

## OpenCode commands

- `/bc-status`: counts active agents, projects, open tasks, approvals and integrations.
- `/bc-projects`: reads the existing company project registry.
- `/bc-agents`: reads the 50-agent registry, status and model routing.
- `/bc-tasks`: reads open tasks and enriches them with their assigned agent and project.
- `/bc-approvals`: reads pending approvals only; it cannot approve or reject.
- `/bc-events`: reads recent company activity.
- `/bc-revenue`: calls the existing founder-only Gumroad revenue endpoint. It reports an unavailable feed if the server-side Gumroad token is not configured.

The bridge is read-only. It does not change task status, approve actions, publish content, send customer communications, spend money, or deploy software.

## Seven OpenCode specialists

| OpenCode profile | Existing Supabase agent slug | Skill profile |
|---|---|---|
| `binbawy/orchestrator` | `chief-of-staff` | `binbawy-executive-operations` |
| `binbawy/researcher` | `technical-researcher` | `binbawy-technical-research` |
| `binbawy/implementer` | `fullstack-engineer` | `binbawy-fullstack-engineering` |
| `binbawy/reviewer` | `qa-engineer` | `binbawy-quality-security` |
| `binbawy/growth-researcher` | `market-researcher` | `binbawy-growth-intelligence` |
| `binbawy/security-auditor` | `appsec-engineer` | `binbawy-security-compliance` |
| `binbawy/automation-engineer` | `automation-architect` | `binbawy-cloud-automation` |

All specialist profiles deny unlisted tools by default, explicitly restrict environment-file access, and retain the existing owner approval gates. The skill profiles are native OpenCode `SKILL.md` files loaded on demand, not claims that unrelated third-party packages were installed.

## Current boundaries

- The bridge reads the live Supabase company registry and the existing owner-only revenue API.
- OpenCode executes locally in the configured workspace. The Command Centre remains the source of truth for projects, tasks, approvals and activity.
- The bridge does not yet submit OpenCode results to `company_agent_runs` or update `company_tasks`; that requires a transactional, audited result-write endpoint and will be added separately.
- The existing `/api/command-centre-run` remains the Gemini report runner. The OpenCode bridge does not mislabel Gemini output as OpenCode execution.
- Ruflo MCP still requires a successful live handshake. Paperclip remains a local source integration task; it is not a running cloud service.
- No production deployment, merge, external communication, paid spend, publication or irreversible operation is authorized by this branch.
