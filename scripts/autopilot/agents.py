"""Small, auditable agent functions for the BINBAWY multi-vertical workflow.

Agents exchange JSON-compatible dictionaries. Side effects are intentionally
separated into adapters and approval-gated; no agent sends customer messages,
publishes listings, spends money or submits Kaggle work.
"""
from __future__ import annotations
import re
from datetime import datetime, timezone
from typing import Any

AGENTS = [
 {"id":"intent-router","name":"Intent Router Agent","squad":"Command & Reporting","model":"groq-llama-3.3-70b","trigger":"webhook, cron, manual","outputs":["route","normalized_event","risk_flags"]},
 {"id":"executive-briefer","name":"2-Hour Executive Briefer","squad":"Command & Reporting","model":"gemini-2.5-flash","trigger":"every 2 hours","outputs":["executive_brief","metrics","delivery_status"]},
 {"id":"re-speed-to-lead","name":"RE Speed-to-Lead Agent","squad":"Real Estate","model":"groq-llama-3.3-70b","trigger":"approved real-estate lead event","outputs":["lead_score","qualification_questions","reply_draft"]},
 {"id":"real-estate-scout","name":"Property & News Scout Agent","squad":"Real Estate","model":"groq-llama-3.3-70b","trigger":"every 30 minutes and before executive brief","outputs":["market_signals","public_listing_leads","buyer_matches","broker_outreach_drafts"]},
 {"id":"real-estate-scout","name":"Property & News Scout Agent","squad":"Real Estate","model":"groq-llama-3.3-70b","trigger":"every two hours","outputs":["market_signals","public_listing_leads","buyer_matches","broker_outreach_drafts"]},
 {"id":"re-viewing-crm","name":"RE Viewing & CRM Agent","squad":"Real Estate","model":"groq-llama-3.1-8b","trigger":"qualified lead","outputs":["crm_record","viewing_request","brochure_checklist"]},
 {"id":"shopify-support-cart","name":"Shopify Support & Cart Agent","squad":"E-Commerce","model":"groq-llama-3.3-70b","trigger":"Shopify order or abandoned checkout event","outputs":["support_triage","reply_draft","recovery_candidate"]},
 {"id":"catalog-aeo","name":"Catalog & AEO Merchandiser","squad":"E-Commerce","model":"gemini-2.5-flash","trigger":"product specification change","outputs":["seo_description","faq","structured_product_data"]},
 {"id":"kaggle-automl","name":"Kaggle Auto-ML Runner","squad":"Kaggle & Gumroad R&D","model":"kaggle-cli","trigger":"approved dataset/competition research task","outputs":["dataset_manifest","validation_report","training_plan"]},
 {"id":"repo-packager","name":"Repo Packager & Lister","squad":"Kaggle & Gumroad R&D","model":"gemini-2.5-flash","trigger":"QA-approved build","outputs":["release_bundle","readme","gumroad_draft_payload"]},
 {"id":"critic-compliance","name":"Critic & Compliance Gate","squad":"Guardrails & Ops","model":"groq-llama-3.3-70b","trigger":"before every external action","outputs":["decision","findings","required_approvals"]},
 {"id":"self-healing-archiver","name":"Self-Healing & Drive Archiver","squad":"Guardrails & Ops","model":"gemini-2.5-flash","trigger":"workflow completion or failure","outputs":["archive_manifest","repair_proposal","incident_summary"]},
]

def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

def route_event(event: dict[str, Any]) -> dict[str, Any]:
    kind = str(event.get("type", event.get("topic", "unknown"))).lower()
    mapping = {
        "real_estate.lead": ["re-speed-to-lead", "re-viewing-crm"],
        "real_estate_lead": ["re-speed-to-lead", "re-viewing-crm"],
        "shopify.order": ["shopify-support-cart"],
        "shopify_order": ["shopify-support-cart"],
        "shopify.abandoned_checkout": ["shopify-support-cart"],
        "shopify_abandoned_checkout": ["shopify-support-cart"],
        "shopify.product": ["catalog-aeo"],
        "product_update": ["catalog-aeo"],
        "kaggle.research": ["kaggle-automl"],
        "kaggle_research": ["kaggle-automl"],
        "product.package": ["repo-packager"],
        "product_package": ["repo-packager"],
        "cron.executive_brief": ["executive-briefer", "self-healing-archiver"],
        "workflow.failed": ["self-healing-archiver", "critic-compliance"],
    }
    return {"agent":"intent-router","route":mapping.get(kind,[]),"event_type":kind,"received_at":now_iso(),"requires_human_review":kind not in mapping}

def score_real_estate_lead(lead: dict[str, Any]) -> dict[str, Any]:
    score=0
    budget=lead.get("budget")
    if isinstance(budget,(int,float)) and budget>0: score+=25
    if lead.get("preferred_area"): score+=20
    if lead.get("timeline"): score+=20
    if lead.get("property_type"): score+=15
    if lead.get("contact_consent") is True: score+=20
    return {"agent":"re-speed-to-lead","lead_score":score,"tier":"high" if score>=70 else "medium" if score>=40 else "low","qualification_questions":[q for k,q in [("budget","What budget range are you working with?"),("preferred_area","Which area do you prefer?"),("timeline","When are you looking to move or purchase?"),("property_type","What property type do you need?")] if not lead.get(k)],"reply_draft_status":"not_generated_without_model","outbound_message_sent":False,"consent_verified":lead.get("contact_consent") is True}

def viewing_crm_record(lead: dict[str, Any]) -> dict[str, Any]:
    return {"agent":"re-viewing-crm","lead_reference":str(lead.get("lead_id","unassigned")),"status":"qualified_pending_human_confirmation","calendar_booking":"not_connected","transcript_storage":"pending_drive_integration","contact_consent":lead.get("contact_consent") is True}

def shopify_support_triage(order: dict[str, Any]) -> dict[str, Any]:
    return {"agent":"shopify-support-cart","order_reference":str(order.get("order_id","unknown")),"issue_type":str(order.get("issue_type","general")),"priority":"high" if order.get("payment_status")=="paid" and order.get("fulfillment_status")=="unfulfilled" else "normal","reply_draft_status":"requires_order_context","refund_or_cancel_executed":False,"customer_contact_sent":False}

def merchandiser_draft(product: dict[str, Any]) -> dict[str, Any]:
    name=str(product.get("title","Untitled product")).strip()
    description=str(product.get("description","")).strip()
    return {"agent":"catalog-aeo","title":name,"source_description":description,"seo_description_draft":description[:500],"faq_draft":[],"structured_product_data":{"@context":"https://schema.org","@type":"Product","name":name},"claims_verified":False,"publish_status":"DRAFT"}

def kaggle_research_plan(dataset: dict[str, Any]) -> dict[str, Any]:
    return {"agent":"kaggle-automl","dataset_reference":dataset.get("ref"),"license_status":"MUST_VERIFY_AT_SOURCE","competition_rules_status":"MUST_VERIFY_AT_SOURCE","training_plan_status":"NOT_STARTED","gpu_job_submitted":False,"competition_submission_sent":False}

def package_release(files: list[str], product_name: str) -> dict[str, Any]:
    return {"agent":"repo-packager","product_name":product_name,"file_count":len(files),"files":files,"qa_status":"REQUIRED","license_review":"REQUIRED","gumroad_status":"DRAFT_NOT_CREATED"}

SECRET_PATTERNS = [
 re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?([A-Za-z0-9_-]{16,})"),
 re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
 re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
]
def critic_scan(text: str, action: str = "internal") -> dict[str, Any]:
    findings=[]
    if any(p.search(text) for p in SECRET_PATTERNS): findings.append("possible_credential_exposure")
    if action in {"publish","send_customer_message","submit_competition","refund","charge","change_price","deploy_production"}:
        findings.append("founder_approval_required")
    return {"agent":"critic-compliance","decision":"BLOCK" if findings else "PASS","findings":findings,"required_approvals":findings.copy(),"external_action_executed":False}

def agent_registry() -> dict[str, Any]:
    return {"version":1,"generated_at":now_iso(),"agents":AGENTS,"operating_limits":{"customer_messages":"draft_only_until_consent_and_approval","storefront":"draft_only","kaggle_submissions":"approval_required","financial_actions":"approval_required","production_deployments":"approval_required","self_healing":"propose_patch_and_open_review_pr_only"}}
