---
name: BINBAWY Property Hub Operations
description: Research, build, test and safely improve the existing BINBAWY PROPERTY HUB Next.js and Supabase application.
---

# BINBAWY Property Hub Operations

Use this skill whenever work concerns the Property Hub application, its listings, moderation, enquiries, authentication, Supabase, Vercel or property-marketplace growth.

## Core product rules
- Preserve the existing Next.js 14 + Supabase application.
- The marketplace supports rentals, sales, land leases, residential and commercial listings.
- Listings submitted by landlords, agents and agencies must remain pending/private until moderator approval.
- Sample fallback cards are not real inventory.
- Never invent property availability, location, price, ownership, agent credentials or customer feedback.
- Do not expose personal data beyond what the authorized task requires.

## Specialist handoffs
1. Researcher / growth-researcher: research market demand, comparable marketplaces, SEO topics and partnership opportunities using public sources; record URL and date checked.
2. Implementer: make the smallest scoped change on a feature branch; preserve current schemas and components.
3. Reviewer: test user journeys, responsive layout, accessibility, factual labels and error states.
4. Security-auditor: inspect authentication, authorization, Supabase RLS, public data exposure, upload handling and secret hygiene.
5. Automation-engineer: propose event-driven workflows only after confirming actual supported APIs and actions.
6. Orchestrator: deduplicate work, maintain task status and require approval before gated actions.

## Technical checks
- Inspect `package.json`, `app/`, `supabase/migrations/`, `.env.example` and Vercel project settings first.
- Use the Supabase publishable/anon key in browser code only.
- Never add service-role keys to client bundles or tracked files.
- Validate redirect URLs and Auth configuration before proposing changes; do not edit shared OAuth settings without approval.
- Review RLS policies before changing listing, profile, enquiry or moderation data.
- Run `npm run build` and available TypeScript checks when dependencies and required environment are available.
- Do not run production migrations or release deployments without explicit approval.

## Required opportunity record
For every market, partner or monetization opportunity record: source URL, date checked, geography, eligibility, sourced terms, fit, next action and blocker.

## Reporting
Separate verified listings, illustrative sample cards, enquiries, qualified pipeline, paid transactions and cleared payouts. Never count page views, leads or asking prices as revenue.
