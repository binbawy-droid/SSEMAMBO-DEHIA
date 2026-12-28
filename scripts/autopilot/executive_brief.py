"""Build an executive summary from GitHub and Google Sheets events for the last 120 minutes."""
from __future__ import annotations
import argparse, json, os
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Ensure repository-root package imports work when this file is run by path in CI.
import sys
_REPO_ROOT = str(Path(__file__).resolve().parents[2])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

def collect(path: Path, since: datetime) -> list[dict]:
    rows=[]
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                item=json.loads(line)
                ts=datetime.fromisoformat(str(item.get("timestamp","")).replace("Z","+00:00"))
                if ts.tzinfo is None: ts=ts.replace(tzinfo=timezone.utc)
                if ts>=since: rows.append(item)
            except (ValueError,TypeError,json.JSONDecodeError): continue
    return rows

def sheet_row_to_event(row: list) -> dict | None:
    if not row or str(row[0]).lower() in {"timestamp_utc","timestamp"}: return None
    padded=list(row)+[""]*14
    try:
        verified=str(padded[6]).strip().lower() in {"true","1","yes"}
        net=float(padded[9]) if padded[9] not in ("",None) else 0.0
    except (ValueError,TypeError): verified=False; net=0.0
    return {"timestamp":str(padded[0]),"vertical":str(padded[1] or "ops"),"event_type":str(padded[2]),"source":str(padded[3]),"status":str(padded[4]),"record_ref":str(padded[5]),"verified":verified,"net_usd":net,"currency":str(padded[10]),"artifact_url":str(padded[11]),"notes":str(padded[12])}

def read_sheet_events(since: datetime | None = None) -> list[dict]:
    raw=os.getenv("DRIVE_SERVICE_ACCOUNT_JSON","")
    spreadsheet_id=os.getenv("OPS_SPREADSHEET_ID","")
    if not raw or not spreadsheet_id: return []
    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
        creds=service_account.Credentials.from_service_account_info(json.loads(raw),scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"])
        service=build("sheets","v4",credentials=creds,cache_discovery=False)
        result=service.spreadsheets().values().get(spreadsheetId=spreadsheet_id,range="Sheet1!A1:N").execute()
        events=[]
        for row in result.get("values",[])[1:]:
            event=sheet_row_to_event(row)
            if event is None: continue
            try:
                ts=datetime.fromisoformat(event["timestamp"].replace("Z","+00:00"))
                if ts.tzinfo is None: ts=ts.replace(tzinfo=timezone.utc)
                if since is None or ts>=since: events.append(event)
            except ValueError: continue
        return events
    except Exception as exc:
        print(json.dumps({"sheets_read":"skipped","error_type":type(exc).__name__}))
        return []

def build_brief(events: list[dict], start: datetime, end: datetime) -> dict:
    counts=Counter(str(x.get("vertical","ops")) for x in events)
    errors=[x for x in events if x.get("status") in {"failed","error"}]
    paid=[x for x in events if x.get("event_type")=="sale" and x.get("verified") is True]
    net=sum(float(x.get("net_usd",0) or 0) for x in paid)
    return {"window_start":start.isoformat(),"window_end":end.isoformat(),"event_count":len(events),"vertical_counts":dict(counts),"verified_paid_sales":len(paid),"verified_net_usd":round(net,2),"unverified_revenue_not_counted":True,"errors":len(errors),"events":events,"status":"NEEDS_ATTENTION" if errors else "NO_RECORDED_FAILURES"}

def render(report: dict) -> str:
    lines=[
      "BINBAWY TECH UG — TWO-HOUR EXECUTIVE BRIEF",
      f"Window: {report['window_start']} to {report['window_end']}",
      f"Activity: {report['event_count']} logged events; by vertical: {report['vertical_counts'] or 'no activity recorded'}",
      f"Real estate: {report['vertical_counts'].get('real_estate',0)} logged events",
      f"Shopify/e-commerce: {report['vertical_counts'].get('ecommerce',0)} logged events",
      f"Kaggle/Gumroad: {report['vertical_counts'].get('kaggle',0)+report['vertical_counts'].get('gumroad',0)} logged events",
      f"System: {report['errors']} recorded errors; status {report['status']}",
      f"Verified net USD: {report['verified_net_usd']:.2f} across {report['verified_paid_sales']} verified paid sales",
      "Revenue is not inferred from draft listings, unverified events or synthetic datasets.",
    ]
    ai=report.get("ai_commentary",{})
    if ai.get("status")=="ok": lines.append("AI synthesis: "+json.dumps(ai.get("result",{}),ensure_ascii=False))
    return "\n".join(lines)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--events",default="artifacts/events.jsonl")
    parser.add_argument("--output",default="artifacts/reports")
    args=parser.parse_args()
    end=datetime.now(timezone.utc); start=end-timedelta(hours=2)
    events=collect(Path(args.events),start)
    events.extend(read_sheet_events(start))
    report=build_brief(events,start,end)
    from scripts.autopilot.agent_runtime import invoke_agent
    metrics={"event_count":report["event_count"],"vertical_counts":report["vertical_counts"],"errors":report["errors"],"verified_paid_sales":report["verified_paid_sales"],"verified_net_usd":report["verified_net_usd"]}
    report["ai_commentary"]=invoke_agent("executive-briefer","Summarise this operations snapshot. Return JSON with executive_summary, top_risks and next_actions. Use only supplied metrics; do not invent activity or revenue.",{"kpi_window":metrics})
    output=Path(args.output); output.mkdir(parents=True,exist_ok=True)
    (output/"executive_brief.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (output/"executive_brief.txt").write_text(render(report)+"\n",encoding="utf-8")
    print(json.dumps({"event_count":len(events),"status":report["status"],"verified_net_usd":report["verified_net_usd"],"ai_status":report["ai_commentary"].get("status")}))
if __name__=="__main__": main()
