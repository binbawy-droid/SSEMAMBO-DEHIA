# BINBAWY 10-agent cloud workflow

The repository contains ten narrowly scoped agent functions for event routing, reporting, real estate lead qualification, viewing/CRM preparation, Shopify support triage, product merchandising, Kaggle research, release packaging, compliance review and run archiving.

## Current boundaries
- The 10-agent registry and JSON interfaces are implemented; provider-backed autonomous reasoning is staged behind provider adapters and credentials.
- Customer contact, refunds, publishing, price changes, competition submissions and production changes are approval-gated.
- Kaggle discovery/validation is allowed; submissions require explicit founder approval and source/competition terms review.
- Synthetic datasets must never be represented as real customer or business data.
- The executive brief counts only sales events explicitly marked verified and excludes draft products and synthetic data.
- Drive archiving requires a service-account key whose email has Editor access to the shared Autopilot_Company folder.
- Email delivery uses a Gmail app password stored as a GitHub Actions secret. Never commit credentials.

## One-time GitHub Actions secrets
Set these in repository Settings → Secrets and variables → Actions:
- DRIVE_SERVICE_ACCOUNT_JSON — full service-account JSON key, stored only as a secret.
- DRIVE_AUTOPILOT_FOLDER_ID — folder ID for the existing Autopilot_Company folder.
- OPS_SPREADSHEET_ID — ID of the BINBAWY Autopilot Operations Ledger in the same Drive folder.
- GITHUB_DISPATCH_TOKEN — a GitHub token with Contents: write access to this repository, used only to queue repository_dispatch events.
- SHOPIFY_WEBHOOK_SECRET — Shopify app webhook signing secret for HMAC verification.
- REAL_ESTATE_WEBHOOK_SECRET — independent HMAC secret for trusted lead-form/webhook senders.
- GMAIL_SMTP_USER — binbawy@gmail.com.
- GMAIL_APP_PASSWORD — Google App Password, not the normal account password.
- EXECUTIVE_REPORT_TO — binbawy@gmail.com.
- GEMINI_API_KEY and GROQ_API_KEY — provider credentials for model-backed agents.
- AI_RUN_ENABLED — repository Actions variable; leave unset/false until approved provider quota testing.
- MAX_MODEL_CALLS_PER_RUN — optional variable; defaults to 10.
- KAGGLE_USERNAME and KAGGLE_KEY — Kaggle CLI credentials; when present, the pipeline performs read-only dataset/competition discovery.
- GUMROAD_ACCESS_TOKEN — only if a server-side Gumroad API adapter is later enabled.

The Drive service account must be granted Editor access to the Autopilot_Company folder. The workflow will skip Drive archiving and report the missing configuration rather than fail if the Drive secrets are absent. Email will be skipped when its secrets are absent.

## Schedule and limitations
The executive brief is scheduled every two hours (UTC cron; GitHub Actions can delay scheduled runs). It summarizes GitHub Actions workflow metadata, structured event JSONL and Google Sheets ledger rows from the last two hours. Each run appends a deduplicated operations summary row to the ledger when the spreadsheet and service-account secrets are available. It also downloads bounded recent workflow artifacts and failed-job logs; failures are routed to the self-healing and critic agents for a repair proposal. The system does not automatically patch or merge code. The main workflow accepts repository_dispatch event types for real-estate leads, Shopify orders/checkout candidates, product updates, Kaggle research and product packaging. Signed Vercel endpoints are provided at /api/real-estate-webhook and /api/shopify-webhook. Configure Shopify webhook topics orders/create, orders/updated, checkouts/create, checkouts/update and products/update; requests are HMAC-verified before dispatch. The real-estate endpoint forwards only qualification fields and consent, not direct contact details. The event router redacts direct contact identifiers before any model call. Live Shopify event delivery still requires a connected Shopify app and webhook source; Gumroad revenue ingestion is not yet wired into GitHub Actions. It is not a guaranteed 24/7 service and GitHub Actions free-tier quotas apply.
