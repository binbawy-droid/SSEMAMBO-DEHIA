---
description: Run a read-only health, product, privacy and deployment audit of BINBAWY PROPERTY HUB
---

Audit the existing Property Hub only. Do not modify files or external services.

1. Read `AGENTS.md`, `README.md`, `package.json`, `.env.example`, the app routes/components and all Supabase migrations.
2. Map current user journeys: browse/search, sign-in, listing submission, pending moderation, approval, owner enquiry and admin review.
3. Check for sample data being mistaken for real listings.
4. Review authentication, authorization, RLS assumptions, client-side secrets, personal-data exposure, image upload and error handling.
5. Inspect SEO, accessibility, mobile responsiveness, performance and conversion friction.
6. Inspect Vercel integration and identify the configured root directory, build command, environment scope and latest deployment state without changing settings.
7. Return findings as Critical / High / Medium / Low with file paths and evidence.
8. Record unknowns and blocked checks. Do not infer that a feature works merely because a UI exists.
