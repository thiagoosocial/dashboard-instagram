const {chromium}=require('playwright');
(async()=>{const tema=process.argv[2];const feed=process.argv[3]==='feed';const pf=feed?'feed_':'';const sh=feed?1350:1920;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:sh+80}});
await p.goto(`file:///home/user/dashboard-instagram/retrospectiva/retro_${pf}${tema}.html`);await p.waitForTimeout(3000);
await p.evaluate(()=>document.fonts.ready);
const fs=require('fs');fs.mkdirSync(`/home/user/dashboard-instagram/retrospectiva/out_${pf}${tema}`,{recursive:true});
for(let i=1;i<=9;i++){await p.locator('#s'+i).screenshot({path:`/home/user/dashboard-instagram/retrospectiva/out_${pf}${tema}/slide${i}.png`});}
await b.close()})();
