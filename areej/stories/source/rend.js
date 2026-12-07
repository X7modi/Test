const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/motion.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const N=330,SUB=4;let i=0;
for(let f=0;f<N;f++)for(let s=0;s<SUB;s++){await p.evaluate(t=>renderFrame(t),f+s*0.5/SUB);
 await p.screenshot({path:`frames/${String(i++).padStart(5,'0')}.jpg`,type:'jpeg',quality:94});}
await b.close();})();
