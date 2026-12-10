// Biomes, moving chests, world repair, item placement.
const BN=['meadow','snow','desert','autumn','swamp'];
// 1. biome of landmarks and towns
const per={};for(const l of LOC){const b=BN[bioAt(l.x,l.z)];(per[b]=per[b]||[]).push(l.n)}
for(const b of BN)console.log('biome',b.padEnd(7),(per[b]||[]).length,'places:',(per[b]||[]).join(', '));
const names=LOC.map(l=>l.n);console.log('duplicate place names:',names.filter((n,i)=>names.indexOf(n)!=i).join(',')||'none');
// 2. area share of each biome over the island
{const c=[0,0,0,0,0];let n=0;for(let x=-600;x<=600;x+=10)for(let z=-600;z<=600;z+=10){c[bioAt(x,z)]++;n++}console.log('area %',BN.map((b,i)=>b+' '+(100*c[i]/n).toFixed(0)).join(' '))}
// 3. trees by biome and kind
{const k={};for(const t of trees){const b=BN[bioAt(t[0],t[1])],m=t[4]?(t.cp?'pine+snow':t[3].geometry.attributes.position.count>300?'oak':'pine'):'cactus';k[b+' '+m]=(k[b+' '+m]||0)+1}console.log('trees',trees.length,JSON.stringify(k))}
console.log('frozen lakes',FZ.length,'| marsh ponds',HI.filter(h=>h.sw).length,'| all water',HI.filter(h=>h[3]<0).length,'| desert mesas',ob.filter(o=>o.col==0xd9844e).length,'| biome labels',BLAB.map(b=>b.n+'@'+b.x+','+b.z).join(' '));
for(const f of FZ){const y=gh(f[0],f[1],0),y2=th(f[0],f[1]);console.log('ice at',f[0].toFixed(0),f[1].toFixed(0),'stand height',y.toFixed(2),'lake bed',y2.toFixed(2))}
// house colours per biome
{const c={};for(const h of HS){if(h[2]!=null)continue;const b=BN[bioAt(h[0],h[1])];const roof=BX.find(q=>Math.abs(q[0]-h[0])<.01&&Math.abs(q[2]-h[1])<.01&&q[3]==11);c[b]=(c[b]||new Set());if(roof)c[b].add(roof[6].toString(16))}console.log('house roof colours',Object.entries(c).map(e=>e[0]+':'+[...e[1]].join('/')).join(' '))}
// 4. chests move between matches
MD=mdFor('solo');SET.mode='solo';const runs=[];for(let r=0;r<3;r++){init();runs.push(cs.map(c=>[c.x,c.z,c.g.position.y]))}
const key=p=>p[0].toFixed(1)+','+p[1].toFixed(1)+','+p[2].toFixed(1);const A=new Set(runs[0].map(key));let same=0;for(const p of runs[1])if(A.has(key(p)))same++;
console.log('chests per match',runs.map(r=>r.length).join(' '),'| same exact spot in match 1 and 2:',same,'of',runs[1].length,'('+(100*same/runs[1].length).toFixed(0)+'%)');
console.log('chest groups',CALT.length,'with 2+ places',CALT.filter(g=>g.length>1).length,'avg places',(CALT.reduce((a,g)=>a+g.length,0)/CALT.length).toFixed(2),'floor loot spots',FLS.length);
// 5. placement quality this match: chests on a floor and not in objects; items not floating, not in water, not in objects
const inObj=(x,z,y,mx,mz,h)=>{for(const o of cellO(x,z))if(!o.dead&&o.y1>y+.1&&o.y0<y+h&&Math.abs(x-o.x)<o.hx+mx&&Math.abs(z-o.z)<o.hz+mz)return o;return null};
let cf=0,ci=0;for(const c of cs){const y=c.g.position.y;if(Math.abs(gh(c.x,c.z,y+.5)-y)>.15)cf++;if(inObj(c.x,c.z,y,.6,.35,1.2))ci++}
let ff=0,fw=0,fi=0;for(const p of pk){const y=p.g.position.y;if(Math.abs(gh(p.x,p.z,y+.6)-y)>.4)ff++;if(y<-1.1&&th(p.x,p.z)<-1.2)fw++;if(inObj(p.x,p.z,y,0,0,.8))fi++}
console.log('chests',cs.length,'not on a floor',cf,'cut into objects',ci,'| floor items',pk.length,'floating',ff,'in water',fw,'inside objects',fi);
// items that come out of chests
{let tot=0,fl=0,io=0;for(const c of cs.slice(0,200)){const n0=pk.length;openCh(c);for(let k=n0;k<pk.length;k++){const p=pk[k],y=p.g.position.y;tot++;if(Math.abs(gh(p.x,p.z,y+.6)-y)>.4)fl++;if(inObj(p.x,p.z,y,0,0,.8))io++}}console.log('items from 200 chests',tot,'floating',fl,'inside objects',io)}
// indoor share of floor loot
{init();let ind=0;for(const p of pk){const y=p.g.position.y;if(y>th(p.x,p.z)+.3||HS.some(h=>Math.abs(h[0]-p.x)<7&&Math.abs(h[1]-p.z)<7))ind++}console.log('floor items in or on buildings',(100*ind/pk.length).toFixed(0)+'%')}
// blitz / reload chest counts in the circle
for(const m of['blitz','reload','duos']){MD=mdFor(m);SET.mode=m;init();console.log(m,'players',MD.bots+1,'chests',cs.length,'per player',(cs.length/(MD.bots+1)).toFixed(2),'rare',cs.filter(c=>c.rare).length,'floor items',pk.length)}
MD=mdFor('solo');SET.mode='solo';
// 6. world repair: break boxes and trees, start a new match
init();const bx=ob.filter(o=>o.hp<1e8&&o.hp>0).slice(100,140);bx.forEach(o=>{o.hp=1;breakBox(o)});const tr=trees.slice(0,30).concat(trees.filter(t=>t.cp).slice(0,10),trees.filter(t=>!t[4]).slice(0,10));tr.forEach(t=>killTree(t));bx[0].hp;
const deadB=ob.filter(o=>o.dead).length,deadT=trees.filter(t=>t.dead).length;init();console.log('broken before new match: boxes',deadB,'trees',deadT,'| after: boxes',ob.filter(o=>o.dead).length,'trees',trees.filter(t=>t.dead).length,'| tree y back',tr.every(t=>t[2]>-100),'box y back',bx.every(o=>o.y1>-100),'hp back',bx.every(o=>o.hp==o.h0));
{const t=tr[0],m=t[3].instanceMatrix.array;console.log('tree matrix restored',Math.abs(m[t[5]*16+13]-(t.y0+4.5))<.01||Math.abs(m[t[5]*16+13]-(t.y0+4.6))<.01)}
// 7. weather / fog in each biome
run=1;P.bus=0;const fogs=[];for(const [x,z] of[[0,60],[-420,-420],[420,-420],[-420,420],[420,420]]){C.position.set(x,10,z);for(let i=0;i<120;i++)wxUpd(1/30);fogs.push(BN[bioAt(x,z)]+' fog #'+S.fog.color.getHexString()+' near '+S.fog.near.toFixed(0)+' particles '+(WX.p.visible?WX.m.opacity.toFixed(2):'off'))}console.log(fogs.join(' | '));
// location label falls back to the biome
{P.x=-430;P.z=-60;P.y=th(P.x,P.z);let n='';for(const l of LOC){if(Math.hypot(P.x-l.x,P.z-l.z)<l.r)n=l.n}console.log('label at -430,-60:',n||BIO[bioAt(P.x,P.z)].n)}
