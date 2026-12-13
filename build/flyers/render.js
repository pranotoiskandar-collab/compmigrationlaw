const { chromium } = require('playwright');
const path=require('path');
(async()=>{const b=await chromium.launch();
for (const f of process.argv.slice(2)){
 const slides=f.startsWith('slides');
 const p=await b.newPage({viewport:slides?{width:1280,height:720}:{width:794,height:1123}});
 await p.goto('file://'+path.resolve(__dirname,'out',f+'.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:path.resolve(__dirname,'out',f+'.pdf'),preferCSSPageSize:true,printBackground:true});
 // overflow check
 const ov=await p.evaluate(()=>[...document.querySelectorAll('.page,.s')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.height)m=Math.max(m,q.bottom-r.top)});return i+1+':'+Math.round(m)+'/'+Math.round(r.height)}));
 console.log(f,ov.join(' '));
 await p.close();}
await b.close();})();
