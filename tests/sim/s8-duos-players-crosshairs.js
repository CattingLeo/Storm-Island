const og=document.getElementById,E={};document.getElementById=id=>E[id]||(E[id]=og(id));
console.log('modes',Object.keys(MODES).join(','));
SET.pc={};['solo','duos','trios','squads','reload','blitz'].forEach(k=>console.log(k,'default',pcount(k),dsc(k)));
SET.mode='duos';setPC(10);console.log('duos 10 ->',pcount('duos'),'| trios 50 ->',(SET.pc.trios=50,pcount('trios')),'| squads 7 ->',(SET.pc.squads=7,pcount('squads')),'| solo 1 ->',(SET.pc.solo=1,pcount('solo')),'| solo 150 ->',(SET.pc.solo=150,pcount('solo')));
PLV=1;menu('play');const h=$('mp').innerHTML;console.log('settings view has chips',(h.match(/data-pc=/g)||[]).length,'slider',h.includes('id="pcr"'),'done',h.includes('data-ms="0"'));
PLV=0;menu('play');console.log('cards view has settings button',$('mp').innerHTML.includes('data-ms="1"'));
lobbyUI();console.log('mcard:',$('mpl').textContent,'|',$('mdesc').textContent);
// play a duos match with 10 players
MD=mdFor('duos');init();console.log('duos match bots',bots.length,'teammates',bots.filter(b=>b.team).length,'teams',new Set(bots.map(b=>b.tm)).size,'endgame now',endgame());
for(let f=0;f<60*200&&run;f++){if(f==30)jump=1;upd(1/60)}console.log('after sim run',run,'alive',bots.filter(b=>b.a).length,'tm',tm.toFixed(0));
// full duos 100
SET.pc.duos=100;MD=mdFor('duos');init();console.log('duos 100 bots',bots.length,'teams',new Set(bots.map(b=>b.tm)).size,'mates',bots.filter(b=>b.team).map(b=>b.n).join());
for(let f=0;f<60*120&&run;f++){if(f==30)jump=1;upd(1/60)}console.log('duos sim run',run,'alive',bots.filter(b=>b.a).length,'tm',tm.toFixed(0));
// crosshairs
const out=[];for(const w of Object.keys(WP)){iv[1]={w,r:1,mag:5};sel=1;xh.t=null;xh();out.push(w+':'+xh.t+'('+($('ch').innerHTML.match(/<i/g)||[]).length+')')}iv[1]={w:'pick'};sel=0;xh();out.push('pick:'+xh.t);iv[1]={c:'gren',n:1};sel=1;xh();out.push('gren:'+xh.t);iv[1]={c:'pot',n:1};xh();out.push('pot:'+xh.t);console.log(out.join(' '));
