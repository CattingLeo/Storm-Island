console.log('after startup: run',run,'P',!!P,'mode',MD.n,'gq',SET.gq,'fog',S.fog.far,'shadow',sun.shadow.mapSize.x,'lobbyUI ok');
lobbyCam();menu('play');menu('locker');menu('set');menu('ctl');console.log('menus ok');
SET.zb=1;MD=MODES.solo;init();console.log('zb build hidden');mats=[50,50,50];build('w');console.log('zero build no build, mats',mats);SET.zb=0;
let drove=0;for(let f=0;f<60*240&&run;f++){if(f==30)jump=1;upd(1/60);drove=Math.max(drove,bots.filter(b=>b.veh).length)}console.log('solo sim: max bots driving at once',drove,'alive',bots.filter(b=>b.a).length,'tm',tm.toFixed(0),'storm r',STM.r.toFixed(0),'dmg',STM.dm,'cars destroyed',vehs.filter(v=>v.dead).length);
// bot drop spread
MD=MODES.solo;init();for(let f=0;f<60*45;f++){if(f==30)jump=1;upd(1/60)}const land=bots.filter(b=>!b.bus&&!b.air&&b.a);let sx=0,sz=0;land.forEach(b=>{sx+=b.x;sz+=b.z});sx/=land.length;sz/=land.length;let sp=0;land.forEach(b=>sp+=Math.hypot(b.x-sx,b.z-sz));console.log('landed bots',land.length,'avg spread from center',(sp/land.length).toFixed(0),'still in air',bots.filter(b=>b.air&&!b.bus).length);
end(1);console.log('xp',SET.xp,end.xp);
