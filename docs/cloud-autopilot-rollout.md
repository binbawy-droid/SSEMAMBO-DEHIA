# BINBAWY Cloud Autopilot — rollout notes

This workflow is the shared cloud entry point for the existing BINBAWY TECH UG operating system. It is additive and uses the existing Supabase agent registry and Command Centre.

## Enabled in this branch

- Pull-request, manual, six-hour scheduled and relevant main-branch push triggers.
- Python standard-library unit tests.
- Reproducible synthetic e-commerce datasets: products, customers, orders and product-level performance.
- Digital-product catalogue drafts and e-commerce listing drafts.
- A manifest with record counts, synthetic-data declaration and commercial-use safety checks.
- Secret-presence audit for Groq, Gemini, Kaggle and Gumroad; values are never printed.
- GitHub Actions artifacts retained for 30 days.

## Current output limits

The pipeline generates synthetic demonstration data only. It does not collect Kaggle datasets, call a model, create finished downloadable products, verify physical inventory, upload products to Gumroad/Shopify, message customers, submit competitions or publish public listings. Digital product rows are outlines and require real content, QA and rights review. E-commerce rows are sample listings and must not be mistaken for real inventory.

## Next integrations

1. Connect a scoped cloud model adapter for market research, product-content enrichment and dataset documentation; enforce token/cost limits and redact secrets.
2. Add a Kaggle adapter for public dataset/competition discovery and licensed data ingestion. Validate each dataset and competition's terms before reuse.
3. Package finished digital assets with tests, documentation, previews, versioning and license metadata.
4. Add read-only Gumroad/Shopify catalogue and order reconciliation.
5. Create storefront drafts through supported APIs. Publishing, pricing changes, customer communications and financial actions require founder approval.
6. Connect successful runs and artifact links to the existing Command Centre through authenticated server-side APIs.

## Required GitHub Actions secrets

Add only when ready, under repository Settings → Secrets and variables → Actions:

- GROQ_API_KEY
- GEMINI_API_KEY
- KAGGLE_USERNAME
- KAGGLE_KEY
- GUMROAD_ACCESS_TOKEN

Secret presence is not proof that an integration works. Never commit credentials or print values in logs.

## Cost and uptime

This is designed for free-tier-first operation, not guaranteed $0 operation or 24/7 execution. GitHub Actions quotas, API rate limits, Kaggle availability and provider policies can change. Scheduled Actions may be delayed. Enforce quotas and usage caps before enabling model calls or compute jobs.
