const {chromium}=require('playwright');
(async()=>{const tema=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:2000}});
await p.goto(`file:///home/user/dashboard-instagram/retrospectiva/retro_${tema}.html`);await p.waitForTimeout(3000);
await p.evaluate(()=>document.fonts.ready);
const fs=require('fs');fs.mkdirSync(`/home/user/dashboard-instagram/retrospectiva/out_${tema}`,{recursive:true});
for(let i=1;i<=9;i++){await p.locator('#s'+i).screenshot({path:`/home/user/dashboard-instagram/retrospectiva/out_${tema}/slide${i}.png`});}
await b.close()})();
