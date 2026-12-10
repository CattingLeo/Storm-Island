MD=mdFor('solo');SET.mode='solo';init();for(const b of bots){b.bus=0;b.g.visible=true;S.add(b.g)}
const tri=g=>g.index?g.index.count/3:g.attributes.position.count/3;const G={};
S.traverse(o=>{if(!o.isMesh||!o.visible)return;let k;if(o.isInstancedMesh)k='inst '+tri(o.geometry)+'x'+o.count+' '+(o.material.color?o.material.color.getHexString():'');else{let p=o,ch=0,car=0,item=0,chest=0;while(p){if(p.userData&&p.userData.e)ch=1;if(vehs.some(v=>v.g===p))car=1;if(pk.some(q=>q.g===p))item=1;if(cs.some(c=>c.g===p))chest=1;p=p.parent}k=ch?'characters':car?'cars':item?'floor items':chest?'chests':'other'}
const n=o.isInstancedMesh?tri(o.geometry)*o.count:tri(o.geometry);G[k]=(G[k]||0)+n});
const tot=Object.values(G).reduce((a,b)=>a+b,0);console.log('total tris',Math.round(tot/1000)+'k');for(const [k,v] of Object.entries(G).sort((a,b)=>b[1]-a[1]).slice(0,16))console.log(k.padEnd(34),Math.round(v/1000)+'k');
