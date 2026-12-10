exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
rep("#end{display:none}\n</style>","""#end{display:none}
#start{position:fixed;inset:0;z-index:5;display:block;background:radial-gradient(ellipse at 66% 58%,transparent 28%,rgba(16,10,48,.6) 80%),linear-gradient(180deg,rgba(16,10,48,.6),transparent 26%)}
#ltop{position:absolute;left:0;right:0;top:0;display:flex;align-items:center;gap:18px;padding:calc(10px + env(safe-area-inset-top)) calc(16px + env(safe-area-inset-right)) 10px calc(16px + env(safe-area-inset-left))}
#logo{font:400 30px/.9 var(--f);font-style:italic;color:var(--sun);-webkit-text-stroke:2px var(--ink);text-shadow:0 4px 0 var(--ink);transform:skewX(-8deg);white-space:nowrap}
#lvl{margin-left:auto;text-align:right;font-size:18px;white-space:nowrap}#lvl i{display:block;width:150px;height:10px;border:2px solid #fff;border-radius:6px;overflow:hidden;background:rgba(0,0,0,.4);margin-top:4px}#lvl u{display:block;height:100%;background:var(--sun)}
#panel{position:absolute;left:calc(16px + env(safe-area-inset-left));top:calc(72px + env(safe-area-inset-top));bottom:calc(30px + env(safe-area-inset-bottom));width:min(560px,54vw);background:rgba(16,10,48,.66);border:3px solid rgba(255,255,255,.85);border-radius:16px;padding:12px;display:flex}
#start #mp{max-width:none;max-height:none;width:100%;overflow:auto;align-content:flex-start;-webkit-overflow-scrolling:touch}
#playbox{position:absolute;right:calc(18px + env(safe-area-inset-right));bottom:calc(30px + env(safe-area-inset-bottom));display:flex;flex-direction:column;gap:10px;width:min(300px,38vw)}
#mcard{background:rgba(16,10,48,.72);border:3px solid #fff;border-radius:14px;padding:10px 14px;text-align:left;display:flex;flex-direction:column;gap:4px}
#mcard small{font-size:14px;opacity:.8}#mcard b{font-weight:400;font-size:28px;color:var(--sun);line-height:1}#mcard span{font-size:14px;line-height:1.25}
#bzb{display:flex;gap:6px;margin-top:4px}#bzb button{flex:1;font:16px var(--f);padding:6px;border-radius:10px;border:3px solid #fff;background:transparent;color:#fff}#bzb button.on{background:var(--sun);color:var(--ink);border-color:var(--ink)}
#start #go{font-size:46px;padding:12px 0;width:100%}
#party{position:absolute;right:calc(18px + env(safe-area-inset-right));top:calc(78px + env(safe-area-inset-top));width:min(220px,30vw);display:flex;flex-direction:column;gap:6px;font-size:16px}
#party div{background:rgba(16,10,48,.66);border:2px solid #fff;border-radius:10px;padding:6px 10px;display:flex;justify-content:space-between;gap:8px}#party div.me{border-color:var(--sun)}#party em{font-style:normal;opacity:.75;font-size:13px}
#sv{position:absolute;left:50%;bottom:calc(6px + env(safe-area-inset-bottom));transform:translateX(-50%);font-size:13px;opacity:.75;white-space:nowrap}
#load{position:fixed;inset:0;z-index:20;background:radial-gradient(circle at 50% 35%,#3b1f9e,#140c3a 72%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;padding:24px}
#load .bar2{width:min(460px,80vw);height:16px;border:3px solid #fff;border-radius:10px;overflow:hidden;background:rgba(0,0,0,.4)}#lbar{display:block;height:100%;width:0;background:linear-gradient(90deg,#ffd23f,#ff9f1c);transition:width .2s}
#ltx{font-size:22px}#ltip{font-size:17px;max-width:520px;opacity:.85;min-height:2.6em}
.lobby .hud,.lobby .b,.lobby #hb,.lobby #mm,.lobby #L,.lobby #Rz,.lobby #js{display:none!important}
@media (max-height:520px){#logo{font-size:22px}#tabs button{font-size:16px;padding:4px 12px}#start #go{font-size:32px;padding:6px 0}#mcard b{font-size:22px}#mcard span{display:none}#party{display:none}#panel{top:calc(58px + env(safe-area-inset-top))}}
@media (max-width:700px){#lvl i{width:90px}#logo{font-size:20px}}
</style>""")
a=s.index('<div class="ov" id="start">');b=s.index('<div class="ov" id="end">')
s=s[:a]+"""<div id="start"><div id="ltop"><div id="logo">STORM<br>ISLAND</div><div id="tabs"><button data-t="play">Play</button><button data-t="locker">Locker</button><button data-t="ctl">Controls</button><button data-t="set">Settings</button></div><div id="lvl"><b id="lvn" style="font-weight:400">Level 1</b><i><u id="lvb"></u></i></div></div>
<div id="panel"><div id="mp"></div></div><div id="party"></div>
<div id="playbox"><div id="mcard"><small id="mpl">Mode</small><b id="mname">Solo</b><span id="mdesc"></span><div id="bzb"><button data-zb="0">Build</button><button data-zb="1">Zero Build</button></div></div><button class="go" id="go">Play</button></div><div id="sv"></div></div>
<div id="load"><h1>Storm Island</h1><div class="bar2"><i id="lbar"></i></div><div id="ltx">Loading the island...</div><div id="ltip"></div></div>
"""+s[b:]
rep('<button class="go" id="resume">Resume</button><button class="go" id="leave">Leave match</button>','<button class="go" id="resume">Resume</button><button class="go" id="unst">Unstuck</button><button class="go" id="leave">Leave match</button>')
rep("Your buddy is bringing a Reboot Card to a van","A teammate can carry your Reboot Card to a Reboot Van")
rep("<title>Storm Island</title>",'<title>Storm Island</title>\n<meta name="claude:search" content="Storm Island is a 3D battle royale game you play in the browser with touch or keyboard and mouse. Drop from a flying bus, loot chests, build or play Zero Build, drive cars and outlast 99 bots in Solo, Trios, Squads, Reload and Blitz modes. Bright cartoon island with a closing purple storm, a lobby, locker and settings.">')
done()
