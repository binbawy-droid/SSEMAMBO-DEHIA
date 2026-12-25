"""Archive run outputs to a dated Google Drive folder using a service account."""
from __future__ import annotations
import json, os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES=["https://www.googleapis.com/auth/drive"]
def get_or_create_folder(drive, name: str, parent_id: str) -> dict:
    safe=name.replace("'","\\'")
    q=f"name='{safe}' and mimeType='application/vnd.google-apps.folder' and '{parent_id}' in parents and trashed=false"
    found=drive.files().list(q=q,pageSize=10,fields="files(id,name,webViewLink)").execute().get("files",[])
    if found: return found[0]
    return drive.files().create(body={"name":name,"mimeType":"application/vnd.google-apps.folder","parents":[parent_id]},fields="id,name,webViewLink").execute()

def main():
    raw=os.getenv("DRIVE_SERVICE_ACCOUNT_JSON","")
    parent=os.getenv("DRIVE_AUTOPILOT_FOLDER_ID","")
    out=Path("artifacts"); out.mkdir(exist_ok=True)
    if not raw or not parent:
        manifest={"archived":False,"reason":"DRIVE_SERVICE_ACCOUNT_JSON or DRIVE_AUTOPILOT_FOLDER_ID missing","files":[]}
        (out/"drive_archive_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(manifest)); return 0
    info=json.loads(raw)
    creds=service_account.Credentials.from_service_account_info(info,scopes=SCOPES)
    drive=build("drive","v3",credentials=creds,cache_discovery=False)
    local_now=datetime.now(ZoneInfo("Africa/Kampala"))
    date_folder=get_or_create_folder(drive,local_now.strftime("%Y-%m-%d"),parent)
    batch=get_or_create_folder(drive,os.getenv("DRIVE_BATCH_NAME","Batch-"+local_now.strftime("%H-00")),date_folder["id"])
    uploaded=[]
    for path in sorted(out.rglob("*")):
        if path.is_file() and path.name!="drive_archive_manifest.json":
            media=MediaFileUpload(str(path),resumable=True)
            archive_name=str(path.relative_to(out)).replace("/","__").replace("\\\\","__")
            file=drive.files().create(body={"name":archive_name,"parents":[batch["id"]]},media_body=media,fields="id,name,webViewLink").execute()
            uploaded.append({"name":file["name"],"url":file.get("webViewLink",""),"id":file["id"]})
    manifest={"archived":True,"date_folder":date_folder,"batch_folder":batch,"folder_url":batch.get("webViewLink") or "https://drive.google.com/drive/folders/"+batch["id"],"files":uploaded,"github_run_id":os.getenv("GITHUB_RUN_ID","manual")}
    (out/"drive_archive_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    media=MediaFileUpload(str(out/"drive_archive_manifest.json"),resumable=True)
    drive.files().create(body={"name":"drive_archive_manifest.json","parents":[batch["id"]]},media_body=media,fields="id").execute()
    print(json.dumps({"archived":True,"drive_folder_url":manifest["folder_url"],"uploaded":len(uploaded)+1}))
    return 0
if __name__=="__main__": raise SystemExit(main())
