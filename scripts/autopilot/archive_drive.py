"""Archive run outputs to a shared Google Drive folder using a service account."""
from __future__ import annotations
import json, os, sys
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES=["https://www.googleapis.com/auth/drive"]
def main():
    raw=os.getenv("DRIVE_SERVICE_ACCOUNT_JSON","")
    parent=os.getenv("DRIVE_AUTOPILOT_FOLDER_ID","")
    if not raw or not parent:
        print("Drive archive skipped: DRIVE_SERVICE_ACCOUNT_JSON or DRIVE_AUTOPILOT_FOLDER_ID missing.")
        return 0
    info=json.loads(raw)
    creds=service_account.Credentials.from_service_account_info(info,scopes=SCOPES)
    drive=build("drive","v3",credentials=creds,cache_discovery=False)
    folder={"name":os.getenv("DRIVE_BATCH_NAME","Run-"+os.getenv("GITHUB_RUN_ID","manual")),"mimeType":"application/vnd.google-apps.folder","parents":[parent]}
    created=drive.files().create(body=folder,fields="id,name,webViewLink").execute()
    folder_id=created["id"]
    uploaded=[]
    for path in sorted(Path("artifacts").rglob("*")):
        if path.is_file():
            media=MediaFileUpload(str(path),resumable=True)
            file=drive.files().create(body={"name":path.name,"parents":[folder_id]},media_body=media,fields="id,name,webViewLink").execute()
            uploaded.append({"name":file["name"],"url":file.get("webViewLink",""),"id":file["id"]})
    manifest={"folder":created,"files":uploaded,"github_run_id":os.getenv("GITHUB_RUN_ID","manual")}
    Path("artifacts/drive_archive_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"drive_folder_url":created.get("webViewLink"),"uploaded":len(uploaded)}))
    return 0
if __name__=="__main__": raise SystemExit(main())
