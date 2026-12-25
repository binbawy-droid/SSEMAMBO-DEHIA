# BINBAWY Cloud Autopilot — rollout notes

This workflow is the shared cloud entry point for the existing BINBAWY TECH UG operating system. It is an additive foundation, not a second company dashboard or a replacement for the existing Supabase agent registry.

## Current stage: safe cloud audit

- Runs on a six-hour GitHub Actions schedule, manual dispatch, and relevant workflow/script pushes.
- Runs standard-library tests.
- Checks whether the expected Groq, Gemini, Kaggle and Gumroad credentials are present without printing their values.
- Uploads a 30-day JSON audit artifact.
- Uses read-only repository permissions.
- Does not submit Kaggle entries, publish storefront products, change production, send messages, or perform financial actions.

## Planned stages

1. Provider adapters: Groq for fast classification/critic tasks; Gemini for deeper code and repository review. Provider health, rate limits and fallback behavior must be tested at runtime.
2. Kaggle adapter: competition discovery and notebook dispatch first; submissions only after rules, schema, QA and explicit approval checks.
3. Product QA: tests, dependency/license review, secret scanning, reproducible build and documentation checks.
4. Self-healing: diagnose failed Actions jobs, prepare a patch on an isolated branch, run tests, and open a pull request. Never auto-merge or deploy.
5. Commerce: prepare Gumroad/Shopify drafts and reconcile verified transaction exports/webhooks. Publishing and financial actions remain approval-gated.

## Required GitHub Actions secrets

Add only when ready, under repository Settings → Secrets and variables → Actions:

- GROQ_API_KEY
- GEMINI_API_KEY
- KAGGLE_USERNAME
- KAGGLE_KEY
- GUMROAD_ACCESS_TOKEN

A secret's presence is not proof that its integration works. The audit intentionally reports presence only. Never commit credentials, paste them into issues, or print them in logs.

## Cost and uptime

This is designed for free-tier-first operation, not guaranteed $0 operation or guaranteed 24/7 execution. GitHub Actions quotas, API rate limits, Kaggle availability and provider policies can change. Scheduled Actions may be delayed, and free services do not provide an uptime guarantee. Enforce quotas and usage caps before enabling model calls or compute jobs.
