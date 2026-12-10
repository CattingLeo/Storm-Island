r"""Patch 22: newest three.js (r187) and its built-in effects.

- three.js r128 (2021, loaded from a CDN) -> r187 (December 2026), built into the game file
  together with the official add-ons the game uses: Sky, Water, EffectComposer, RenderPass,
  UnrealBloomPass, OutputPass, ShaderPass and SMAAPass (see dev/vendor). The game no longer needs
  the internet to load three.js.
- Modern colour: colour management on (colours are lit in linear light and shown in sRGB), a
  tone mapper (Neutral) for bright parts, and light strengths converted to the new units (x pi).
- Sky: the three.js Sky add-on (physically based sky light with sun glow and its own high clouds),
  blended into the biome fog at the horizon.
- Water: the three.js Water add-on on Ultra with effects on (real reflections of the world, moving
  waves from a wave texture made in code, sun glints). One reflection picture is shared by all
  clear lakes, made at most every second frame and only when a lake is near. Marsh ponds, frozen
  lakes and lower settings keep the earlier water.
- Glow: UnrealBloomPass (with a filter so only bright colourful things glow), then OutputPass
  (tone mapping and sRGB), a colour pass (the earlier grading and vignette) and SMAA edge
  smoothing, all through EffectComposer, on High and Ultra.
- Shadows: PCFSoftShadowMap was removed in three.js; PCF with a soft radius instead.

Run after patch21b: python3 patch22-threejs-r187.py path/to/storm-island.html
"""
import sys, os
f = sys.argv[1]
s = open(f, encoding='utf-8').read()
HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE = open(os.path.join(HERE, '..', 'vendor', 'three-r187-bundle.min.js'), encoding='utf-8').read().strip()
assert '</script' not in BUNDLE


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# ---------- three.js r187 built in
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>',
    '<script>/*! three.js r187 with add-ons (Sky, Water, EffectComposer, RenderPass, UnrealBloomPass, OutputPass, ShaderPass, SMAAPass) | MIT License | Copyright 2010-2026 three.js authors | https://github.com/mrdoob/three.js */\n'
    + BUNDLE + '\n</script>')

# ---------- renderer: tone mapping, shadows
rep("R.toneMapping=T.NoToneMapping;R.shadowMap.type=T.PCFSoftShadowMap;",
    "R.toneMapping=T.NeutralToneMapping??T.ACESFilmicToneMapping;R.toneMappingExposure=GX.exp;R.shadowMap.type=T.PCFShadowMap;sun.shadow.radius=2.5;")

# ---------- light units (three.js r155+ no longer multiplies by pi)
rep("S.add(new T.HemisphereLight(0xdcecff,0x55603a,.63));\nconst sun=new T.DirectionalLight(0xfff0d6,.93);",
    "S.add(new T.HemisphereLight(0xdcecff,0x55603a,.63*Math.PI*GX.hemi));\nconst sun=new T.DirectionalLight(0xfff0d6,.93*Math.PI*GX.sun);")
rep("sc.add(new T.AmbientLight(0xffd0c8,.55));const k1=new T.DirectionalLight(0xff3a30,.9);k1.position.set(-4,2.5,2);const k2=new T.DirectionalLight(0xffffff,.95);",
    "sc.add(new T.AmbientLight(0xffd0c8,.55*Math.PI));const k1=new T.DirectionalLight(0xff3a30,.9*Math.PI);k1.position.set(-4,2.5,2);const k2=new T.DirectionalLight(0xffffff,.95*Math.PI);")
# tuning numbers, defined before the renderer
rep("const R=new T.WebGLRenderer({antialias:true});",
    "const GX={exp:1,hemi:1,sun:1,skyK:.5,bS:.5,bR:.45,bT:.85,bW:.35,wC:0x0d5f7c,wD:3,wS:.7};\nconst R=new T.WebGLRenderer({antialias:true});")

# ---------- colour textures are sRGB
rep("const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;return WRT[k]=t}",
    "const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return WRT[k]=t}")
rep("const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;try{t.anisotropy",
    "const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;try{t.anisotropy")

# ---------- sky: three.js Sky add-on (old shader sky kept as fallback)
rep("function mkSky(){SKYU=", "function mkSkyOld(){SKYU=")
SKY = r"""function mkSky(){if(!T.Sky)return mkSkyOld();const s=new T.Sky(),m=s.material,u=m.uniforms;s.scale.setScalar(900);
u.turbidity.value=2.6;u.rayleigh.value=1.1;u.mieCoefficient.value=.004;u.mieDirectionalG.value=.86;u.sunPosition.value.set(50,90,30).normalize();
if(u.cloudCoverage){u.cloudCoverage.value=.28;u.cloudDensity.value=.35}u.uHor=HORU;u.uK={value:GX.skyK};
m.fragmentShader=m.fragmentShader.replace('uniform float showSunDisc;','uniform float showSunDisc;\nuniform vec3 uHor;uniform float uK;').replace('gl_FragColor = vec4( texColor, 1.0 );','texColor*=uK;texColor=mix(uHor,texColor,smoothstep(-.01,.17,direction.y));\ngl_FragColor = vec4( texColor, 1.0 );');
SKYU=u;return s}
"""
rep("function mkSkyOld(){SKYU=", SKY + "function mkSkyOld(){SKYU=")

# ---------- post effects and water: replace the hand-made pipeline with three.js add-ons
i = s.index("const PF={};")
j = s.index("function mkEnv(){", i)
PFX = r"""const PF={},WT={ls:[],m:null,f:-1,on:false,has:0,busy:0};let FRN=0;
function pfxOn(){return PF.ok!==false&&!!(SET.fx??1)&&(SET.gq??3)>=2&&!!R.setRenderTarget&&!!T.EffectComposer}
function pfxMake(){const c=PF.c=new T.EffectComposer(R);c.addPass(new T.RenderPass(S,C));
const v=R.getSize(new T.Vector2()),bl=PF.bl=new T.UnrealBloomPass(v,GX.bS,GX.bR,GX.bT);bl.highPassUniforms.smoothWidth.value=GX.bW;
const hp=bl.materialHighPassFilter;hp.fragmentShader='uniform sampler2D tDiffuse;uniform vec3 defaultColor;uniform float defaultOpacity;uniform float luminosityThreshold;uniform float smoothWidth;varying vec2 vUv;void main(){vec4 t=texture2D(tDiffuse,vUv);float m=max(t.r,max(t.g,t.b)),n=min(t.r,min(t.g,t.b)),st=(m-n)/max(m,.001);float a=smoothstep(luminosityThreshold,luminosityThreshold+smoothWidth,m)*(.05+.95*smoothstep(.72,.96,st));gl_FragColor=mix(vec4(defaultColor.rgb,defaultOpacity),t,a);}';hp.needsUpdate=true;c.addPass(bl);
c.addPass(new T.OutputPass());
PF.gr=new T.ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:'uniform sampler2D tDiffuse;varying vec2 vUv;void main(){vec3 c=texture2D(tDiffuse,vUv).rgb;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.05);float gd=max(0.,c.g-max(c.r,c.b));c=mix(c,vec3(l),min(.3,gd*.8));c=(c-.5)*1.04+.5;c+=vec3(.02,.01,-.01)*smoothstep(.45,1.,l)+vec3(-.01,0.,.016)*(1.-smoothstep(0.,.45,l));vec2 q=vUv-.5;c*=1.-dot(q,q)*.5;gl_FragColor=vec4(clamp(c,0.,1.),1.);}'});c.addPass(PF.gr);
PF.sm=new T.SMAAPass();c.addPass(PF.sm);PF.w=0}
function pfxRender(){if(!PF.c)pfxMake();const v=R.getSize(PF.v||(PF.v=new T.Vector2())),pr=R.getPixelRatio();
if(PF.w!==v.x||PF.h!==v.y||PF.pr!==pr){PF.c.setPixelRatio(pr);PF.c.setSize(v.x,v.y);PF.w=v.x;PF.h=v.y;PF.pr=pr}PF.c.render()}
function waterNorm(){const n=256,a=new Uint8Array(n*n*4),h=new Float32Array(n*n),W=[[3,1,.5],[1,4,.4],[5,-2,.3],[-7,3,.2],[9,8,.12],[13,-5,.1],[17,11,.07],[-21,19,.05]];
for(let y=0;y<n;y++)for(let x=0;x<n;x++){let v=0;for(let k=0;k<W.length;k++)v+=Math.sin(2*Math.PI*(W[k][0]*x+W[k][1]*y)/n+k*1.7)*W[k][2];h[y*n+x]=v}
for(let y=0;y<n;y++)for(let x=0;x<n;x++){const dx=h[y*n+(x+1)%n]-h[y*n+(x+n-1)%n],dy=h[((y+1)%n)*n+x]-h[((y+n-1)%n)*n+x],X=-dx*6,Y=-dy*6,L=Math.hypot(X,Y,1),k=(y*n+x)*4;a[k]=(X/L*.5+.5)*255;a[k+1]=(Y/L*.5+.5)*255;a[k+2]=(1/L*.5+.5)*255;a[k+3]=255}
const t=new T.DataTexture(a,n,n,T.RGBAFormat);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t}
function wtMake(){const w=new T.Water(new T.PlaneGeometry(1,1),{textureWidth:512,textureHeight:512,waterNormals:waterNorm(),sunDirection:new T.Vector3(50,90,30).normalize(),sunColor:0xfff0d6,waterColor:GX.wC,distortionScale:GX.wD,fog:true,alpha:.9});
w.rotation.x=-Math.PI/2;w.position.y=-1.2;w.updateMatrixWorld(true);w.material.transparent=true;w.material.uniforms.size.value=GX.wS;WT.m=w}
function wtRef(r,sc,c){if(!WT.on||WT.busy||WT.f===FRN)return;const g=this.geometry.parameters||{},d=Math.hypot(this.position.x-c.position.x,this.position.z-c.position.z)-(g.radius||0);
if(d>230)return;if((FRN&1)&&WT.has)return;WT.f=FRN;WT.busy=1;const hid=[];for(const m of WT.ls)if(m.visible){m.visible=false;hid.push(m)}if(GRS&&GRS.visible){GRS.visible=false;hid.push(GRS)}
try{WT.m.onBeforeRender(r,sc,c);WT.has=1}catch(e){WT.bad=1}finally{for(const m of hid)m.visible=true;WT.busy=0}}
function wtUpd(){const on=!!T.Water&&!WT.bad&&pfxOn()&&(SET.gq??3)>=3;if(on&&!WT.m)try{wtMake()}catch(e){WT.bad=1}WT.on=on&&!!WT.m&&!WT.bad;
if(WT.ls.length){WT.ls=WT.ls.filter(m=>m.parent);for(const m of WT.ls){const t=WT.on?WT.m.material:m.userData.fm;if(m.material!==t)m.material=t}}
if(WT.on){const u=WT.m.material.uniforms;u.time.value=tmL*.55;u.eye.value.copy(C.position)}}
function draw(){FRN++;WIND.value=tmL;HORU.value.copy(S.fog.color);if(SKY){SKY.position.copy(C.position);if(SKYU&&SKYU.time)SKYU.time.value=tmL}wtUpd();
if(!pfxOn()){if(R.setRenderTarget)R.setRenderTarget(null);R.render(S,C);return}
try{pfxRender()}catch(e){PF.ok=false;console.warn('effects off',e);try{R.setRenderTarget(null)}catch(e2){}R.render(S,C)}}
"""
s = s[:i] + PFX + s[j:]

# ---------- lakes join the shared Water
rep("w.rotation.x=-Math.PI/2;w.position.set(l[0],fz?-1.15:-1.2,l[1]);w.receiveShadow=!!fz;S.add(w);",
    "w.rotation.x=-Math.PI/2;w.position.set(l[0],fz?-1.15:-1.2,l[1]);w.receiveShadow=!!fz;S.add(w);if(!fz&&b!=4){w.userData.fm=w.material;w.onBeforeRender=wtRef;WT.ls.push(w)}")

# ---------- setting label
rep("<label>Glow and colour effects (High, Ultra) <input",
    "<label>Glow, colour and water reflections (High, Ultra) <input")

open(f, 'w', encoding='utf-8').write(s)
print('patch22 ok')
