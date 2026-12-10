#!/usr/bin/env python3
"""Patch 15: your own loading picture, and a much smaller Blitz map.

- Settings > Loading picture: pick any picture from your device. It is shrunk
  to at most 1600 px, kept on this device (localStorage, not in the game file
  and not in the account save) and shown full screen on the match loading
  screen. "Use default" goes back to the comic poster.
- Blitz: play area 620 -> 200 (about a tenth of the area), so the fast storm
  moves slower than you run.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# ---- Blitz map ----------------------------------------------------------
rep("blitz:{n:'Blitz',d:'{p} players, solo. The storm closes more than twice as fast.',bots:49,ts:1,spd:2.3,sz:620}",
    "blitz:{n:'Blitz',d:'{p} players, solo, small map. The storm closes more than twice as fast.',bots:49,ts:1,spd:2.3,sz:200}")

# ---- loading picture: markup and CSS -------------------------------------
rep('<div id="mload"><div class="mlf"></div>',
    '<input type="file" id="lpf" accept="image/*" style="position:fixed;left:-999px;top:0;width:1px;height:1px;opacity:0">'
    '<div id="mload"><img id="mlpic" alt=""><div class="mlf"></div>')
rep("#mload .mlv{",
    "#mload #mlpic{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:none}\n"
    "#mload.pic #mlpic{display:block}\n"
    "#mload.pic .mlf,#mload.pic .spd,#mload.pic .mlg,#mload.pic .ret,#mload.pic #mlcv,#mload.pic .mlh{display:none}\n"
    "#mload.pic .mlv{background:linear-gradient(0deg,rgba(0,0,0,.7),rgba(0,0,0,0) 42%)}\n"
    "#mp .lpth{height:44px;max-width:80px;object-fit:cover;border-radius:6px;border:2px solid #fff}\n"
    "#mload .mlv{")

# ---- settings row ----------------------------------------------------------
rep("""<input type="range" data-k="mv" min="0" max="100" step="5" value="'+SET.mv+'"></label>""",
    """<input type="range" data-k="mv" min="0" max="100" step="5" value="'+SET.mv+'"></label>'+lpRow()+'""")

# ---- logic -------------------------------------------------------------------
rep("const PMAX=1.55;let HR=null;function heroArt",
    "let LPIC=null;try{LPIC=localStorage.ssLpic||null}catch(e){}\n"
    "function lpRow(){return '<div class=\"rw\"><span style=\"font-size:15px\">Loading picture</span>'+(LPIC?'<img class=\"lpth\" src=\"'+LPIC+'\" alt=\"\">':'<span style=\"font-size:13px;opacity:.75\">(default poster)</span>')+'<button class=\"chip\" data-lp=\"pick\">'+(LPIC?'Change picture':'Choose picture')+'</button>'+(LPIC?'<button class=\"chip\" data-lp=\"off\">Use default</button>':'')+'</div>'}\n"
    "function lpSet(d){LPIC=d;try{if(d)localStorage.ssLpic=d;else localStorage.removeItem('ssLpic')}catch(e){}if(curTab=='set')menu('set')}\n"
    "function lpLoad(f){if(!f)return;const u=URL.createObjectURL(f),im=new Image();im.onload=()=>{const k=Math.min(1,1600/Math.max(im.naturalWidth,im.naturalHeight)),cv=document.createElement('canvas');cv.width=Math.max(1,Math.round(im.naturalWidth*k));cv.height=Math.max(1,Math.round(im.naturalHeight*k));cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);URL.revokeObjectURL(u);let d=null;try{d=cv.toDataURL('image/jpeg',.86)}catch(e){}if(d&&d.length>30)lpSet(d)};im.onerror=()=>URL.revokeObjectURL(u);im.src=u}\n"
    "const PMAX=1.55;let HR=null;function heroArt")
rep("$('mp').addEventListener('input',onSet);",
    "$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-lp]');if(!t)return;if(t.dataset.lp=='pick')$('lpf').click();else lpSet(null)});"
    "$('lpf').addEventListener('change',e=>{const f=e.target.files&&e.target.files[0];lpLoad(f);e.target.value=''});"
    "$('mp').addEventListener('input',onSet);")

# ---- match loading screen uses it --------------------------------------------
rep("L.classList.remove('out');L.style.display='block';$('mlcv').style.display='';heroArt($('mlcv'));",
    "L.classList.remove('out');L.style.display='block';if(LPIC){$('mlpic').src=LPIC;L.classList.add('pic')}else{L.classList.remove('pic');$('mlcv').style.display='';heroArt($('mlcv'))}")

open(p, 'w', encoding='utf8').write(s)
print('patch15 ok')
