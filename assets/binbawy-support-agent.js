(()=>{"use strict";
if(document.getElementById("binbawy-support-root"))return;
const root=document.createElement("div");root.id="binbawy-support-root";document.body.appendChild(root);
const style=document.createElement("style");style.textContent=`
#binbawy-support-root{font-family:system-ui,-apple-system,Segoe UI,sans-serif;position:relative;z-index:2147483000}
#bb-support-launch{position:fixed;right:22px;bottom:22px;border:0;border-radius:999px;background:#102c35;color:#fff;padding:15px 20px;font-weight:750;box-shadow:0 10px 35px #102c3540;cursor:pointer;display:flex;gap:10px;align-items:center}
#bb-support-launch span{width:9px;height:9px;border-radius:50%;background:#42e8d0;display:inline-block}
#bb-support-panel{position:fixed;right:22px;bottom:84px;width:min(390px,calc(100vw - 28px));height:min(570px,calc(100dvh - 115px));background:#fff;border:1px solid #dce5e8;border-radius:20px;box-shadow:0 24px 80px #102c3530;display:none;overflow:hidden;color:#15252c}
#bb-support-panel.bb-open{display:flex;flex-direction:column}
#bb-support-head{padding:17px 18px;background:#102c35;color:#fff;display:flex;align-items:center;justify-content:space-between}
#bb-support-head strong{display:block;font-size:14px}#bb-support-head small{display:block;color:#b9d0d2;font-size:11px;margin-top:3px}
#bb-support-close{border:0;background:#ffffff18;color:white;border-radius:50%;width:34px;height:34px;font-size:20px;cursor:pointer}
#bb-support-messages{flex:1;overflow:auto;padding:16px;background:#f6f9f9;display:flex;flex-direction:column;gap:10px}
.bb-msg{max-width:88%;padding:10px 12px;border-radius:14px;font-size:13px;line-height:1.5;white-space:pre-wrap;overflow-wrap:anywhere}
.bb-msg.bot{align-self:flex-start;background:white;border:1px solid #e3ebed}.bb-msg.user{align-self:flex-end;background:#dff7f1;color:#123c36}
#bb-support-form{padding:12px;border-top:1px solid #e6edef;background:white}
#bb-support-entry{display:flex;gap:7px}#bb-support-input{min-width:0;flex:1;border:1px solid #d8e2e5;border-radius:12px;padding:12px;font:inherit;font-size:13px;outline-color:#1b8879}
#bb-support-send,#bb-support-mic{border:0;border-radius:11px;background:#102c35;color:white;padding:0 14px;font-weight:700;cursor:pointer}
#bb-support-tools{display:flex;justify-content:space-between;gap:8px;margin-top:9px;font-size:11px;color:#64777d}
#bb-support-tools button{border:0;background:transparent;color:#12675e;text-decoration:underline;cursor:pointer;padding:2px}
#bb-support-note{font-size:10px;color:#77888d;margin-top:7px;line-height:1.4}
#bb-support-send:disabled{opacity:.55;cursor:wait}
@media(max-width:520px){#bb-support-launch{right:14px;bottom:14px}#bb-support-panel{right:8px;bottom:74px;width:calc(100vw - 16px);height:min(620px,calc(100dvh - 90px))}}
`;document.head.appendChild(style);
root.innerHTML=`
<button id="bb-support-launch" type="button" aria-expanded="false" aria-controls="bb-support-panel"><span></span> Ask BINBAWY</button>
<section id="bb-support-panel" role="dialog" aria-label="BINBAWY TECH UG customer support" aria-modal="false">
<header id="bb-support-head"><div><strong>BINBAWY TECH UG Support</strong><small>AI assistant · Uganda, East Africa & global</small></div><button id="bb-support-close" aria-label="Close support">×</button></header>
<div id="bb-support-messages" aria-live="polite"><div class="bb-msg bot">Hello. Welcome to BINBAWY TECH UG. Are you looking for software, AI automation, one of our products, or digital-skills resources?</div></div>
<form id="bb-support-form"><div id="bb-support-entry"><input id="bb-support-input" maxlength="700" autocomplete="off" placeholder="Type your question…" aria-label="Your question" required><button id="bb-support-send" type="submit">Send</button></div>
<div id="bb-support-tools"><span id="bb-support-status">Replies are generated from approved company information.</span><span><button id="bb-support-mic" type="button" aria-label="Speak your question">🎙 Voice</button> <button id="bb-support-read" type="button">Read replies</button></span></div>
<div id="bb-support-note">AI assistant, not a human employee. For a person, call the Founder on <a href="tel:+256747740534">+256 747 740 534</a>. Website: <a href="https://binbawy-tech-ug.vercel.app/">binbawy-tech-ug.vercel.app</a>.</div></form></section>`;
const $=id=>document.getElementById(id),panel=$("bb-support-panel"),messages=$("bb-support-messages"),input=$("bb-support-input"),send=$("bb-support-send"),status=$("bb-support-status");let history=[],speakReplies=true;
function open(){panel.classList.add("bb-open");$("bb-support-launch").setAttribute("aria-expanded","true");input.focus()}
function close(){panel.classList.remove("bb-open");$("bb-support-launch").setAttribute("aria-expanded","false")}
$("bb-support-launch").addEventListener("click",()=>panel.classList.contains("bb-open")?close():open());$("bb-support-close").addEventListener("click",close);
function add(text,who){const el=document.createElement("div");el.className="bb-msg "+who;el.textContent=text;messages.appendChild(el);messages.scrollTop=messages.scrollHeight;return el}
function speak(text){if(!speakReplies||!("speechSynthesis"in window))return;window.speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang="en-UG";u.rate=1;window.speechSynthesis.speak(u)}
$("bb-support-read").addEventListener("click",()=>{speakReplies=!speakReplies;$("bb-support-read").textContent=speakReplies?"Read replies":"Voice replies off";});
$("bb-support-mic").addEventListener("click",()=>{const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR){status.textContent="Voice input is not supported in this browser. Please type your question.";return}const rec=new SR();rec.lang="en-UG";rec.interimResults=false;rec.maxAlternatives=1;status.textContent="Listening…";rec.onresult=e=>{input.value=e.results[0][0].transcript;status.textContent="Voice captured. Press Send.";input.focus()};rec.onerror=()=>status.textContent="Could not capture speech. Please type your question.";rec.onend=()=>{if(status.textContent==="Listening…")status.textContent="You can type or use voice input."};rec.start()});
$("bb-support-form").addEventListener("submit",async e=>{e.preventDefault();const message=input.value.trim();if(message.length<2)return;add(message,"user");history.push({role:"user",text:message});input.value="";send.disabled=true;status.textContent="Preparing a reply…";try{const res=await fetch("/api/gemini-chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message,history:history.slice(-6)})});const data=await res.json();if(!res.ok)throw new Error(data.error||"Support is temporarily unavailable.");const answer=String(data.answer||"I cannot confirm that detail. You can call the Founder for assistance.").slice(0,1600);add(answer,"bot");history.push({role:"model",text:answer});speak(answer);status.textContent="Ask another question or call the Founder for personal assistance."}catch(err){add("I cannot connect to the support service right now. Please try again or call the Founder on +256 747 740 534. Website: https://binbawy-tech-ug.vercel.app/","bot");status.textContent="Connection unavailable."}finally{send.disabled=false;input.focus()}});
})();