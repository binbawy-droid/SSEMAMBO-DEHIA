import { createHmac, timingSafeEqual } from "node:crypto";

export const config = { api: { bodyParser: false } };

async function readRaw(req, maxBytes = 262144) {
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > maxBytes) throw new Error("payload_too_large");
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

function verifyShopifyHmac(raw, supplied, secret) {
  if (!secret || !supplied) return false;
  let digest;
  try { digest = Buffer.from(supplied, "base64"); } catch { return false; }
  const expected = createHmac("sha256", secret).update(raw).digest();
  return digest.length === expected.length && timingSafeEqual(digest, expected);
}

async function dispatch(eventType, payload) {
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
    body: JSON.stringify({ event_type: eventType, client_payload: payload })
  });
  if (response.status !== 204) throw new Error("github_dispatch_failed_" + response.status);
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("X-Content-Type-Options", "nosniff");
  if (req.method !== "POST") return res.status(405).json({ error: "Method not allowed." });
  const secret = process.env.SHOPIFY_WEBHOOK_SECRET;
  if (!secret || !process.env.GITHUB_DISPATCH_TOKEN) return res.status(503).json({ error: "Shopify webhook relay is not configured." });
  let raw;
  try { raw = await readRaw(req); } catch (error) {
    return res.status(error.message === "payload_too_large" ? 413 : 400).json({ error: "Invalid webhook body." });
  }
  const signature = String(req.headers["x-shopify-hmac-sha256"] || "");
  if (!verifyShopifyHmac(raw, signature, secret)) return res.status(401).json({ error: "Invalid webhook signature." });
  let body;
  try { body = JSON.parse(raw.toString("utf8")); } catch { return res.status(400).json({ error: "Invalid JSON." }); }

  const topic = String(req.headers["x-shopify-topic"] || "").toLowerCase();
  try {
    if (topic === "orders/create" || topic === "orders/updated") {
      await dispatch("shopify_order", {
        order_id: String(body.id || ""),
        financial_status: String(body.financial_status || ""),
        fulfillment_status: String(body.fulfillment_status || ""),
        currency: String(body.currency || ""),
        total_price: String(body.total_price || ""),
        line_item_count: Array.isArray(body.line_items) ? body.line_items.length : 0,
        created_at: String(body.created_at || ""),
        customer_consent: Boolean(body.customer?.email_marketing_consent?.state === "subscribed")
      });
    } else if (topic === "checkouts/create" || topic === "checkouts/update") {
      await dispatch("shopify_abandoned_checkout", {
        checkout_id: String(body.id || ""),
        currency: String(body.currency || ""),
        total_price: String(body.total_price || ""),
        line_item_count: Array.isArray(body.line_items) ? body.line_items.length : 0,
        created_at: String(body.created_at || ""),
        customer_consent: Boolean(body.customer?.email_marketing_consent?.state === "subscribed")
      });
    } else if (topic === "products/update") {
      await dispatch("product_update", {
        product_id: String(body.id || ""),
        title: String(body.title || "").slice(0, 300),
        description: String(body.body_html || "").replace(/<[^>]*>/g, " ").slice(0, 4000),
        vendor: String(body.vendor || "").slice(0, 120),
        product_type: String(body.product_type || "").slice(0, 120),
        status: String(body.status || ""),
        variants_count: Array.isArray(body.variants) ? body.variants.length : 0
      });
    } else {
      return res.status(200).json({ received: true, ignored: true, topic });
    }
    return res.status(202).json({ received: true, queued: true, topic });
  } catch (error) {
    console.error("Shopify webhook relay failed:", error.message);
    return res.status(502).json({ error: "Webhook could not be queued. Shopify may retry delivery." });
  }
}
