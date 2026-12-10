MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=1e9;for(const b of bots){b.a=0;b.g.visible=false}
function walk(x,z,y,yaw,sec){P.x=x;P.z=z;P.y=y;P.vy=0;P.on=1;P.yaw=yaw;P.pitch=.2;k.w=1;for(let f=0;f<sec*60;f++){upd(1/60);P.hp=1e9}k.w=0;for(let f=0;f<20;f++)upd(1/60);return P.y}
// city building at (-28,-28), rot 0, 5 floors, 12x12
let o=[];for(let f=0;f<5;f++){const sd=f%2?1:-1;const y=walk(-28+sd*4.25,-28-5.3,f*4.4,Math.PI,1.3);o.push('floor '+f+' -> '+y.toFixed(2))}console.log('city tower stairs:',o.join(' | '),'(roof is 22)');
// a rotated one: (-34,0) rot 1, 3 floors 12x10: local stair (sd*4.25,-2.5) dir local +z -> world +x
{const R=(x,z)=>{const t=x;x=z;z=-t;return[-34+x,0+z]};let o=[];for(let f=0;f<3;f++){const sd=f%2?1:-1,p=R(sd*4.25,-5+.7);const y=walk(p[0],p[1],f*4.4,-Math.PI/2,1.3);o.push('floor '+f+' -> '+y.toFixed(2))}console.log('rotated building stairs:',o.join(' | '),'(roof 13.2)')}
// castle wall walk
{const cx=SPEC[2].x,cz=SPEC[2].z,y0=th(cx,cz);const y=walk(cx-15.8,cz+5,gh(cx-15.8,cz+5,y0+1),0,1.05);console.log('castle stair -> ',(y-y0).toFixed(2),'(wall top 6.5)');k.w=1;P.yaw=Math.PI/2;for(let f=0;f<24;f++)upd(1/60);k.w=0;for(let f=0;f<10;f++)upd(1/60);console.log('stepped onto wall: x',(P.x-cx).toFixed(2),'height',(P.y-y0).toFixed(2));
 k.w=1;P.yaw=0;for(let f=0;f<120;f++)upd(1/60);k.w=0;console.log('walked along wall: z',(P.z-cz).toFixed(1),'height',(P.y-y0).toFixed(2))}
// factory catwalk
{const cx=SPEC[1].x,cz=SPEC[1].z,y0=th(cx,cz);const y=walk(cx+12,cz-1.6,y0,0,1.4);console.log('factory catwalk ->',(y-y0).toFixed(2),'(4.4)')}
// harbor pier: walk from the boathouse to the end of the pier
{const h=LOC.find(l=>l.n=='Gull Harbor');console.log('harbor at',h.x.toFixed(0),h.z.toFixed(0),'ground there',th(h.x,h.z).toFixed(2))}
