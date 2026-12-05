// Runs the varied Ask IMR question list (tools/checks/ask_imr_questions.txt) and prints, for each
// question, the country/topic understood and the sections shown. Serve site/ at :8765 first.
// Usage: node tools/checks/ask_imr_questions.js tools/checks/ask_imr_questions.txt
const {chromium}=require('playwright');const fs=require('fs');
const qs=fs.readFileSync(process.argv[2],'utf8').split('\n').map(s=>s.trim()).filter(s=>s&&s!=='EOF'&&!s.startsWith('#'));
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/legal-clinic/');await p.waitForSelector('#ai-q');
for(const q of qs){const r=await p.evaluate(async ({q})=>{const b=document.getElementById('ask-imr');const out=b.querySelector('.ai-out');out.innerHTML='';
 document.getElementById('ai-q').value=q;b.querySelector('form').requestSubmit();
 for(let i=0;i<150;i++){await new Promise(r=>setTimeout(r,20));if(out.innerText&&!/Looking|Sedang/.test(out.innerText))break;}
 const head=((out.querySelector('.ai-q')||{}).innerText||'').replace(/\n/g,' ');const note=(out.querySelector('.ai-none')||{}).innerText||'';
 const hs=[...out.querySelectorAll('h4')].map(h=>h.innerText.replace(/\n/g,' '));
 const first=(out.querySelector('.ai-list .ai-t, .ai-tr li')||{}).innerText||'';
 return head.slice(0,70)+(note?' [NOTE:'+note.slice(0,30)+']':'')+' || '+hs.slice(0,5).join('/')+' || '+first.slice(0,90).replace(/\n/g,' ');},{q});
 console.log('Q: '+q+'\n   '+r);}
console.log('ERR',errs);await b.close();})();
