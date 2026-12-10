const {chromium}=require('playwright');const fs=require('fs');const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
(async()=>{const b=await chromium.launch();const p2=await b.newPage({viewport:{width:1296,height:300},deviceScaleFactor:1});
const imgs=['1-still','2-walk','3-sprint','4-jump'],lab=['Standing still','Walking','Sprinting','Jumping'];
await p2.setContent('<body style="margin:0;background:#1b1340;font:20px sans-serif;color:#fff;display:grid;grid-template-columns:repeat(4,300px);gap:16px;padding:16px">'+imgs.map((n,i)=>`<div><img src="data:image/png;base64,${fs.readFileSync(D+'X-'+n+'.png').toString('base64')}" style="width:300px;height:220px;display:block;border-radius:8px"><div style="padding:6px 2px">${lab[i]}</div></div>`).join('')+'</body>');
await p2.waitForTimeout(300);await p2.screenshot({path:D+'X-crosshair-states.png',fullPage:true});await b.close()})();
