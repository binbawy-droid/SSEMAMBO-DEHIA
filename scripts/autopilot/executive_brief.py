"""Build an executive summary from structured JSONL events for the last 120 minutes."""
from __future__ import annotations
import argparse, json, os, smtplib
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from pathlib import Path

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

def build_brief(events: list[dict], start: datetime, end: datetime) -> dict:
    counts=Counter(str(x.get("vertical","ops")) for x in events)
    errors=[x for x in events if x.get("status") in {"failed","error"}]
    paid=[x for x in events if x.get("event_type")=="sale" and x.get("verified") is True]
    net=sum(float(x.get("net_usd",0) or 0) for x in paid)
    return {"window_start":start.isoformat(),"window_end":end.isoformat(),"event_count":len(events),"vertical_counts":dict(counts),"verified_paid_sales":len(paid),"verified_net_usd":round(net,2),"unverified_revenue_not_counted":True,"errors":len(errors),"events":events,"status":"NEEDS_ATTENTION" if errors else "NO_RECORDED_FAILURES"}

def render(b: dict) -> str:
    return "\n".join([
      "BINBAWY TECH UG — TWO-HOUR EXECUTIVE BRIEF",
      f"Window: {b['window_start']} to {b['window_end']}",
      f"Activity: {b['event_count']} logged events; by vertical: {b['vertical_counts'] or 'no activity recorded'}",
      f"Real estate: {b['vertical_counts'].get('real_estate',0)} logged events",
      f"Shopify/e-commerce: {b['vertical_counts'].get('ecommerce',0)} logged events",
      f"Kaggle/Gumroad: {b['vertical_counts'].get('kaggle',0)+b['vertical_counts'].get('gumroad',0)} logged events",
      f"System: {b['errors']} recorded errors; status {b['status']}",
      f"Verified net USD: {b['verified_net_usd']:.2f} across {b['verified_paid_sales']} verified paid sales",
      "Revenue is not inferred from draft listings, unverified events or synthetic datasets.",
    ])

def send_email(body: str) -> bool:
    host=os.getenv("GMAIL_SMTP_HOST","smtp.gmail.com")
    user=os.getenv("GMAIL_SMTP_USER","")
    password=os.getenv("GMAIL_APP_PASSWORD","")
    recipient=os.getenv("EXECUTIVE_REPORT_TO","")
    if not all([user,password,recipient]): return False
    msg=EmailMessage()
    msg["Subject"]="BINBAWY TECH UG — 2-hour executive brief"
    msg["From"]=user; msg["To"]=recipient; msg.set_content(body)
    with smtplib.SMTP(host,587,timeout=30) as smtp:
        smtp.starttls(); smtp.login(user,password); smtp.send_message(msg)
    return True

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--events",default="artifacts/events.jsonl")
    p.add_argument("--output",default="artifacts/reports")
    a=p.parse_args()
    end=datetime.now(timezone.utc); start=end-timedelta(hours=2)
    events=collect(Path(a.events),start); report=build_brief(events,start,end)
    out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    (out/"executive_brief.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    text=render(report); (out/"executive_brief.txt").write_text(text+"\n",encoding="utf-8")
    sent=send_email(text); report["email_sent"]=sent
    (out/"executive_brief.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"email_sent":sent,"event_count":len(events),"status":report["status"],"verified_net_usd":report["verified_net_usd"]}))
if __name__=="__main__": main()
