"""Email the executive brief and its Drive archive link when credentials exist."""
from __future__ import annotations
import json, os, smtplib
from email.message import EmailMessage
from pathlib import Path

def main():
    base=Path("artifacts")
    report=json.loads((base/"reports/executive_brief.json").read_text(encoding="utf-8"))
    body=(base/"reports/executive_brief.txt").read_text(encoding="utf-8")
    archive=json.loads((base/"drive_archive_manifest.json").read_text(encoding="utf-8")) if (base/"drive_archive_manifest.json").exists() else {"archived":False}
    if archive.get("archived"):
        body += "\nDrive archive: "+archive.get("folder_url","")
    else:
        body += "\nDrive archive: skipped — "+archive.get("reason","credentials or folder access unavailable")
    user=os.getenv("GMAIL_SMTP_USER","")
    password=os.getenv("GMAIL_APP_PASSWORD","").replace(" ","")
    recipient=os.getenv("EXECUTIVE_REPORT_TO","")
    if not all([user,password,recipient]):
        report["email_sent"]=False
        report["email_skip_reason"]="GMAIL_SMTP_USER, GMAIL_APP_PASSWORD or EXECUTIVE_REPORT_TO missing"
        print(json.dumps(report)); return 0
    msg=EmailMessage()
    msg["Subject"]="BINBAWY TECH UG — 2-hour executive brief"
    msg["From"]=user; msg["To"]=recipient; msg.set_content(body)
    with smtplib.SMTP(os.getenv("GMAIL_SMTP_HOST","smtp.gmail.com"),587,timeout=30) as smtp:
        smtp.starttls(); smtp.login(user,password); smtp.send_message(msg)
    report["email_sent"]=True
    (base/"reports/executive_brief.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"email_sent":True,"drive_archived":archive.get("archived",False),"event_count":report["event_count"]}))
if __name__=="__main__": main()
