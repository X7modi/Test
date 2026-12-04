const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=9;i++){await pg.goto('file://'+__dirname+'/p'+i+'.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);await pg.screenshot({path:__dirname+'/out/'+i+'.png'});}
await b.close()})();
