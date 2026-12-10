const og=document.getElementById,E={};document.getElementById=id=>E[id]||(E[id]=og(id));
const RN=['C','U','R','E','L','X'];
function survey(label){const ch=cs.length,rare=cs.filter(c=>c.rare).length;const fl={},rr=[0,0,0,0,0,0],ws={};let mats=0,shock=0,gren=0;for(const p of pk){const it=p.it;if(it.w){rr[it.r]++;ws[it.w]=(ws[it.w]||0)+1}if(it.mt!=null)mats++;if(it.c=='shock')shock++;if(it.c=='gren')gren++}
// open every chest and record weapon rarities
const before=pk.length;const cr=[0,0,0,0,0,0];for(const c of cs){const n0=pk.length;loot(c.x,c.z,1,c.rare?2:1);for(let k=n0;k<pk.length;k++){const it=pk[k].it;if(it.w)cr[it.r]++;if(it.mt!=null)mats++;if(it.c=='shock')shock++}}
const tot=cr.reduce((a,b)=>a+b,0);console.log(label.padEnd(8),'pool',LPK.padEnd(7),'chests',ch,'of',cpos.length,'rare',rare,'| floor items',before,'floor wpn rarity',rr.map((v,i)=>RN[i]+v).join(' '),'| chest wpn %',cr.map((v,i)=>RN[i]+(100*v/tot).toFixed(0)).join(' '),'| mats',mats,'shock',shock,'| kinds',Object.keys(ws).sort().join(','))}
for(const [m,zb] of [['solo',0],['solo',1],['squads',1],['reload',0],['blitz',0]]){SET.mode=m;SET.zb=zb;MD=mdFor(m);init();survey(m+(zb?'-zb':''));if(m=='solo')console.log('   start kit',iv.map(i=>i?(i.w||i.c)+(i.n?'x'+i.n:''):'-').join(','),'ammo l',am.l)}
// zero build: fall damage can not eliminate
SET.mode='solo';SET.zb=1;MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;P.x=STM.x+3;P.z=STM.z+3;P.y=th(P.x,P.z)+40;P.vy=0;P.on=0;for(let f=0;f<600&&!P.on;f++)upd(1/60);upd(1/60);console.log('ZB 40-unit fall -> hp',P.hp,'run',run);
// build mode: shockwave thrown at feet launches you without fall damage
SET.zb=0;MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;P.x=STM.x+3;P.z=STM.z+3;P.y=th(P.x,P.z);P.vy=0;P.on=1;for(let f=0;f<10;f++)upd(1/60);
iv[1]={c:'shock',n:2};sel=1;P.pitch=1;const x0=P.x,z0=P.z;firing=1;let peak=P.y,land=0;for(let f=0;f<400;f++){upd(1/60);if(f==3)firing=0;peak=Math.max(peak,P.y);if(f>40&&P.on){land=f;break}}firing=0;
console.log('shock: grenades left',iv[1]&&iv[1].n,'peak height',(peak-th(P.x,P.z)).toFixed(1),'moved',Math.hypot(P.x-x0,P.z-z0).toFixed(1),'landed frame',land,'hp',P.hp,'fd',P.fd||0);
// bots skip throwables
const b=bots.find(b=>b.a);b.hl=0;console.log('bot wants shock?',(HL['shock'].th?0:b.hl<3));
// match settings loot info
SET.mode='reload';PLV=1;menu('play');const h=$('mp').innerHTML;console.log('settings shows pool:',(h.match(/Loot pool · [^<]*/)||[''])[0],'| tags',(h.match(/<span/g)||[]).length);
SET.mode='squads';SET.zb=1;menu('play');console.log('squads+ZB:',($('mp').innerHTML.match(/Loot pool · [^<]*/)||[''])[0]);
for(const w of ['hvy','drum','dbsg']){const g=gunMesh(w,0xffffff);console.log(w,'mesh parts',g.children.length,'icon',!!IC[w],'xh',CHT[w])}
