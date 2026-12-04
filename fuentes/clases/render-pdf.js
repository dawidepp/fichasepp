const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const src=process.argv[2]||'clase1-alumno-fuente.html', out=process.argv[3]||'out.pdf';
await p.goto('file://'+__dirname+'/'+src);
await p.pdf({path:__dirname+'/'+out,format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="font-family:DejaVu Sans,Arial;font-size:7pt;color:#8a8f98;width:100%;padding:0 15mm;display:flex;justify-content:space-between"><span>'+(process.argv[4]||'Español para polacos · Clase 1 · Mi primer día en España')+'</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'});
await b.close();})();
