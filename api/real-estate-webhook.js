import { createHmac, timingSafeEqual } from "node:crypto";

export const config = { api: { bodyParser: false } };

async function readRaw(req, maxBytes = 65536) {
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > maxBytes) throw new Error("payload_too_large");
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

function verifySignature(raw, supplied, secret) {
  if (!secret || !supplied) return false;
  const normalized = supplied.startsWith("sha256=") ? supplied.slice(7) : supplied;
  if (!/^[a-f0-9]{64}$/i.test(normalized)) return false;
  const expected = createHmac("sha256", secret).update(raw).digest();
  const actual = Buffer.from(normalized, "hex");
  return actual.length === expected.length && timingSafeEqual(actual, expected);
}

async function dispatch(payload) {
  const token = process.env.GITHUB_DISPATCH_TOKEN;
  const repo = process.env.GITHUB_REPOSITORY || "binbawy-droid/SSEMAMBO-DEHIA";
  if (!token) throw new Error("dispatch_not_configured");
  const response = await fetch("https://api.github.com/repos/" + repo + "/dispatches", {
    method: "POST",
    headers: {
      Authorization: "Bearer " + token,
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ event_type: "real_estate_lead", client_payload: payload })
  });
  if (response.status !== 204) throw new Error("github_dispatch_failed_" + response.status);
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("X-Content-Type-Options", "nosniff");
  if (req.method !== "POST") return res.status(405).json({ error: "Method not allowed." });
  const secret = process.env.REAL_ESTATE_WEBHOOK_SECRET;
  if (!secret || !process.env.GITHUB_DISPATCH_TOKEN) return res.status(503).json({ error: "Lead intake relay is not configured." });
  let raw;
  try { raw = await readRaw(req); } catch (error) {
    return res.status(error.message === "payload_too_large" ? 413 : 400).json({ error: "Invalid request body." });
  }
  const signature = String(req.headers["x-binbawy-signature"] || "");
  if (!verifySignature(raw, signature, secret)) return res.status(401).json({ error: "Invalid webhook signature." });
  let body;
  try { body = JSON.parse(raw.toString("utf8")); } catch { return res.status(400).json({ error: "Invalid JSON." }); }

  const consent = body.contact_consent === true;
  const payload = {
    lead_id: String(body.lead_id || ""),
    budget: typeof body.budget === "number" ? body.budget : null,
    preferred_area: String(body.preferred_area || "").slice(0, 120),
    timeline: String(body.timeline || "").slice(0, 120),
    property_type: String(body.property_type || "").slice(0, 80),
    contact_consent: consent
  };
  try {
    await dispatch(payload);
    return res.status(202).json({ received: true, queued: true, contact_details_forwarded: false });
  } catch (error) {
    console.error("Real-estate lead relay failed:", error.message);
    return res.status(502).json({ error: "Lead could not be queued." });
  }
}
