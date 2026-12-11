# BINBAWY PROPERTY HUB

Standalone global real-estate marketplace MVP built with Next.js 14 and Supabase.

## MVP capabilities
- Browse approved rentals, sales, land leases, residential and commercial listings.
- Search by city, country and keyword; filter by listing type and property category.
- Email magic-link authentication.
- Landlord, agent and agency listing submission.
- New listings enter a moderation queue and remain private until approved.
- Property enquiries are routed to the listing owner.
- Moderator/admin review dashboard.
- Currency-aware prices and international country/city fields.

## Setup
1. Create or use a Supabase project.
2. Apply `supabase/migrations/0001_property_hub.sql` in the Supabase SQL editor.
3. Configure email authentication and redirect URLs for the deployed domain.
4. Copy `.env.example` to `.env.local` and set `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` (use the publishable key).
5. Run `npm install`, then `npm run dev`.

## Moderator setup
After creating an account, assign moderator access from the Supabase SQL editor:
`update public.property_hub_profiles set role = 'admin' where id = '<AUTH_USER_UUID>';`

## Production checklist
- Configure Supabase Auth site URL and allowed redirect URLs.
- Create a private moderation/admin account and verify email delivery.
- Add property image storage with upload size/type limits and CDN transforms.
- Add phone verification, agent/agency verification workflow, abuse reporting and takedown process.
- Integrate a payment provider after confirming supported merchant countries, fees and payout compliance.
- Set country-specific terms, privacy notices and property advertising rules before public launch.

## Important
The app intentionally uses sample cards only when the database is not connected. Sample cards are illustrative, not real property offers. No payment is charged in this MVP.