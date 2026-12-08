const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:1370}});
for(const k of ['dsk','cisos']){await p.goto(`file:///home/user/dashboard-instagram/facetas/facetas_${k}.html`);await p.waitForTimeout(2500);await p.evaluate(()=>document.fonts.ready);
await p.locator('#s').screenshot({path:`/home/user/dashboard-instagram/facetas/facetas_${k}.png`});}
await b.close()})();
