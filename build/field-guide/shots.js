const {chromium}=require('playwright');
const L=process.argv[2];
const T={id:{lh:'Tampilkan yang terdekat',cd:'Pilih situasi yang paling mirip',tc:'Pemeriksaan rahasia',rc:'Ke mana anda akan pergi?',app:'Simpan untuk dipakai tanpa sinyal',cl:'Anda sekarang berada di tahap mana?',pl:'Dalam bahasa sederhana',laws:'Hukum dalam bahasa sederhana'},
en:{lh:'Show the nearest',cd:'Pick the situation closest',tc:'A private check',rc:'Where are you going?',app:'Save for use without signal',cl:'Where are you now?',pl:'In plain language',laws:'Laws in plain words'}}[L];
const jobs=[['lang','/',null,230],['lh','/legal-help/','lh',620],['cd','/court-decisions/','cd',620],['tc','/legal-clinic/trafficking-check/','tc',620],['rc','/rights-checklist/','rc',620],['app','/app/','app',560],['cl','/legal-clinic/','cl',620],['pl','/southeast-asia/','pl',560],['laws','/laws/','laws',620]];
(async()=>{const b=await chromium.launch();
for(const [n,p,k,h] of jobs){const pg=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
await pg.goto('http://localhost:8765'+p+'?lang='+L,{waitUntil:'networkidle'}).catch(()=>{});await pg.waitForTimeout(1500);
let y=0;if(k){y=await pg.evaluate(t=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.textContent.trim().startsWith(t)||n.textContent.includes(t)){const r=n.parentElement.getBoundingClientRect();if(r.height>0)return r.top+window.scrollY-(t.startsWith('Pemeriksaan')||t.startsWith('A private')?150:60);}}return -1},T[k]);}
if(y<0){console.log('miss',n);y=0}
// open plain box if closed
await pg.evaluate(()=>document.querySelectorAll('details').forEach(d=>{if(/plain|sederhana/i.test(d.innerText.slice(0,40)))d.open=true}));
await pg.screenshot({path:`shots/${L}-${n}.png`,clip:{x:0,y,width:390,height:h},fullPage:true});await pg.close();}
await b.close();})();
