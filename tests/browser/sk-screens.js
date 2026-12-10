const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});const pg=await b.newPage({viewport:{width:1180,height:820},deviceScaleFactor:1});
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error'||m.type()=='warning')errs.push(m.type()+' '+m.text())});
await pg.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('/tmp/claude-0/s/028643980534/scratchpad/p/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await pg.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file:///home/user/storm-island-project/game/storm-island.html');
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});await pg.waitForTimeout(800);
await pg.mouse.click(600,500);await pg.waitForTimeout(1500);
console.log('music state',await pg.evaluate(()=>JSON.stringify({on:MU.on,ac:AC2&&AC2.state,st:MU.st,lobby:LOBBY})));
await pg.evaluate(()=>{SET.xp=6200;SET.skin=18;applySkin();lobbyUI();menu('play')});await pg.waitForTimeout(500);await pg.screenshot({path:D+'k1-lobby.png'});
await pg.evaluate(()=>menu('locker'));await pg.waitForTimeout(400);await pg.screenshot({path:D+'k2-locker.png'});
await pg.evaluate(()=>{SET.mode='squads';SET.skin=22;applySkin();menu('play')});await pg.waitForTimeout(600);await pg.screenshot({path:D+'k3-squads.png'});
// lineup of all new outfits
await pg.evaluate(()=>{document.getElementById('start').style.display='none';P.g.visible=false;STGM.visible=false;LBM.forEach(g=>g.visible=false);window.LU=[];for(let i=9;i<25;i++){const s=SK[i],g=mk(s.b);dress(g,s,s.b);if(s.h)addHat(g,s.h,s.h==2?0xffd23f:s.h==6?0x222222:s.b);const k=i-9,r=k>>3,c=k%8;g.position.set(STG.x+(c-3.5)*1.25,STG.y-r*2.6,STG.z);g.rotation.y=.35;LU.push(g)}
window.lobbyCam=function(){C.fov=40;C.updateProjectionMatrix();C.position.set(STG.x,STG.y+(window.ROW?-1.6:1.0),STG.z+(window.FAR?14:7.5));C.lookAt(STG.x,STG.y+(window.ROW?-1.6:1.0),STG.z);SKY.position.copy(C.position)}});
await pg.evaluate(()=>{window.FAR=1;window.ROW=1});await pg.waitForTimeout(500);await pg.screenshot({path:D+'k4-lineup.png'});
await pg.evaluate(()=>{window.FAR=0;window.ROW=0;LU.forEach(g=>g.position.x=(g.position.x-STG.x)*1+STG.x)});await pg.waitForTimeout(300);await pg.screenshot({path:D+'k5-row1.png'});
await pg.evaluate(()=>{LU.forEach(g=>g.position.y+=2.6)});await pg.waitForTimeout(300);await pg.screenshot({path:D+'k6-row2.png'});
await pg.evaluate(()=>{LU.forEach(g=>g.rotation.y=Math.PI+.4)});await pg.waitForTimeout(300);await pg.screenshot({path:D+'k7-row2-back.png'});
// offline render of the music to check loudness
const lv=await pg.evaluate(async()=>{const sr=22050,len=36,oc=new OfflineAudioContext(1,sr*len,sr),keep={AC2,g:MU.g,dl:MU.dl,nb:MU.nb};AC2=oc;MU.g=null;muInit();MU.g.gain.value=.45;const sp=15/112;for(let n=0;n*sp<len-1;n++)muStep(n,.05+n*sp);const buf=await oc.startRendering(),d=buf.getChannelData(0);const out=[];for(let s=0;s<len;s+=4){let pk=0,rm=0;for(let i=s*sr;i<(s+4)*sr;i++){const v=Math.abs(d[i]);if(v>pk)pk=v;rm+=v*v}out.push(s+'s pk '+pk.toFixed(2)+' rms '+Math.sqrt(rm/(4*sr)).toFixed(3))}AC2=keep.AC2;MU.g=keep.g;MU.dl=keep.dl;MU.nb=keep.nb;
// also save a wav preview
const n=d.length,ab=new ArrayBuffer(44+n*2),dv=new DataView(ab),w=(o,s)=>{for(let i=0;i<s.length;i++)dv.setUint8(o+i,s.charCodeAt(i))};w(0,'RIFF');dv.setUint32(4,36+n*2,true);w(8,'WAVE');w(12,'fmt ');dv.setUint32(16,16,true);dv.setUint16(20,1,true);dv.setUint16(22,1,true);dv.setUint32(24,sr,true);dv.setUint32(28,sr*2,true);dv.setUint16(32,2,true);dv.setUint16(34,16,true);w(36,'data');dv.setUint32(40,n*2,true);for(let i=0;i<n;i++)dv.setInt16(44+i*2,Math.max(-1,Math.min(1,d[i]))*32767,true);let bin='';const u8=new Uint8Array(ab);for(let i=0;i<u8.length;i+=8192)bin+=String.fromCharCode.apply(null,u8.subarray(i,i+8192));window.WAV=btoa(bin);return out});
console.log(lv.join('\n'));const wav=await pg.evaluate(()=>WAV);fs.writeFileSync(D+'lobby-music-preview.wav',Buffer.from(wav,'base64'));
console.log(errs.slice(0,15).join('\n'));await b.close()})();
