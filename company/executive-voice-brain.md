# BINBAWY Executive Voice Brain

## Purpose
The founder-only Executive Voice Brain is embedded in the existing `/dashboard.html` Owner Command Centre. It uses Gemini Live speech-to-speech to answer concise operational questions from the current company operations database.

## Access control
- The existing owner workspace requires the Google-authenticated founder account `binbawy@gmail.com` and `app_metadata.role = admin`.
- `/api/gemini-live-token` independently validates the bearer access token against Supabase Auth and repeats the founder/admin check before issuing a short-lived, one-use Gemini Live token.
- The permanent Gemini API key remains server-side in Vercel `GEMINI_API_KEY`; it is never returned to the browser.
- The browser receives a temporary token with a short expiry and one session use.

## Data available to the voice assistant
At session start, the browser reads a minimized snapshot from:
- `company_agents`: roster, division, status and model assignment.
- `company_tasks`: recent task status and result summaries.
- `company_approvals`: pending approvals.
- `company_projects`: tracked project status and links.
- `company_events`: recent operational events.

No customer names, email addresses, phone numbers, tokens or API keys are included in the voice context. The Drive archive and operations ledger links are provided as navigation references. The assistant must say when a fact is absent from the current snapshot.

## Audio handling
- Browser microphone access is requested only after the admin presses Start.
- Audio is streamed to Gemini Live using PCM 16 kHz input; audio output is played from the model's PCM stream.
- Audio is not recorded or uploaded to Google Drive by this interface.
- The visible transcript is session-only and is cleared on page reload.
- End the session when finished. The Live API is usage-billed; do not leave sessions running.

## Authority boundaries
The voice assistant is read-only. It cannot approve tasks, publish listings, send customer messages, change prices, issue refunds, transfer funds, deploy production or execute agent jobs. The admin must use the dashboard approval controls for consequential actions.

## Required Vercel configuration
The production Vercel project already has a server-side `GEMINI_API_KEY` environment variable (verified by checking its name and target only; secret value was not read). No API key should be committed to GitHub or pasted into chat.

After merging, deploy the production branch and test:
1. Sign in at `/owner/` with the authorised founder Google account.
2. Open `/dashboard.html` and confirm the Executive Voice Brain panel appears.
3. Start a voice session, allow microphone access, ask for a status summary, and verify the transcript and spoken reply.
4. End the session and confirm the microphone indicator is released.
5. Sign in with a non-admin account and verify the owner dashboard and token endpoint are denied.
