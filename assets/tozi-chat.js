/* GENERATED from Delgraphyha-Shorts-Factory-Public/src/tozi_chat.js - do not edit here */
(()=>{'use strict';
if(location.hostname==='delgraphyha-website.pages.dev'){location.replace('https://www.delgraphyha.com'+location.pathname+location.search+location.hash);return}
const sc=document.currentScript,api=(sc&&sc.dataset.api)||'',site=(sc&&sc.dataset.site)||'app';
const lang=(document.documentElement.lang||'de').slice(0,2);
const L={de:{b:'Tozi fragen',t:'Tozi-Assistent',p:'Ihre Frage …',s:'Senden',c:'Schließen',n:'Automatischer KI-Assistent, kein Mensch.',d:'Datenschutz',e:'Der Assistent ist gerade nicht erreichbar.'},en:{b:'Ask Tozi',t:'Tozi assistant',p:'Your question …',s:'Send',c:'Close',n:'Automated AI assistant, not a human.',d:'Privacy',e:'The assistant is not reachable right now.'},fa:{b:'پرسش از توزی',t:'دستیار توزی',p:'پرسش شما …',s:'ارسال',c:'بستن',n:'دستیار خودکار هوش مصنوعی، نه انسان.',d:'حریم خصوصی',e:'دستیار اکنون در دسترس نیست.'}}[lang]||{};
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const fab=el('button','tozi-fab',L.b);fab.type='button';fab.setAttribute('aria-expanded','false');
const panel=el('div','tozi-panel');panel.hidden=true;panel.setAttribute('role','dialog');panel.setAttribute('aria-label',L.t);
const head=el('div','tozi-head');head.appendChild(el('span',null,L.t));const x=el('button',null,'×');x.type='button';x.setAttribute('aria-label',L.c);head.appendChild(x);
const log=el('div','tozi-log');log.setAttribute('aria-live','polite');const sug=el('div','tozi-sug');
const form=el('form','tozi-form');const inp=el('input');inp.type='text';inp.maxLength=300;inp.placeholder=L.p;inp.setAttribute('aria-label',L.p);const go=el('button',null,L.s);go.type='submit';form.append(inp,go);
const note=el('div','tozi-note',L.n+' ');const pl=el('a',null,L.d);pl.href=site==='www'?'/'+lang+'/privacy.html':'/datenschutz';note.appendChild(pl);panel.append(head,note,log,sug,form);document.body.append(fab,panel);
let started=false;
function add(cls,text,links){const m=el('div','tozi-msg '+cls,text);(links||[]).forEach(l=>{const a=el('a',null,l[0]);a.href=l[1];m.appendChild(a)});log.appendChild(m);log.scrollTop=log.scrollHeight}
function showSug(list){sug.textContent='';(list||[]).forEach(s=>{const b=el('button',null,s.label);b.type='button';b.onclick=()=>ask(s.label);sug.appendChild(b)})}
async function ask(q){if(q)add('me',q);inp.value='';try{const r=await fetch(api+'/api/tozi/chat',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({q:q||'',lang,page:location.pathname,site}),credentials:'omit'});if(!r.ok)throw 0;const d=await r.json();add('bot',d.answer,d.links);showSug(d.suggestions)}catch{add('bot',L.e)}}
function open(o){panel.hidden=!o;fab.setAttribute('aria-expanded',String(o));if(o){if(!started){started=true;ask('')}inp.focus()}else fab.focus()}
fab.onclick=()=>open(panel.hidden);x.onclick=()=>open(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden)open(false)});
form.onsubmit=e=>{e.preventDefault();const q=inp.value.trim();if(q)ask(q)};
})();
