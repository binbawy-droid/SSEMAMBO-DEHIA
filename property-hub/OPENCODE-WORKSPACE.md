# Property Hub — OpenCode and Vercel Workspace

## Existing deployment
- Vercel project: `binbawy-property-hub`
- Repository: `binbawy-droid/SSEMAMBO-DEHIA`
- Application directory / expected Vercel Root Directory: `property-hub`
- Framework: Next.js
- Production domain: https://binbawy-property-hub.vercel.app/
- Git production branch: `main`

The Vercel project already exists and is linked to the repository. Do not create another project. Confirm the actual Root Directory and build settings in Vercel before changing them.

## Local OpenCode workflow
Open the `property-hub` directory as the active project in OpenCode. OpenCode will discover this directory's `AGENTS.md`, nested `.opencode/skills` and `.opencode/commands`.

Useful commands:
- `/ph-audit` — read-only project audit.
- `/ph-verify` — safe local verification before review.

The wider BINBAWY Command Centre remains the company workspace and agent governance layer. Its seven core agents should be reused; this project adds a Property Hub skill and scoped commands rather than duplicating the company roster.

## Git and release flow
- Work on `feat/property-hub-opencode-workspace` or a task-specific feature branch.
- GitHub branch pushes may generate Vercel preview deployments through the existing Git integration.
- Preview URLs may be protected by Vercel SSO; verify access before sharing.
- Merge to `main` and production deployment require explicit founder approval.
- Do not store Vercel tokens or Supabase credentials in this document or repository.

## Environment
Copy `.env.example` to local `.env.local` only when the owner supplies the correct public Supabase URL and publishable/anon key through a secure local channel. Never request or print a service-role key.
