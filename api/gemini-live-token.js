const SUPABASE_URL = "https://sfcricqrwzqzcegfktmc.supabase.co";
const SUPABASE_PUBLISHABLE_KEY = "sb_publishable_xidfw3k2Uo2JiiRwJGAHBw_M_fsGPxt";
const MODEL = "models/gemini-3.8-live";

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store, max-age=0");
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("Vary", "Authorization");
  if (req.method !== "POST") return res.status(405).json({ error: "Method not allowed." });

  const auth = String(req.headers.authorization || "");
  const accessToken = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  if (!accessToken) return res.status(401).json({ error: "Founder sign-in required." });

  try {
    const identityResponse = await fetch(SUPABASE_URL + "/auth/v1/user", {
      headers: { apikey: SUPABASE_PUBLISHABLE_KEY, Authorization: "Bearer " + accessToken },
      cache: "no-store"
    });
    if (!identityResponse.ok) return res.status(401).json({ error: "Your founder session is invalid or expired." });
    const user = await identityResponse.json();
    const providers = user.app_metadata?.providers || [];
    const isFounder = String(user.email || "").toLowerCase() === "binbawy@gmail.com"
      && user.app_metadata?.role === "admin"
      && (providers.includes("google") || user.app_metadata?.provider === "google");
    if (!isFounder) return res.status(403).json({ error: "Founder administrator access required." });

    const apiKey = process.env.GEMINI_API_KEY;
    if (!apiKey) return res.status(503).json({ error: "Gemini Live is not configured. Add GEMINI_API_KEY to Vercel server environment variables." });

    const now = Date.now();
    const tokenResponse = await fetch("https://generativelanguage.googleapis.com/v1alpha/authTokens", {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
      body: JSON.stringify({
        uses: 1,
        expireTime: new Date(now + 30 * 60 * 1000).toISOString(),
        newSessionExpireTime: new Date(now + 60 * 1000).toISOString(),
        liveConnectConstraints: {
          model: MODEL,
          config: {
            responseModalities: ["AUDIO"],
            inputAudioTranscription: {},
            outputAudioTranscription: {},
            sessionResumption: {}
          }
        }
      }),
      cache: "no-store"
    });
    const payload = await tokenResponse.json().catch(() => ({}));
    if (!tokenResponse.ok || !payload.name) {
      console.error("Gemini Live token request failed:", tokenResponse.status);
      return res.status(502).json({ error: "Gemini Live could not issue a temporary voice session. Check model access and API billing in Google AI Studio." });
    }
    return res.status(200).json({ token: payload.name, model: MODEL, apiVersion: "v1alpha", expiresAt: new Date(now + 30 * 60 * 1000).toISOString() });
  } catch (error) {
    console.error("Gemini Live token handler failed:", error?.name || "Error");
    return res.status(500).json({ error: "Unable to prepare a secure Gemini Live session." });
  }
}
