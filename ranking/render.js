const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/ranking.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const n=await p.locator('.s').count();
for(let i=0;i<n;i++){await p.locator('.s').nth(i).screenshot({path:`slide${i+1}.png`});}
await b.close();console.log(n)})();
