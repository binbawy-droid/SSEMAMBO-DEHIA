## Change summary
Describe what changed and why.

## Security and correctness checklist
- [ ] I reviewed the complete diff; this is not an unreviewed AI-generated change.
- [ ] No API keys, passwords, tokens, service-role keys, or personal data were added.
- [ ] User-controlled text is safely encoded before rendering.
- [ ] User-controlled URLs are validated and limited to HTTP(S), preferably HTTPS.
- [ ] Authorization is enforced by Supabase RLS or trusted server-side checks, not only by hiding UI.
- [ ] New or changed tables have deliberate grants and RLS policies.
- [ ] Admin privileges cannot be set through user-editable metadata or profile fields.
- [ ] External API calls validate origin, method, content type, input size, and rate limits.
- [ ] Authentication, redirects, uploads, and webhook destinations were reviewed.
- [ ] I tested normal, unauthenticated, and unauthorized-user behavior.
- [ ] CodeQL and other required checks pass.

## Test evidence
List the checks run and their results.

## Data / migration impact
Describe any schema, policy, secret, or data changes. State how rollback would work.
