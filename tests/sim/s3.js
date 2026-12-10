const why={};const od=die;die=function(b,by,k){const r=by?'player':k?'bot:'+(k.veh?'car':(k.wp?k.wp.w:'melee')):b.hp>-200&&inSt(b)?'storm':'other';why[r]=(why[r]||0)+1;return od(b,by,k)};
MD=MODES.solo;init();for(let f=0;f<60*300&&run;f++){if(f==30)jump=1;upd(1/60);if(f%(60*60)==0)console.log('t',tm.toFixed(0),'alive',bots.filter(b=>b.a).length,JSON.stringify(why))}
