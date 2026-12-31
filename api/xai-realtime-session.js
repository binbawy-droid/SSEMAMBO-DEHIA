const ORIGIN = "https://binbawy-tech-ug.vercel.app";
const AGENT_ID = process.env.XAI_AGENT_ID || "agent_x2G3DXJWYRf7eaZu";
const WINDOW_MS = 60_000;
const recent = new Map();
function send(res,status,body){res.setHeader("Cache-Control","no-store");return res.status(status).json(body);}
function allowed(req){return req.headers.origin===ORIGIN;}
function limited(req){
 const ip=String(req.headers["x-real-ip"]||req.headers["x-forwarded-for"]||"unknown").split(",")[0].trim();
 const now=Date.now(),entry=recent.get(ip);
 if(entry&&now-entry.start<WINDOW_MS&&entry.count>=8)return true;
 if(!entry||now-entry.start>=WINDOW_MS)recent.set(ip,{start:now,count:1});else entry.count++;
 if(recent.size>2000)for(const [key,value] of recent)if(now-value.start>120_000)recent.delete(key);
 return false;
}
export default async function handler(req,res){
 if(req.method!=="POST")return send(res,405,{error:"Method not allowed"});
 if(!allowed(req))return send(res,403,{error:"Origin not allowed"});
 if(limited(req))return send(res,429,{error:"Please wait before starting another voice session."});
 if(!process.env.XAI_API_KEY)return send(res,503,{error:"Voice support is not configured. Please use text chat or call the Founder."});
 try{
  const upstream=await fetch("https://api.x.ai/v1/realtime/client_secrets",{
   method:"POST",
   headers:{"Authorization":`Bearer ${process.env.XAI_API_KEY}`,"Content-Type":"application/json"},
   body:JSON.stringify({expires_after:{seconds:300}}),
   signal:AbortSignal.timeout(10000)
  });
  const data=await upstream.json().catch(()=>({}));
  if(!upstream.ok){console.error("xAI client secret error",upstream.status);return send(res,502,{error:"Voice service is temporarily unavailable."});}
  const value=data?.value||data?.client_secret?.value||data?.client_secret;
  if(typeof value!=="string"||!value)return send(res,502,{error:"Voice provider returned an invalid session token."});
  return send(res,200,{client_secret:value,agent_id:AGENT_ID,expires_at:data.expires_at||data?.client_secret?.expires_at||null});
 }catch(error){console.error("xAI voice session failure",error.message);return send(res,502,{error:"Voice service is temporarily unavailable."});}
}
