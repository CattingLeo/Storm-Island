console.log('LOC',LOC.length,LOC.map(l=>l.n+'@'+Math.round(l.x)+','+Math.round(l.z)).join(' | '));
console.log('roads',RDS.length,'road mesh tris',RDM&&RDM[0]?RDM[0].geometry.attributes.position.count/3:0,'dash tris',RDM&&RDM[1]?RDM[1].geometry.attributes.position.count/3:0);
console.log('HS',HS.length,'by type',[0,1,2,3].map(t=>HS.filter(h=>(h[2]|0)==t).length).join('/'),'chest spots',cpos.length,'cars',vehs.length,'boxes',ob.length,'BX',BX.length,'stairs',RP.length,'trees',trees.length);
// same island twice? record a fingerprint
console.log('fingerprint',HS.slice(0,5).map(h=>h[0].toFixed(1)+','+h[1].toFixed(1)).join(' '),HI.length);
// chests inside buildings: is the chest on a floor (gh at chest = chest y)?
let bad=0,tot=0;for(const c of cpos){if(c[2]==null)continue;tot++;const g=gh(c[0],c[1],c[2]+.5);if(Math.abs(g-c[2])>.3){bad++;if(bad<6)console.log('chest not on floor',c.map(v=>v.toFixed?v.toFixed(1):v).join(','),'ground',g.toFixed(2))}}console.log('raised chest spots',tot,'not on a floor',bad);
// play a match: init + sim 60s, check errors and that bots land
MD=mdFor('solo');init();for(let f=0;f<60*60;f++)upd(1/60);console.log('sim 60s run',run,'alive',bots.filter(b=>b.a).length,'chests',cs.length);
// stairs in a city building: walk up from the ground floor of the first city building
