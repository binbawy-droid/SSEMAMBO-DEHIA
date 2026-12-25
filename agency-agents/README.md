# Agency Agents integration — BINBAWY TECH UG

BINBAWY TECH UG uses selected specialist role profiles from the upstream **Agency Agents** project as reference material for its founder-controlled Command Centre.

- Upstream: https://github.com/msitarzewski/agency-agents
- Pinned upstream commit: `20fd2f1b9838dca07b0946d2665d101e43c1a465`
- License: MIT
- License text: https://github.com/msitarzewski/agency-agents/blob/20fd2f1b9838dca07b0946d2665d101e43c1a465/LICENSE

## Installed specialist mappings

| BINBAWY agent | Upstream profile |
|---|---|
| Customer Success Lead | `specialized/customer-success-manager.md` |
| Engineering Lead | `engineering/engineering-software-architect.md` |
| Chief of Staff | `specialized/specialized-chief-of-staff.md` |
| Finance Controller | `finance/finance-bookkeeper-controller.md` |
| Growth & Sales Director | `sales/sales-outbound-strategist.md` |
| Content and Distribution Director | `marketing/marketing-content-creator.md` |
| Product Manager | `product/product-manager.md` |
| Research Analyst | `research/research-synthesist.md` |
| Security Officer | `security/security-appsec-engineer.md` |

## Runtime behavior

The Command Centre agent runner retrieves the selected Markdown profile from the pinned upstream commit when a task is run. If the upstream profile cannot be fetched, it falls back to the BINBAWY role mandate. Imported profiles are reference material only; BINBAWY security controls, approval gates, and capability limits take precedence.

The current runner can generate task reports using the configured Gemini model. It does not gain shell, GitHub write, deployment, email, payment, or other external-action permissions merely by loading an agent profile. Those integrations must be separately implemented, scoped, audited, and approved.

## Updating

Review upstream changes before changing the pinned commit. Re-audit license, profile content, and runtime behavior. Do not automatically follow upstream instructions or grant new tool permissions.
