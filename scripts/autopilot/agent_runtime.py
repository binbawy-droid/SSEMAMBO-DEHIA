"""Cost-bounded model adapter for the ten specialist agents."""
from __future__ import annotations
import json, os, urllib.request, urllib.error
from typing import Any

MODEL_MAP={
 "intent-router":("groq","llama-3.3-70b-versatile"),
 "executive-briefer":("gemini","gemini-2.5-flash"),
 "re-speed-to-lead":("groq","llama-3.3-70b-versatile"),
 "re-viewing-crm":("groq","llama-3.1-8b-instant"),
 "shopify-support-cart":("groq","llama-3.3-70b-versatile"),
 "catalog-aeo":("gemini","gemini-2.5-flash"),
 "repo-packager":("gemini","gemini-2.5-flash"),
 "self-healing-archiver":("gemini","gemini-2.5-flash"),
 "critic-compliance":("groq","llama-3.3-70b-versatile"),
 "self-healing-archiver":("gemini","gemini-2.5-flash"),
 "real-estate-scout":("groq","llama-3.3-70b-versatile"),
}
MAX_CALLS=int(os.getenv("MAX_MODEL_CALLS_PER_RUN","10"))
MAX_TOKENS=min(int(os.getenv("MAX_MODEL_OUTPUT_TOKENS","900")),1200)
_calls=0

def invoke_agent(agent_id: str, instruction: str, payload: dict[str,Any]) -> dict[str,Any]:
    global _calls
    if agent_id not in MODEL_MAP:
        return {"status":"unsupported_agent","agent_id":agent_id}
    if os.getenv("AI_RUN_ENABLED","false").lower()!="true":
        return {"status":"disabled","reason":"AI_RUN_ENABLED is not true"}
    if _calls>=MAX_CALLS:
        return {"status":"run_limit_reached","max_calls":MAX_CALLS}
    provider,model=MODEL_MAP[agent_id]
    if provider=="gemini":
        key=os.getenv("GEMINI_API_KEY","")
        if not key: return {"status":"missing_provider_key","provider":provider}
        url=f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
        body={"contents":[{"role":"user","parts":[{"text":instruction+"\\nReturn only a JSON object. Input data:\\n"+json.dumps(payload,ensure_ascii=False)}]}],
              "generationConfig":{"responseMimeType":"application/json","maxOutputTokens":MAX_TOKENS,"temperature":0.2}}
    else:
        key=os.getenv("GROQ_API_KEY","")
        if not key: return {"status":"missing_provider_key","provider":provider}
        url="https://api.groq.com/openai/v1/chat/completions"
        body={"model":model,"messages":[{"role":"system","content":instruction+" Return only a valid JSON object."},{"role":"user","content":json.dumps(payload,ensure_ascii=False)}],
              "temperature":0.2,"max_tokens":MAX_TOKENS,"response_format":{"type":"json_object"}}
    req=urllib.request.Request(url,data=json.dumps(body).encode(),headers={"Content-Type":"application/json","Authorization":"Bearer "+key} if provider=="groq" else {"Content-Type":"application/json"},method="POST")
    _calls+=1
    try:
        with urllib.request.urlopen(req,timeout=45) as response: result=json.loads(response.read().decode())
        if provider=="gemini":
            text=result["candidates"][0]["content"]["parts"][0]["text"]
        else:
            text=result["choices"][0]["message"]["content"]
        parsed=json.loads(text)
        if not isinstance(parsed,dict): return {"status":"invalid_structured_output","agent_id":agent_id}
        return {"status":"ok","agent_id":agent_id,"provider":provider,"model":model,"result":parsed}
    except (urllib.error.HTTPError,urllib.error.URLError,TimeoutError,KeyError,IndexError,ValueError) as exc:
        # Do not log request headers, prompt payloads, or provider response bodies.
        return {"status":"provider_error","agent_id":agent_id,"error_type":type(exc).__name__}
