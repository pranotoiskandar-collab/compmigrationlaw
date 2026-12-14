// Ask IMR coverage test (5 Dec 2026). Run from the repository root after
// python3 build/growth-pages/build_ask_index.py, with the site served at :8765
// (cd site && python3 -m http.server 8765), then: node tools/checks/ask_imr_coverage.js
// It asks about every country, and every topic that country has records on, in English and
// Indonesian, and lists any question that does not find the country, the topic and a record.
// Coverage test: for every country and every topic that has records tagged with it,
// ask "<topic words> in <country>" (EN and ID) and check the answer finds that country,
// that topic, and at least one record.
const {chromium}=require('playwright');const fs=require('fs');
const TOP_EN={wage:'my salary is not paid',hours:'no day off',passport:'employer keeps my passport',fees:'agency fees and debt',employer:'can I change employer',violence:'my employer beats me',trafficking:'forced labour',status:'I was arrested by immigration',union:'can I join a union',health:'I had an accident at work',complain:'where can I complain',family:'can my family come',housing:'my housing is bad',domestic:'I am a domestic worker',farm:'I work on a plantation',fishing:'I work on a fishing boat','return':'I want to go home',equality:'discrimination against migrants',coverage:'does labour law cover me',asylum:'I am a refugee seeking asylum',citizen:'my child has no birth certificate',criminal:'I am accused of a crime',disability:'I became disabled at work',death:'a migrant worker died, how to bring the body home'};
const TOP_ID={wage:'gaji saya tidak dibayar',hours:'tidak ada hari libur',passport:'paspor saya ditahan',fees:'biaya agen dan utang',employer:'bolehkah saya pindah majikan',violence:'majikan memukul saya',trafficking:'kerja paksa',status:'saya ditangkap imigrasi',union:'bolehkah ikut serikat pekerja',health:'saya kecelakaan kerja',complain:'di mana saya bisa mengadu',family:'bisakah keluarga ikut',housing:'tempat tinggal saya buruk',domestic:'saya pekerja rumah tangga',farm:'saya kerja di perkebunan sawit',fishing:'saya kerja di kapal ikan','return':'saya ingin pulang',equality:'diskriminasi terhadap pekerja migran',coverage:'apakah hukum ketenagakerjaan melindungi saya',asylum:'saya pengungsi mencari suaka',citizen:'anak saya tidak punya akta kelahiran',criminal:'saya dituduh melakukan tindak pidana',disability:'saya cacat karena kerja',death:'pekerja migran meninggal, bagaimana memulangkan jenazah'};
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('http://localhost:8765/legal-clinic/');await p.waitForSelector('#ai-q');
const idx=JSON.parse(fs.readFileSync('site/legal-clinic/ask/ask-index.json'));
const fails=[];let n=0;
for(const [c,co] of Object.entries(idx.countries)){
  const data=JSON.parse(fs.readFileSync('site/legal-clinic/ask/c/'+c+'.json'));
  const tags={};for(const k of ['rules','laws','decisions','impl','dev'])for(const r of data[k]||[])for(const t of r.t||[])tags[t]=(tags[t]||0)+1;
  for(const [L,TOP,name] of [['en',TOP_EN,co.en],['id',TOP_ID,co.id]]){
    // country alone
    const qs=[[null,name]].concat(Object.keys(tags).filter(t=>TOP[t]).map(t=>[t,TOP[t]+(L==='en'?' in ':' di ')+name]));
    for(const [t,q] of qs){n++;
      const r=await p.evaluate(async ({q})=>{const b=document.getElementById('ask-imr');const out=b.querySelector('.ai-out');out.innerHTML='';
        document.getElementById('ai-q').value=q;b.querySelector('form').requestSubmit();
        for(let i=0;i<100;i++){await new Promise(r=>setTimeout(r,20));if(out.querySelector('.ai-q,.ai-wait:not(:empty)')&&!/Looking|Sedang/.test(out.innerText))break;}
        const head=out.querySelector('.ai-q');const hs=[...out.querySelectorAll('h4')].map(h=>h.innerText);
        return {head:head?head.innerText:'',hs,none:!!out.querySelector('.ai-none:not(.ai-urgent)')};},{q});
      const want=L==='en'?co.en:co.id;
      const okC=r.head.includes(co.en)||r.head.includes(co.id);const TN={wage:'Wages',hours:'Hours',passport:'Passport',fees:'Recruitment',employer:'Changing',violence:'Violence',trafficking:'Trafficking',status:'Visa',union:'Unions',health:'Injury',complain:'Complaints',family:'Family',housing:'Housing',domestic:'Domestic',farm:'Farm',fishing:'Fishing',return:'Going home',equality:'Equal',coverage:'Coverage',asylum:'Refugees',citizen:'Citizenship',criminal:'Criminal',disability:'Disability',death:'Death abroad'};const okT=t===null||r.head.includes(TN[t]);
      const recs=r.hs.filter(h=>/What the law|Laws|Court|How treaties|Recent|Apa kata|Undang|Putusan|Bagaimana|Perubahan/.test(h));
      const okR=t===null||(recs.length>0&&!r.none);
      if(!okC||!okR||!okT)fails.push({c,L,t,q,head:r.head.slice(0,80),hs:r.hs.join('/').slice(0,120)});
    }}}
console.log('asked',n,'failed',fails.length);fs.writeFileSync('/tmp/t/fails.json',JSON.stringify(fails,null,1));
const byKind={};for(const f of fails){const k=f.L+':'+(f.t||'country');byKind[k]=(byKind[k]||0)+1;}console.log(byKind);
console.log(fails.slice(0,40).map(f=>f.q+' => '+f.head+' || '+f.hs).join('\n'));
await b.close();})();
