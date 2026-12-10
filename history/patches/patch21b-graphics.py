r"""Patch 21b: better graphics.

- Sky: a shader sky instead of a fixed colour gradient. The horizon always matches the fog of
  the biome you are in (no more pale band against snow, sand or marsh fog), the top is a deep
  blue, and the sun is a soft glowing disc with a warm halo around it. The sky follows the
  camera, so it never gets cut off.
- Water: lakes and marsh ponds move. Small waves change the light on the water (moving sun
  glints), the water is darker in the middle and lighter in the shallow part, and lakes have a
  white foam line at the shore that moves. Frozen lakes stay ice.
- Wind: grass, pine trees, oak trees and the snow on pines sway gently, each one a bit
  differently. It runs on the graphics chip, so it costs almost nothing.
- Glow and colour (High and Ultra, can be switched off in Settings): the picture is drawn to an
  off-screen image first (with 4x anti-aliasing), then very bright parts (sun, neon signs, chest
  beams, sunlit snow, the storm) get a soft glow, the colours are graded (a bit more contrast,
  warmer light, cooler shade) and the screen edges get a light vignette.
- Light: slightly stronger and warmer sun, a bit more contrast between light and shade.
- Clouds: rounder (more segments).
- Water also reflects the sky colour when you look across it (Fresnel), like real lakes.
- Storm wall: moving purple streaks, brighter near the ground, with short flickers, instead of
  one flat colour.

Run: python3 patch21b-graphics.py path/to/storm-island.html
"""
import sys
f = sys.argv[1]
s = open(f, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# ---------- shared shader helpers, placed before mkEnv
GFX = r"""
const WIND={value:0},HORU={value:new T.Color(0xd8ecff)};let SKYU=null;
function stormM(m){m.onBeforeCompile=q=>{q.uniforms.uWt=WIND;q.vertexShader='varying vec3 vSp;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvSp=position;');q.fragmentShader='uniform float uWt;varying vec3 vSp;\n'+q.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n{float a=atan(vSp.z,vSp.x),y=vSp.y,t=uWt;float n=sin(a*23.+y*.035+t*.9)*.5+sin(a*41.-y*.06-t*1.3+sin(a*7.+t*.4)*2.)*.35+sin(a*11.+t*.25)*.3;float b=.5+.5*n,lo=1.-smoothstep(-300.,-150.,y);float fl=step(.985,fract(sin(floor(t*3.)*43.1+floor(a*6.))*917.3))*.6;diffuseColor.rgb=mix(diffuseColor.rgb*.75,vec3(.85,.6,1.),b*.35+lo*.15)+fl*vec3(.7,.6,1.);diffuseColor.a*=.7+.6*b;}')};m.customProgramCacheKey=()=>'storm';return m}
function windM(m,a,h){m.onBeforeCompile=q=>{q.uniforms.uWt=WIND;q.vertexShader='uniform float uWt;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\n{vec3 ip=vec3(instanceMatrix[3][0],instanceMatrix[3][1],instanceMatrix[3][2]);float k=max(0.,position.y+'+h.toFixed(2)+');float ph=uWt*1.6+ip.x*.13+ip.z*.11;transformed.x+=(sin(ph)+.35*sin(ph*2.3+1.))*'+a.toFixed(3)+'*k;transformed.z+=cos(ph*.8+.7)*'+a.toFixed(3)+'*.6*k;}\n#endif')};m.customProgramCacheKey=()=>'wind'+a+'_'+h;return m}
function waterM(b){const sw=b==4,m=new T.MeshPhongMaterial({color:sw?0x34502e:b==2?0x2bb5c0:0x1f8fd8,specular:0xffffff,shininess:sw?40:120,transparent:true,opacity:sw?.93:.86});
m.onBeforeCompile=q=>{q.uniforms.uWt=WIND;q.uniforms.uSh={value:new T.Color(sw?0x4f6a3a:b==2?0x6fe0d0:0x5fd0e8)};q.uniforms.uFo={value:sw?0:1};q.uniforms.uSky=HORU;
q.vertexShader='varying vec2 vWu;varying vec3 vWp;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvWu=uv;vWp=(modelMatrix*vec4(position,1.)).xyz;');
q.fragmentShader='uniform float uWt,uFo;uniform vec3 uSh,uSky;varying vec2 vWu;varying vec3 vWp;\n'+q.fragmentShader.replace('#include <envmap_fragment>','#include <envmap_fragment>\n{float fr=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),5.);outgoingLight=mix(outgoingLight,uSky,fr*'+(sw?'.2':'.4')+');}').replace('#include <color_fragment>','#include <color_fragment>\n{float r=length(vWu-.5)*2.;float t=uWt;float sh=smoothstep(.42,.7,r);diffuseColor.rgb=mix(diffuseColor.rgb*.78,uSh,sh*.7);float n=sin(vWp.x*.7+t*.9)*sin(vWp.z*.6-t*.7)+sin((vWp.x+vWp.z)*1.9+t*1.7)*.5;float fo=smoothstep(.6,.7,r+n*.025)*(.55+.45*sin(r*90.-t*2.4+n*2.));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.),fo*.5*uFo);diffuseColor.a=clamp(mix(diffuseColor.a,1.,fo*.5*uFo)-sh*.12,0.,1.);}').replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\n{float t=uWt;vec2 p=vWp.xz;vec2 g=vec2(cos(p.x*.9+t*1.3)*.5+cos((p.x+p.y)*1.7-t*1.9)*.35+cos(p.x*3.1-t*2.7)*.15,cos(p.y*1.1-t*1.1)*.5+cos((p.x-p.y)*1.3+t*1.6)*.35+cos(p.y*2.9+t*2.3)*.15)*.16;normal=normalize(normal+(viewMatrix*vec4(g.x,0.,g.y,0.)).xyz);}')};
m.customProgramCacheKey=()=>'water'+b;return m}
function mkSky(){SKYU={uTop:{value:new T.Color(0x2468d2)},uMid:{value:new T.Color(0x9fcdf3)},uHor:HORU,uSun:{value:new T.Vector3(30,60,20).normalize()}};
const m=new T.ShaderMaterial({uniforms:SKYU,side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:'uniform vec3 uTop,uMid,uHor,uSun;varying vec3 vD;void main(){vec3 d=normalize(vD);float h=d.y;vec3 c=mix(uMid,uTop,pow(clamp(h,0.,1.),.6));c=mix(uHor,c,smoothstep(0.,.2,h));c=mix(c,uHor*.92,clamp(-h*3.,0.,1.));float s=max(dot(d,uSun),0.);c+=vec3(1.,.86,.6)*(pow(s,6.)*.18+pow(s,48.)*.3);c=mix(c,vec3(1.,.97,.86),smoothstep(.9988,.9994,s));c+=vec3(.05,.03,0.)*pow(1.-abs(h),8.);gl_FragColor=vec4(c,1.);}'});
return new T.Mesh(new T.SphereGeometry(1000,32,16),m)}
const PF={};
function pfxOn(){return PF.ok!==false&&!!(SET.fx??1)&&(SET.gq??3)>=2&&!!R.setRenderTarget}
function pfxMake(){const gl2=R.capabilities&&R.capabilities.isWebGL2,w=PF.v.x,h=PF.v.y,o={minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat};
if(PF.m)[PF.m,PF.a,PF.b].forEach(t=>t.dispose());
PF.m=gl2&&T.WebGLMultisampleRenderTarget?new T.WebGLMultisampleRenderTarget(w,h,o):new T.WebGLRenderTarget(w,h,o);if(PF.m.samples!==undefined)PF.m.samples=4;
const qw=Math.max(1,w>>2),qh=Math.max(1,h>>2),o2=Object.assign({depthBuffer:false},o);PF.a=new T.WebGLRenderTarget(qw,qh,o2);PF.b=new T.WebGLRenderTarget(qw,qh,o2);PF.w=w;PF.h=h;PF.qw=qw;PF.qh=qh;
if(PF.sc)return;PF.sc=new T.Scene();PF.cam=new T.OrthographicCamera(-1,1,1,-1,0,1);PF.q=new T.Mesh(new T.PlaneGeometry(2,2));PF.q.frustumCulled=false;PF.sc.add(PF.q);
const V='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',M=(u,fs)=>new T.ShaderMaterial({uniforms:u,vertexShader:V,fragmentShader:fs,depthTest:false,depthWrite:false});
PF.br=M({t:{value:null}},'uniform sampler2D t;varying vec2 vU;void main(){vec3 c=texture2D(t,vU).rgb;float m=max(c.r,max(c.g,c.b));float n=min(c.r,min(c.g,c.b)),st=(m-n)/max(m,.001);gl_FragColor=vec4(c*smoothstep(.88,1.,m)*(.08+.92*smoothstep(.4,.78,st)),1.);}');
PF.bl=M({t:{value:null},d:{value:new T.Vector2()}},'uniform sampler2D t;uniform vec2 d;varying vec2 vU;void main(){vec3 c=texture2D(t,vU).rgb*.227;c+=(texture2D(t,vU+d*1.385).rgb+texture2D(t,vU-d*1.385).rgb)*.316;c+=(texture2D(t,vU+d*3.231).rgb+texture2D(t,vU-d*3.231).rgb)*.07;gl_FragColor=vec4(c,1.);}');
PF.fin=M({t:{value:null},b:{value:null},k:{value:.55}},'uniform sampler2D t,b;uniform float k;varying vec2 vU;void main(){vec3 c=texture2D(t,vU).rgb;vec3 g=texture2D(b,vU).rgb;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.05);float gd=max(0.,c.g-max(c.r,c.b));c=mix(c,vec3(l),min(.35,gd*.9));c=(c-.5)*1.07+.5;c+=vec3(.025,.012,-.012)*smoothstep(.45,1.,l)+vec3(-.012,0.,.02)*(1.-smoothstep(0.,.45,l));c+=g*k;vec2 q=vU-.5;c*=1.-dot(q,q)*.55;gl_FragColor=vec4(clamp(c,0.,1.),1.);}')}
function pfxRender(){PF.v=R.getDrawingBufferSize(PF.v||new T.Vector2());if(!PF.m||PF.v.x!==PF.w||PF.v.y!==PF.h)pfxMake();
R.setRenderTarget(PF.m);R.render(S,C);const P2=(mat,out)=>{PF.q.material=mat;R.setRenderTarget(out);R.render(PF.sc,PF.cam)};
PF.br.uniforms.t.value=PF.m.texture;P2(PF.br,PF.a);
for(const k of[1,2.2]){PF.bl.uniforms.t.value=PF.a.texture;PF.bl.uniforms.d.value.set(k/PF.qw,0);P2(PF.bl,PF.b);PF.bl.uniforms.t.value=PF.b.texture;PF.bl.uniforms.d.value.set(0,k/PF.qh);P2(PF.bl,PF.a)}
PF.fin.uniforms.t.value=PF.m.texture;PF.fin.uniforms.b.value=PF.a.texture;P2(PF.fin,null)}
function draw(){WIND.value=tmL;HORU.value.copy(S.fog.color);if(SKY)SKY.position.copy(C.position);
if(!pfxOn()){if(R.setRenderTarget)R.setRenderTarget(null);R.render(S,C);return}
try{pfxRender()}catch(e){PF.ok=false;try{R.setRenderTarget(null)}catch(e2){}R.render(S,C)}}
"""
rep("function mkEnv(){", GFX + "function mkEnv(){")

# ---------- sky: shader sky instead of the vertex colour sphere and the flat sun disc
rep("function mkEnv(){const g=new T.SphereGeometry(1000,24,14),cs=[],a=new T.Color(0x1d6fd6),b=new T.Color(0xd8ecff),c=new T.Color(),ps=g.attributes.position;for(let i=0;i<ps.count;i++){c.copy(b).lerp(a,Math.pow(Math.max(0,ps.getY(i)/1000),.55));cs.push(c.r,c.g,c.b)}\n"
    "g.setAttribute('color',new T.Float32BufferAttribute(cs,3));SKY=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide,fog:false,depthWrite:false}));SKY.renderOrder=-2;SKY.frustumCulled=false;S.add(SKY);\n"
    "const sd=new T.Mesh(new T.CircleGeometry(60,24),new T.MeshBasicMaterial({color:0xfff6c8,fog:false,side:T.DoubleSide}));sd.position.set(500,700,350).normalize().multiplyScalar(950);SKY.add(sd);sd.lookAt(0,0,0);",
    "function mkEnv(){SKY=mkSky();SKY.renderOrder=-2;SKY.frustumCulled=false;S.add(SKY);")
# rounder clouds
rep("const s=new T.Mesh(new T.SphereGeometry(rnd(14,26),8,6),m);", "const s=new T.Mesh(new T.SphereGeometry(rnd(14,26),14,9),m);")

# ---------- draw through draw() (sky follows the camera, wind time, glow and colour)
rep("if(P){wxUpd(paused?0:dt);R.render(S,C)}", "if(P){wxUpd(paused?0:dt);draw()}")

# ---------- storm wall: moving streaks, brighter near the ground, flickers
rep("new T.MeshBasicMaterial({color:0x7b3cff,transparent:true,opacity:.38,side:T.DoubleSide,fog:true,depthWrite:false})",
    "stormM(new T.MeshBasicMaterial({color:0x7b3cff,transparent:true,opacity:.38,side:T.DoubleSide,fog:true,depthWrite:false}))")

# ---------- water
rep("new T.MeshPhongMaterial({color:b==4?0x34502e:b==2?0x2bb5c0:0x1f8fd8,specular:0xffffff,shininess:b==4?30:90,transparent:true,opacity:b==4?.93:.84})",
    "waterM(b)")

# ---------- wind on grass and trees
rep("GRS=new T.InstancedMesh(new T.ConeGeometry(.1,.7,3),new T.MeshLambertMaterial({color:0x6fcf4f}),gr.length)",
    "GRS=new T.InstancedMesh(new T.ConeGeometry(.1,.7,3),windM(new T.MeshLambertMaterial({color:0x6fcf4f}),.22,.35),gr.length)")
rep("new T.ConeGeometry(1.15,2.4,10).translate(0,2.8,0)]),WM(),pn.length)",
    "new T.ConeGeometry(1.15,2.4,10).translate(0,2.8,0)]),windM(WM(),.022,3),pn.length)")
rep("new T.IcosahedronGeometry(1.3,1).translate(.2,1.3,-.8)]),WM(),ok.length)",
    "new T.IcosahedronGeometry(1.3,1).translate(.2,1.3,-.8)]),windM(WM(),.026,2.2),ok.length)")
rep("new T.ConeGeometry(.7,1.32,10).translate(0,3.34,0)]),new T.MeshLambertMaterial({color:0xf3f7fa}),",
    "new T.ConeGeometry(.7,1.32,10).translate(0,3.34,0)]),windM(new T.MeshLambertMaterial({color:0xf3f7fa}),.022,3),")

# ---------- light
rep("S.add(new T.HemisphereLight(0xd8ecff,0x4a6a3a,.68));\nconst sun=new T.DirectionalLight(0xfff0d0,.85);",
    "S.add(new T.HemisphereLight(0xdcecff,0x55603a,.63));\nconst sun=new T.DirectionalLight(0xfff0d6,.93);")

# ---------- setting
rep("wr:0,bp:null}", "wr:0,bp:null,fx:1}")
rep("<label>Shadows <input type=\"checkbox\" data-k=\"sh\"'+(SET.sh?' checked':'')+'></label>",
    "<label>Shadows <input type=\"checkbox\" data-k=\"sh\"'+(SET.sh?' checked':'')+'></label><label>Glow and colour effects (High, Ultra) <input type=\"checkbox\" data-k=\"fx\"'+((SET.fx??1)?' checked':'')+'></label>")

open(f, 'w', encoding='utf-8').write(s)
print('patch21b ok')
