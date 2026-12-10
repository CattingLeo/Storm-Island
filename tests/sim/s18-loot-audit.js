// Loot pool audit: opens many chests / floor spots per pool with a recording spawn() and compares with the tables.
const RN=['Com','Unc','Rare','Epic','Leg','Exo'];
const realSpawn=spawn;let REC=null;
spawn=function(x,z,it,y){if(REC){REC.push({x,z,it,y});return{x,z,it,g:{position:{y:0}},cd:0}}return realSpawn(x,z,it,y)};
const pct=(a,t)=>(100*a/Math.max(1,t)).toFixed(1);
let problems=[];
function check(cond,msg){if(!cond)problems.push(msg)}
// table sanity
for(const k in LP){const L=LP[k];
 for(const w of L.ws)check(WP[w],k+': weapon '+w+' missing in WP');
 for(const c of L.cw)check(HL[c[0]],k+': heal '+c[0]+' missing');
 for(const u of[...L.fu,...L.cu])check(HL[u[0]]&&HL[u[0]].q,k+': util '+u[0]+' missing');
 for(const t of L.rr){for(let i=1;i<4;i++)check(t[i]>=t[i-1],k+': rarity table not increasing '+t);check(t[3]<=100,k+' rr>100')}
}
for(const w in WP)if(w!='pick')check(AQ[WP[w].a],'weapon '+w+' ammo '+WP[w].a+' has no AQ amount');
const out=[];
for(const key of['br','zb','reload','blitz']){LPK=key;const L=LP[key];
 // 1. standard and rare chests
 for(const gw of[1,2]){const N=gw==1?40000:20000;const rr=[0,0,0,0,0,0],wt={},hl={},ut={},am2={};let mats=0,matN=0,wpn=0,amMatch=0,amMis=0,healN=0,ex=0,first=[0,0,0,0,0,0],items=0,noW=0,noH=0;
  for(let n=0;n<N;n++){REC=[];loot(0,0,0,gw,0);const r=REC;REC=null;items+=r.length;
   const ws=r.filter(o=>o.it.w);if(!ws.length)noW++;const f=ws[0];if(f){first[f.it.r]++;if(f.it.r==5)ex++}
   for(const o of ws){rr[o.it.r]++;wt[o.it.w]=(wt[o.it.w]||0)+1;wpn++}
   // ammo right after first weapon matches it
   if(f){const a=r.find(o=>o.it.a);if(a&&a.it.a==WP[f.it.w].a)amMatch++;else amMis++}
   const hs=r.filter(o=>o.it.c&&!HL[o.it.c].th);if(!hs.length)noH++;for(const o of hs){hl[o.it.c]=(hl[o.it.c]||0)+1;healN++}
   for(const o of r.filter(o=>o.it.c&&HL[o.it.c].th))ut[o.it.c]=(ut[o.it.c]||0)+1;
   for(const o of r.filter(o=>o.it.mt!=null)){mats+=o.it.n;matN++}}
  const t=L.rr[gw],exp=[t[0],t[1]-t[0],t[2]-t[1],t[3]-t[2],100-t[3]];
  out.push(`[${key}] ${gw==1?'chest':'RARE chest'} x${N}: items/chest ${(items/N).toFixed(2)} | first weapon rarity `+RN.map((n,i)=>n+' '+pct(first[i],N)+(i<5?'/'+exp[i].toFixed(1):'')).join(' ')+` | exotic ${pct(ex,N)}% (table ${((gw==2?.685:.369)*(L.ex||1)).toFixed(2)}) | ammo matches gun ${pct(amMatch,amMatch+amMis)}% | no weapon ${noW} no heal ${noH} | mats ${matN?(mats/matN).toFixed(0)+' each in '+pct(matN,N)+'%':'none'}`);
  out.push('   heals '+Object.entries(hl).sort((a,b)=>b[1]-a[1]).map(e=>e[0]+' '+pct(e[1],healN)).join(' ')+' | table '+(()=>{const s=L.cw.reduce((a,c)=>a+c[1],0);return L.cw.map(c=>c[0]+' '+(100*c[1]/s).toFixed(1)).join(' ')})());
  out.push('   utility per chest '+Object.entries(ut).map(e=>e[0]+' '+(e[1]/N).toFixed(2)).join(' ')+' | weapons '+Object.entries(wt).sort((a,b)=>b[1]-a[1]).map(e=>e[0]+' '+pct(e[1],wpn)).join(' '));
 }
 // 2. floor loot
 {const N=40000,cat={w:0,h:0,u:0,m:0,a:0},rr=[0,0,0,0,0,0];let ammoWith=0;for(let n=0;n<N;n++){REC=[];loot(0,0,1,0,0);const r=REC;REC=null;const it=r[0].it;if(it.w){cat.w++;rr[it.r]++;if(r[1]&&r[1].it.a==WP[it.w].a)ammoWith++}else if(it.c)HL[it.c].th?cat.u++:cat.h++;else if(it.mt!=null)cat.m++;else cat.a++}
  const t=L.rr[0],exp=[t[0],t[1]-t[0],t[2]-t[1],t[3]-t[2],100-t[3]];
  out.push(`   floor x${N}: weapon ${pct(cat.w,N)} heal ${pct(cat.h,N)} utility ${pct(cat.u,N)} mats ${pct(cat.m,N)} ammo ${pct(cat.a,N)} | floor weapon rarity `+RN.slice(0,5).map((n,i)=>n+' '+pct(rr[i],cat.w)+'/'+exp[i].toFixed(1)).join(' ')+` | floor gun has its ammo ${pct(ammoWith,cat.w)}%`);
  if(L.nm)check(cat.m==0,key+': floor mats in no-mats pool')}
}
console.log(out.join('\n'));
// 3. pool selection per mode
const keys=[];for(const m of Object.keys(MODES)){for(const zb of[0,1]){SET.mode=m;SET.zb=zb;keys.push(m+(zb?'+ZB':'')+'->'+poolKeyFor(m,zb))}}console.log('pool per mode:',keys.join(' '));
for(const m of Object.keys(MODES)){MD=mdFor(m);for(const zb of[0,1]){SET.zb=zb;const k=poolKey(),k2=poolKeyFor(m,zb);check(k==k2,'poolKey mismatch '+m+' zb'+zb+' '+k+' vs '+k2)}}SET.zb=0;
// 4. every item type spawns a real mesh and can be picked up by player and bots
REC=null;LPK='blitz';const kinds=[];for(const w in WP)if(w!='pick')for(let r=0;r<(w=='ex'?1:5);r++)kinds.push({w,r:w=='ex'?5:r,mag:WP[w].mag});for(const c in HL)kinds.push({c,n:HL[c].q});for(let m=0;m<3;m++)kinds.push({mt:m,n:30});for(const a in AQ)kinds.push({a,n:AQ[a]});
let spawnErr=0,pickErr=0;for(const it of kinds){try{const p=realSpawn(P.x,P.z,Object.assign({},it),P.y);iv=[{w:'pick'},null,null,null,null,null];sel=0;am={l:0,m:0,s:0,h:0,r:0};mats=[0,0,0];const r=pick(p);if(!r)pickErr++;const b=bots[0];b.wp=null;b.ar=0;const p2=realSpawn(b.x,b.z,Object.assign({},it),b.y);botPick(b,p2)}catch(e){spawnErr++;console.log('ITEM ERR',JSON.stringify(it),e.message)}}
console.log('item kinds',kinds.length,'spawn/pick errors',spawnErr,'player could not pick',pickErr);
// 5. Zero Build start kit
LPK='zb';iv=[{w:'pick'},null,null,null,null,null];am={l:0,m:0,s:0,h:0,r:0};startKit();console.log('ZB start kit:',iv.map(q=>q?(q.w?q.w+'/'+q.r:q.c+' x'+q.n):'-').join(' '),'ammo',JSON.stringify(am));
// 6. lootInfo text percentages
for(const k of['solo','blitz','reload']){SET.mode=k;SET.zb=0;const h=lootInfo();console.log('lootInfo',k,h.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').slice(0,260))}
// 7. a real match: how many chests, rare share, floor loot count, items in water or inside solid boxes
for(const m of['solo','blitz','reload']){MD=mdFor(m);SET.mode=m;init();const L=LP[LPK];const inW=pk.filter(p=>th(p.x,p.z)<-1.25).length;let inBox=0;for(const p of pk){const y=p.g.position.y;for(const o of cellO(p.x,p.z)){if(Math.abs(p.x-o.x)<o.hx-.05&&Math.abs(p.z-o.z)<o.hz-.05&&y+.3>o.y0&&y+.3<o.y1){inBox++;break}}}
 let chIn=0;for(const c of cs){const y=c.g.position.y;for(const o of cellO(c.x,c.z)){if(Math.abs(c.x-o.x)<o.hx+.5&&Math.abs(c.z-o.z)<o.hz+.3&&y+.4>o.y0&&y+.4<o.y1){chIn++;break}}}
 const inZone=cs.filter(c=>Math.hypot(c.x-SC[0].x,c.z-SC[0].z)<SC[0].r).length;
 console.log(`match ${m}: pool ${LPK} chests ${cs.length} (rare ${cs.filter(c=>c.rare).length}) in first circle ${inZone} | floor items ${pk.length} in lakes ${inW} inside solid objects ${inBox} | chests inside objects ${chIn}`)}
console.log(problems.length?'PROBLEMS:\n'+problems.join('\n'):'table checks: no problems');
