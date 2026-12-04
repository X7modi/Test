const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;i<=8;i++){await pg.goto('file://'+__dirname+'/s'+i+'.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);await pg.screenshot({path:__dirname+'/../story-0'+i+'.png'});}
await b.close()})();
