# OpenCode workspace

This folder contains the seven native BINBAWY specialist profiles, their on-demand skill modules and the owner-authenticated Supabase bridge.

Start with `binbawy/orchestrator`. Each specialist loads only its assigned skill. The profiles use deny-by-default tool permissions, protect environment files, and keep external actions behind founder approval.

## Connect to the existing owner dashboard

1. Sign in to `https://binbawy-tech-ug.vercel.app/dashboard.html` with the verified Google founder account.
2. In the Command Centre section, click **Copy OpenCode token**.
3. Run `11-TOOLS/opencode/START-BINBAWY-OPENCODE.ps1` from the local workspace and paste the token into the secure prompt.
4. In OpenCode, use `/bc-status` to verify Supabase access.

Commands: `/bc-status`, `/bc-projects`, `/bc-agents`, `/bc-tasks`, `/bc-approvals`, `/bc-events`, `/bc-revenue`.

The bridge uses the existing Supabase company tables and owner RLS. It is read-only. It does not write task results or approve actions.
