"""Append a deduplicated two-hour operations summary to the Google Sheets ledger."""
from __future__ import annotations
import json, os
from datetime import datetime, timezone
from google.oauth2 import service_account
from googleapiclient.discovery import build

def main():
    raw=os.getenv("DRIVE_SERVICE_ACCOUNT_JSON","")
    sheet=os.getenv("OPS_SPREADSHEET_ID","")
    if not raw or not sheet:
        print("Ledger append skipped: Drive service-account or OPS_SPREADSHEET_ID missing.")
        return 0
    creds=service_account.Credentials.from_service_account_info(json.loads(raw),scopes=["https://www.googleapis.com/auth/spreadsheets"])
    api=build("sheets","v4",credentials=creds,cache_discovery=False)
    run_id=os.getenv("GITHUB_RUN_ID","manual")
    existing=api.spreadsheets().values().get(spreadsheetId=sheet,range="Sheet1!F:F").execute().get("values",[])
    if any(row and row[0]==f"run:{run_id}" for row in existing):
        print(json.dumps({"ledger":"already_recorded","run_id":run_id})); return 0
    report=json.loads(open("artifacts/reports/executive_brief.json",encoding="utf-8").read())
    url=f"https://github.com/{os.getenv('GITHUB_REPOSITORY','')}/actions/runs/{run_id}"
    row=[datetime.now(timezone.utc).isoformat(),"ops","executive_brief","GitHub Actions",report.get("status","unknown"),f"run:{run_id}",True,"","","","",url,f"{report.get('event_count',0)} events; {report.get('errors',0)} errors; verified net USD {report.get('verified_net_usd',0):.2f}",False]
    api.spreadsheets().values().append(spreadsheetId=sheet,range="Sheet1!A:N",valueInputOption="RAW",insertDataOption="INSERT_ROWS",body={"values":[row]}).execute()
    print(json.dumps({"ledger":"appended","run_id":run_id}))
    return 0
if __name__=="__main__": raise SystemExit(main())
