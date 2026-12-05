// node render.js DIR -> A5 PDFs with real text, tags and bookmarks. Page numbers come from CSS @page margin boxes.
const {chromium}=require('playwright');const path=require('path');const {execFileSync}=require('child_process');
const dir=path.resolve(process.argv[2]||'.');
const J={id:'imr-buku-saku-pendamping-lapangan.pdf',en:'imr-field-staff-handbook.pdf'};
const T={id:'Buku saku pendamping lapangan: membantu pekerja migran dan keluarganya dengan basis data IMR',en:'Field staff handbook: helping migrant workers and their families with the IMR databases'};
(async()=>{const b=await chromium.launch();
for(const [l,f] of Object.entries(J)){const pg=await b.newPage();
await pg.goto('file://'+dir+'/print-'+l+'.html',{waitUntil:'networkidle'});await pg.evaluate(()=>document.fonts.ready);
await pg.pdf({path:path.join(dir,f),format:'A5',printBackground:true,preferCSSPageSize:true,outline:true,tagged:true});
execFileSync('python3',[path.join(__dirname,'fix_outline.py'),path.join(dir,f),T[l]],{stdio:'inherit'});console.log('wrote',f);await pg.close();}
await b.close();})();
