"""Property and market-news scout for BINBAWY TECH UG.

Uses public RSS feeds only. It does not scrape gated portals, assert ownership,
estimate market value without comparable evidence, or contact property owners.
All outputs are written under artifacts/ and logs/ for the Drive archive step.
"""
from __future__ import annotations
import hashlib, json, os, re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote_plus
import feedparser

ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = ROOT / "logs"
OUT_DIR = ROOT / "artifacts" / "real_estate"
SEEN_FILE = LOG_DIR / "seen_news_hashes.json"
EVENT_FILE = LOG_DIR / "run_events.jsonl"
LEADS_FILE = ROOT / "data" / "buyer_leads.json"
MAX_ITEMS_PER_FEED = 20
MAX_SEEN = 3000

def google_news_rss(query: str) -> str:
    return "https://news.google.com/rss/search?q=" + quote_plus(query) + "&hl=en-UG&gl=UG&ceid=UG:en"

# Public news-search RSS endpoints. Portal-domain queries discover indexed public
# listing/news pages; they do not bypass logins, robots controls or site terms.
NEWS_FEEDS = [
    ("Kampala and Uganda property", google_news_rss('(Kampala OR Uganda) (real estate OR property OR apartments OR land OR housing)')),
    ("Uganda infrastructure and planning", google_news_rss('(Uganda OR Kampala) (road OR expressway OR railway OR airport OR infrastructure OR zoning OR urban planning)')),
    ("Uganda property portal coverage", google_news_rss('(site:propertypro.co.ug OR site:lamudi.co.ug OR site:buyrent.ug) (house OR land OR apartment OR estate)')),
    ("East Africa property market", google_news_rss('(East Africa OR Kenya OR Rwanda OR Tanzania) (property market OR real estate development OR housing)')),
    ("Global and luxury property trends", google_news_rss('(global OR luxury OR international) (real estate market OR property investment OR residential development)')),
]

def read_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return default

def load_seen() -> set[str]:
    value = read_json(SEEN_FILE, [])
    return set(value if isinstance(value, list) else [])

def save_seen(seen: set[str]) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    SEEN_FILE.write_text(json.dumps(sorted(seen)[-MAX_SEEN:], indent=2) + "\n", encoding="utf-8")

def fetch_items(seen: set[str]) -> tuple[list[dict], list[dict]]:
    fresh, feed_status = [], []
    for label, url in NEWS_FEEDS:
        try:
            parsed = feedparser.parse(url)
            status = {"feed": label, "http_status": getattr(parsed, "status", None), "entries": len(parsed.entries), "bozo": bool(parsed.bozo)}
            feed_status.append(status)
            for entry in parsed.entries[:MAX_ITEMS_PER_FEED]:
                link = str(entry.get("link", "")).strip()
                title = re.sub(r"\s+", " ", str(entry.get("title", "")).strip())
                if not link or not title:
                    continue
                key = hashlib.sha256(link.encode("utf-8")).hexdigest()
                if key in seen:
                    continue
                seen.add(key)
                fresh.append({
                    "id": key[:16], "title": title, "published": entry.get("published", entry.get("updated", "")),
                    "link": link, "source_feed": label,
                    "summary": re.sub(r"<[^>]+>", " ", str(entry.get("summary", "")))[:1200],
                })
        except Exception as exc:
            feed_status.append({"feed": label, "error_type": type(exc).__name__})
    return fresh, feed_status

def load_buyer_leads() -> list[dict]:
    raw = read_json(LEADS_FILE, [])
    if not isinstance(raw, list):
        return []
    # Keep contact details out of the inference request and report.
    allowed = ("lead_id", "target_area", "preferred_area", "budget_usd", "budget_min_usd",
               "budget_max_usd", "property_type", "timeline", "status")
    return [{k: row[k] for k in allowed if k in row} for row in raw
            if isinstance(row, dict) and str(row.get("status", "active")).lower() == "active"]

def analyze(items: list[dict], leads: list[dict]) -> dict:
    from scripts.autopilot.agent_runtime import invoke_agent
    payload = {"articles": items[:60], "active_buyer_profiles": leads[:100],
               "rules": ["Cite source article IDs and links.", "Do not invent listings, prices, owners, zoning decisions or commissions.",
                         "Treat news as a signal, not proof of a property opportunity.",
                         "Only match a buyer when area, type and budget evidence supports the match.",
                         "Flag missing comparable-sales evidence; never label a property undervalued without it.",
                         "Prepare outreach drafts only; never send messages."]}
    return invoke_agent("real-estate-scout",
        "You are a cautious Uganda-first property market research analyst. Extract infrastructure, planning, housing supply, financing and property-market signals. Identify explicit public listing leads only when an article contains one. Match only supplied active buyer profiles. Return JSON keys market_signals (array), public_listing_leads (array), matched_buyer_opportunities (array), evidence_gaps (array), broker_outreach_drafts (array), high_priority_alert (boolean). Include source_id and source_url for every claim. Do not state that an item is undervalued without comparable sales evidence.",
        payload)

def main():
    now = datetime.now(timezone.utc).isoformat()
    seen = load_seen()
    fresh, feed_status = fetch_items(seen)
    leads = load_buyer_leads()
    analysis = analyze(fresh, leads) if fresh and os.getenv("AI_RUN_ENABLED", "false").lower() == "true" else {
        "status": "not_run" if not fresh else "ai_disabled",
        "reason": "No fresh articles" if not fresh else "AI_RUN_ENABLED is not true",
        "market_signals": [], "public_listing_leads": [], "matched_buyer_opportunities": [],
        "evidence_gaps": ["AI analysis pending"], "broker_outreach_drafts": [], "high_priority_alert": False}
    result = {"timestamp": now, "agent": "real_estate_broker", "articles_scanned": len(fresh),
              "active_buyer_profiles": len(leads), "fresh_articles": fresh, "feed_status": feed_status,
              "analysis": analysis, "outbound_messages_sent": 0,
              "valuation_status": "no_automated_valuation_without_verified_comparable_sales"}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "property_news_scout_latest.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    event = {"timestamp": now, "vertical": "real_estate", "event_type": "property_news_scan",
             "status": "completed" if not any(x.get("error_type") for x in feed_status) else "partial",
             "articles_scanned": len(fresh), "artifact": "artifacts/real_estate/property_news_scout_latest.json",
             "verified": False, "outbound_messages_sent": 0}
    for event_path in (EVENT_FILE, ROOT / "artifacts" / "events.jsonl"):
        event_path.parent.mkdir(parents=True, exist_ok=True)
        with event_path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(event) + "\n")
    save_seen(seen)
    print(json.dumps({"articles_scanned": len(fresh), "feeds": len(feed_status), "buyer_profiles": len(leads),
                      "ai_status": analysis.get("status", "ok"), "outbound_messages_sent": 0}))

if __name__ == "__main__":
    main()
