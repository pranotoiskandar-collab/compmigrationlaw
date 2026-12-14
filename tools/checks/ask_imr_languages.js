// Ask IMR language test (8 Dec 2026). Serve site/ at :8765 (cd site && python3 -m http.server 8765), then
// node tools/checks/ask_imr_languages.js tools/checks/ask_imr_languages.txt
// Each line of the list names the country and topic Ask IMR should understand, and whether the urgent
// hotline box must show. Exits 1 if any question is misread.
const {chromium}=require('playwright');const fs=require('fs');
const TN={wage:'Wages',hours:'Hours',passport:'Passport',fees:'Recruitment',employer:'Changing',violence:'Violence',trafficking:'Trafficking',status:'Visa',union:'Unions',health:'Injury',complain:'Complaints',family:'Family',housing:'Housing',domestic:'Domestic',farm:'Farm',fishing:'Fishing',return:'Going home',equality:'Equal',coverage:'Coverage'};
const rows=fs.readFileSync(process.argv[2],'utf8').split('\n').filter(s=>s.trim()&&!s.startsWith('#')).map(s=>{const p=s.split('|');return {L:p[0],c:p[1],t:p[2],u:p[3]==='U',q:p.slice(4).join('|')};});
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/legal-clinic/');await p.waitForSelector('#ai-q');
const idx=JSON.parse(fs.readFileSync('site/legal-clinic/ask/ask-index.json'));
let bad=0;const byL={};
for(const r of rows){
  const res=await p.evaluate(async ({q})=>{const b=document.getElementById('ask-imr');const out=b.querySelector('.ai-out');out.innerHTML='';delete out.dataset.c;delete out.dataset.topic;
    document.getElementById('ai-q').value=q;b.querySelector('form').requestSubmit();
    for(let i=0;i<150;i++){await new Promise(r=>setTimeout(r,20));if(out.innerText&&!/Looking|Sedang/.test(out.innerText)&&out.querySelector('.ai-q,.ai-none'))break;}
    return {c:out.dataset.c||'',topic:out.dataset.topic||'',head:((out.querySelector('.ai-q')||{}).innerText||'').replace(/\n/g,' '),urgent:!!out.querySelector('.ai-urgent'),said:((out.querySelector('.ai-said')||{}).innerText||''),sl:((out.querySelector('.ai-said')||{getAttribute:()=>''}).getAttribute('lang')||'')};},{q:r.q});
  const co=idx.countries[r.c]||{en:r.c,id:r.c};
  const okC=res.c===r.c&&!!res.head;
  const okT=r.t==='-'||res.topic===r.t;
  const okU=!r.u||res.urgent;
  // CHECKLANG=1 also requires the note to be in the question's language.
  const okL=!process.env.CHECKLANG||res.sl===r.L||(!res.sl&&!/^Your question is about/.test(res.head));
  // CHECKFRAME=1 requires the answer frame in the question's language (not the English one).
  const okF=!process.env.CHECKFRAME||!/^Your question is about/.test(res.head);
  const ok=okC&&okT&&okU&&okL&&okF;byL[r.L]=byL[r.L]||[0,0];byL[r.L][ok?0:1]++;
  if(!ok){bad++;console.log('FAIL ['+r.L+'] '+r.q+'\n     want '+r.c+'/'+r.t+(r.u?'/urgent':'')+' got: '+res.c+'/'+res.topic+' '+res.head.slice(0,90)+(res.urgent?' [urgent]':'')+(okL?'':' [lang '+res.sl+']')+(okF?'':' [English frame]'));}
}
console.log('\n'+rows.length+' questions, '+bad+' misread');console.log(Object.entries(byL).map(([k,v])=>k+' '+v[0]+'/'+(v[0]+v[1])).join('  '));
if(errs.length)console.log('ERR',errs);await b.close();process.exit(bad?1:0);})();
