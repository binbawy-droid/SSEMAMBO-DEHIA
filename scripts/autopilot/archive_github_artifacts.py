"""Download recent GitHub Actions artifacts and failed-job logs for Drive archiving."""
from __future__ import annotations
import io, json, os, re, urllib.request, zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

API="https://api.github.com"
MAX_ARTIFACTS=12
MAX_DOWNLOAD=25*1024*1024
MAX_TOTAL=100*1024*1024

def request_bytes(url: str, token: str) -> bytes:
    req=urllib.request.Request(url,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    with urllib.request.urlopen(req,timeout=45) as response:
        data=response.read(MAX_DOWNLOAD+1)
    if len(data)>MAX_DOWNLOAD: raise ValueError("download_limit_exceeded")
    return data

def safe_extract(data: bytes, destination: Path, remaining: int) -> int:
    used=0
    root=destination.resolve()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for item in archive.infolist():
            if item.is_dir(): continue
            target=(destination/item.filename).resolve()
            if root not in target.parents: continue
            if item.file_size>MAX_DOWNLOAD or used+item.file_size>remaining: continue
            target.parent.mkdir(parents=True,exist_ok=True)
            with archive.open(item) as src, target.open("wb") as dst:
                copied=0
                while True:
                    chunk=src.read(1024*1024)
                    if not chunk: break
                    copied+=len(chunk)
                    if copied>MAX_DOWNLOAD: raise ValueError("member_limit_exceeded")
                    dst.write(chunk)
            used+=copied
    return used

def main():
    token=os.getenv("GH_TOKEN","")
    repo=os.getenv("GH_REPOSITORY","")
    if not token or not repo:
        print(json.dumps({"archived_upstream":False,"reason":"GH_TOKEN or GH_REPOSITORY missing"})); return 0
    since=datetime.now(timezone.utc)-timedelta(hours=2)
    headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"}
    req=urllib.request.Request(f"{API}/repos/{repo}/actions/runs?per_page=100",headers=headers)
    with urllib.request.urlopen(req,timeout=30) as response: runs=json.load(response).get("workflow_runs",[])
    base=Path("artifacts/upstream"); base.mkdir(parents=True,exist_ok=True)
    current=os.getenv("GITHUB_RUN_ID","")
    downloaded=0; total=0; failed_logs=0; failed_events=[]
    for run in runs:
        if str(run.get("id"))==current: continue
        try: updated=datetime.fromisoformat(str(run.get("updated_at","")).replace("Z","+00:00"))
        except ValueError: continue
        if updated<since: continue
        run_id=str(run.get("id",""))
        if not run_id.isdigit(): continue
        artifacts_req=urllib.request.Request(f"{API}/repos/{repo}/actions/runs/{run_id}/artifacts?per_page=30",headers=headers)
        with urllib.request.urlopen(artifacts_req,timeout=30) as response: artifacts=json.load(response).get("artifacts",[])
        for artifact in artifacts:
            if downloaded>=MAX_ARTIFACTS or total>=MAX_TOTAL: break
            if artifact.get("expired"): continue
            aid=str(artifact.get("id",""))
            if not aid.isdigit(): continue
            try:
                data=request_bytes(f"{API}/repos/{repo}/actions/artifacts/{aid}/zip",token)
                artifact_name=re.sub(r"[^A-Za-z0-9_-]+","_",str(artifact.get("name","artifact")))[:80] or "artifact"
                dest=base/run_id/artifact_name
                used=safe_extract(data,dest,MAX_TOTAL-total)
                if used:
                    downloaded+=1; total+=used
            except Exception as exc:
                print(json.dumps({"artifact_download":"skipped","artifact_id":aid,"error_type":type(exc).__name__}))
        if run.get("conclusion")=="failure" and failed_logs<3:
            jobs_req=urllib.request.Request(f"{API}/repos/{repo}/actions/runs/{run_id}/jobs?per_page=30",headers=headers)
            with urllib.request.urlopen(jobs_req,timeout=30) as response: jobs=json.load(response).get("jobs",[])
            for job in jobs:
                if job.get("conclusion")!="failure" or failed_logs>=3: continue
                try:
                    log=request_bytes(f"{API}/repos/{repo}/actions/jobs/{job['id']}/logs",token)
                    dest=base/run_id/"failed_logs"; dest.mkdir(parents=True,exist_ok=True)
                    log_path=dest/(str(job["id"])+".zip")
                    log_path.write_bytes(log)
                    failed_logs+=1; total+=len(log)
                    failed_events.append({"run_id":run_id,"workflow":run.get("name",""),"run_url":run.get("html_url",""),"job_id":str(job["id"]),"job_name":job.get("name",""),"log_archive_path":str(log_path),"status":"failed"})
                except Exception as exc:
                    failed_events.append({"run_id":run_id,"workflow":run.get("name",""),"run_url":run.get("html_url",""),"job_id":str(job["id"]),"job_name":job.get("name",""),"status":"failed","log_download_error":type(exc).__name__})
                    print(json.dumps({"job_log":"skipped","error_type":type(exc).__name__}))
    failed_file=Path("artifacts")/"failed_workflow_events.jsonl"
    with failed_file.open("w",encoding="utf-8") as handle:
        for event in failed_events: handle.write(json.dumps(event)+"\n")
    summary={"archived_upstream":True,"artifacts_downloaded":downloaded,"failed_job_logs_downloaded":failed_logs,"failed_events":len(failed_events),"uncompressed_bytes":total,"window_hours":2}
    (Path("artifacts")/"upstream_archive_summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary))
    return 0
if __name__=="__main__": raise SystemExit(main())
