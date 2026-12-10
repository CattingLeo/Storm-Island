globalThis.setInterval=()=>1;globalThis.clearInterval=()=>{};
const og=document.getElementById,E={};document.getElementById=id=>E[id]||(E[id]=og(id));
MD=MODES.solo;init();
console.log('skins',SK.length);
let bad=0,out=[];SK.forEach((s,i)=>{try{dress(P.g,s,s.b);const n=P.g.userData.xt.children.length+P.g.userData.xl.length;out.push(i+':'+s.n+'('+n+')')}catch(e){bad++;console.log('\nDRESS ERR',i,s.n,e.message)}});console.log(out.join(' '));console.log('dress errors',bad);
// re-dress should not pile up extras
dress(P.g,SK[18],SK[18].b);const c1=P.g.children.length;dress(P.g,SK[18],SK[18].b);dress(P.g,SK[14],SK[14].b);dress(P.g,SK[18],SK[18].b);console.log('children stable',c1===P.g.children.length,'limb extras',P.g.children[2].children.length);
SET.skin=24;applySkin();SET.skin=0;applySkin();console.log('applySkin ok, limb children back to',P.g.children[2].children.length);
SET.xp=0;SET.stats.w=0;SET.tok=0;console.log('owned at lv1',SK.filter((s,i)=>own('skin',i)).length);
SET.xp=5500;console.log('owned at lv',lvl(),SK.filter((s,i)=>own('skin',i)).length);
SET.stats.w=1;console.log('owned with 1 win',SK.filter((s,i)=>own('skin',i)).length,'storm king',own('skin',23),'golden',own('skin',24));
lockerUI();const h=$('mp').innerHTML;console.log('locker has swatch',h.includes('class="sw"'),'lock label',/Level 8/.test(h),h.match(/Outfits[^<]*/)[0]);
lobbyUI();console.log('next unlock text:',$('lvx').textContent,'| music btn:',$('mtg').innerHTML);
// bots
const dressed=bots.filter(b=>b.g.userData.xt).length;console.log('bots dressed',dressed,'of',bots.length);
// end-of-match unlock message
SET.xp=900;SET.stats.w=0;kills=2;end(0);console.log('end text:',$('es').textContent);
// teams
SET.mode='squads';MD=MODES.squads;init();console.log('squad mates marked',bots.filter(b=>b.team&&b.g.userData.tm).length);
for(let f=0;f<600;f++)upd(1/60);console.log('far extras hidden',bots.filter(b=>b.g.userData.xt&&!b.g.userData.xt.visible).length,'shown',bots.filter(b=>b.g.userData.xt&&b.g.userData.xt.visible).length);
// music with a fake AudioContext
let osc=0,nodes=0;class AP{constructor(v){this.value=v||0}setValueAtTime(){}linearRampToValueAtTime(){}exponentialRampToValueAtTime(){}setTargetAtTime(){}cancelScheduledValues(){}}
class FN{constructor(){nodes++;this.gain=new AP(1);this.frequency=new AP(440);this.detune=new AP();this.Q=new AP();this.threshold=new AP();this.ratio=new AP();this.delayTime=new AP()}connect(){}start(){}stop(){}}
AC2={currentTime:0,state:'running',sampleRate:44100,destination:{},createGain:()=>new FN,createOscillator:()=>(osc++,new FN),createBiquadFilter:()=>new FN,createDelay:()=>new FN,createDynamicsCompressor:()=>new FN,createBufferSource:()=>new FN,createBuffer:(c,l)=>({getChannelData:()=>new Float32Array(l)}),resume(){},suspend(){}};
LOBBY=1;SET.snd=1;SET.mus=1;musSync();console.log('music on',MU.on);
let errs=0;for(let k=0;k<512;k++){AC2.currentTime+=15/112;try{muTick()}catch(e){errs++}}console.log('steps',MU.st,'errors',errs,'osc per second',(osc/(512*15/112)).toFixed(1),'nodes/s',(nodes/(512*15/112)).toFixed(1));
let e2=0;for(let n=0;n<512;n++){try{muStep(n,0)}catch(e){e2++;if(e2<3)console.log('STEPERR',n,e.message)}}console.log('direct step errors',e2);
SET.mv=20;applySet();console.log('vol',MU.vol.toFixed(2));LOBBY=0;musSync();console.log('music off when match starts',MU.on);SET.mus=0;LOBBY=1;musSync();console.log('music setting off respected',MU.on);
