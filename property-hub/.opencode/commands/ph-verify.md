---
description: Run safe local verification for the Property Hub before requesting review
---

Verify the current feature branch without changing production.

1. Inspect the diff and confirm only intended Property Hub files changed.
2. Check for tracked secrets and accidental environment files.
3. Run available lint/type/build checks only when dependencies are installed and required environment is present.
4. Review listing visibility, moderation state, ownership and enquiry access paths.
5. Confirm sample listings remain clearly illustrative.
6. Confirm no production migration, customer message, payment, price change or release was performed.
7. Summarize exact commands, results, warnings and remaining blockers.
8. Do not merge, promote or deploy to production. Request founder approval for those actions.
