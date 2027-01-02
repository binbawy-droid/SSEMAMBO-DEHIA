# BINBAWY PROPERTY HUB — OpenCode Project Rules

## Project identity
- Existing application: BINBAWY PROPERTY HUB.
- Repository: `binbawy-droid/SSEMAMBO-DEHIA`.
- Application directory and Vercel Root Directory: `property-hub`.
- Stack: Next.js 14, React 18, TypeScript and Supabase.
- Existing Vercel project: `binbawy-property-hub`.
- Production domain: https://binbawy-property-hub.vercel.app/.

## Working rules
1. Extend this application; do not create a replacement property marketplace or a second Vercel project.
2. Inspect the current page, components, Supabase schema, migrations and deployment configuration before editing.
3. Keep work on a feature branch. Do not merge to `main` or release production without explicit founder approval.
4. A branch push may create a Vercel preview. Treat previews as staging and verify their protection before sharing.
5. Do not install paid services, use paid APIs, enable billing, or add dependencies that require a paid account.
6. Never expose Supabase service-role keys, access tokens, cookies, private customer information or credentials. Browser code may use only the publishable/anon key.
7. Never put real secrets in tracked files. Use local `.env.local` (ignored) and Vercel environment settings managed by the owner.
8. Do not change Supabase Auth settings, roles, RLS policies, production data, migrations or storage permissions without explicit approval.
9. New property listings must remain private/pending until an authorized moderator approves them. Never fabricate listings, prices, addresses, ownership, availability or agent verification.
10. Treat all sample cards as illustrative only; label them clearly and never report them as live inventory.
11. Protect buyer, seller, landlord and tenant personal data. Use only the minimum data required for an authorized task.
12. Do not introduce payment collection until supported merchant countries, fees, payout routes and legal requirements are verified and the founder approves.
13. Before changing listing workflows, verify moderation, ownership checks, enquiry routing and Row Level Security.
14. Run available type/build checks and report exact outcomes. Do not claim tests passed if dependencies or environment are missing.

## Delivery workflow
Inspect → plan → implement in feature branch → run focused checks → review security/privacy/accessibility → record evidence → request approval → merge/release only after approval.

## Release gate
Production deploys, schema changes, auth changes, payment features, external customer communications, data deletion and permission changes are approval-gated.
