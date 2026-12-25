"""Route a single repository-dispatch event to specialist agents; no external side effects."""
from __future__ import annotations
import json, os
from pathlib import Path
from scripts.autopilot.agents import route_event, critic_scan
from scripts.autopilot.agent_runtime import invoke_agent

PROMPTS={
 "re-speed-to-lead":"Qualify a real-estate inquiry. Return JSON: lead_score (0-100), intent_tier, missing_questions, concise reply_draft. Do not send messages. Do not infer facts.",
 "re-viewing-crm":"Prepare a CRM record and viewing-request checklist from the lead context. Return JSON: lead_status, required_fields, viewing_request_draft, follow_up_due. Do not access calendars or book appointments.",
 "shopify-support-cart":"Triage this e-commerce support event. Return JSON: issue_type, priority, evidence_needed, safe_reply_draft. Do not refund or contact customers.",
 "catalog-aeo":"Create a factual SEO and answer-engine-optimised product listing from supplied product facts. Return JSON: title, description, bullet_features, faq, schema. Never invent specifications or claims.",
 "executive-briefer":"Summarise this event as a concise structured operations update. Return JSON: summary, status, blockers, next_actions.",
 "repo-packager":"Review the supplied release metadata and produce a package checklist and draft Gumroad listing. Return JSON: checklist, risks, draft_listing. Do not publish.",
 "critic-compliance":"Review this generated output for unsupported claims, personal data exposure, unsafe instructions and policy issues. Return JSON: decision (PASS/BLOCK), findings, required_approvals.",
 "self-healing-archiver":"Analyse the supplied failed-run summary. Return JSON: likely_root_cause, evidence_needed, safe_patch_proposal, regression_tests, rollback_plan. Never modify files or merge code; propose a draft patch for founder review."
}
PII_KEYS={"name","full_name","email","phone","mobile","address","customer_email","customer_phone","buyer_email","contact_name"}
def minimize(value):
    if isinstance(value,dict):
        return {k:("[REDACTED]" if k.lower() in PII_KEYS else minimize(v)) for k,v in value.items()}
    if isinstance(value,list): return [minimize(v) for v in value]
    return value

def main():
    payload=json.loads(os.getenv("EVENT_PAYLOAD","{}"))
    event={"type":os.getenv("EVENT_TYPE","unknown"),**payload}
    route=route_event(event)
    context=minimize(payload)
    results=[]
    for agent_id in route["route"]:
        instruction=PROMPTS.get(agent_id,"Process the event safely. Return a JSON object with status, findings and next_actions.")
        result=invoke_agent(agent_id,instruction,context)
        critic=critic_scan(json.dumps(result,ensure_ascii=False),action="internal")
        results.append({"agent_id":agent_id,"result":result,"critic":critic})
    model_critic=invoke_agent("critic-compliance",PROMPTS["critic-compliance"],{"event_type":route["event_type"],"generated_results":results})
    local_critic=critic_scan(json.dumps(results,ensure_ascii=False),action="internal")
    out=Path("artifacts/agent_runs.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps({"route":route,"results":results,"model_critic":model_critic,"local_critic":local_critic,"external_actions_performed":False},indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"event_type":route["event_type"],"routed_agents":route["route"],"results":len(results),"critic_status":model_critic.get("status"),"external_actions_performed":False}))
if __name__=="__main__": main()
