"""Patch 21a: sound fix and better sound effects.

Why there was no sound on iPad and phones:
- The game started its audio on `pointerdown`. For a finger (touch), browsers only count the
  finger lifting (`touchend` / `pointerup` / `click`) as the tap that may start sound. So on a
  touch screen the audio was created muted ("suspended") and nothing ever woke it up. With a
  mouse it worked, because a mouse press does count.
- On iPhone and iPad, Web Audio is also muted by silent mode (the ring / silent switch).

Fixes:
- Sound is started (or woken up again) on every press, lift, tap and key press, also when the
  browser paused it ("suspended" or "interrupted", for example after switching apps).
- The audio session is set to playback (navigator.audioSession, Safari 16.4+), and a tiny silent
  sound is played through an <audio> element on the first tap. Both make iOS play game sound
  in silent mode too.
- A one-sample silent buffer is played on the first tap (the classic iOS unlock).

Better sound effects:
- Gunshots: a noise "crack" through a band-pass filter plus a low "thump" instead of one beep.
- Explosions: a low noise rumble with a closing filter plus a deep thump.
- Pickaxe: a short wood "knock" noise layer. Getting hit: a dull noise layer.
- A limiter (compressor) on all game sounds, so many shots at once do not distort.

Run: python3 patch21a-sound-fix.py path/to/storm-island.html
"""
import sys, os
f = sys.argv[1]
s = open(f, encoding='utf-8').read()
SIL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'silent-wav.b64')).read().strip()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# 1. unlock audio on taps (finger lift), resume when paused, iOS playback session + silent switch
rep("function initAudio(){try{if(!AC2)AC2=new(window.AudioContext||window.webkitAudioContext)();if(AC2.state=='suspended')AC2.resume()}catch(e){}musSync()}",
    "let AUN=0;const SILW='data:audio/wav;base64," + SIL + "';\n"
    "function initAudio(){try{if(!AC2)AC2=new(window.AudioContext||window.webkitAudioContext)();"
    "try{if(navigator.audioSession&&navigator.audioSession.type!=='playback')navigator.audioSession.type='playback'}catch(e){}"
    "if(AC2.state!=='running'){try{const p=AC2.resume();if(p&&p.catch)p.catch(()=>{})}catch(e){}try{const b=AC2.createBuffer(1,1,22050),q=AC2.createBufferSource();q.buffer=b;q.connect(AC2.destination);q.start(0)}catch(e){}}"
    "if(!AUN&&window.Audio){try{const a=new Audio(SILW);a.setAttribute('playsinline','');a.setAttribute('x-webkit-airplay','deny');a.volume=.01;const p=a.play();if(p&&p.then)p.then(()=>{AUN=1}).catch(()=>{});else AUN=1}catch(e){}}"
    "}catch(e){}musSync()}")
rep("document.addEventListener('pointerdown',initAudio);document.addEventListener('keydown',initAudio);",
    "for(const ev of['pointerdown','pointerup','touchstart','touchend','mousedown','click','keydown'])document.addEventListener(ev,initAudio,{capture:true,passive:true});"
    "document.addEventListener('visibilitychange',()=>{if(!document.hidden&&AC2&&AC2.state!=='running')try{AC2.resume().catch(()=>{})}catch(e){}});")

# 2. better effects: noise layers, deeper thumps, a limiter on everything
rep("shot:[320,60,.1,'sawtooth',.2]", "shot:[150,45,.1,'sine',.34]")
rep("boom:[110,28,.6,'sawtooth',.4]", "boom:[85,24,.8,'sine',.6]")
rep("function snd(t,v){if(!SET.snd||v===0||!AC2)return;try{",
    "let NBF=null;const SNZ={shot:[2300,.8,.13,.5,'bandpass'],boom:[1400,.7,1.1,.85,'lowpass'],chop:[2600,1.2,.07,.28,'bandpass'],hurt:[700,.9,.16,.22,'lowpass']};\n"
    "function sndOut(){if(!AC2.so){const c=AC2.createDynamicsCompressor();c.threshold.value=-14;c.knee.value=8;c.ratio.value=6;c.attack.value=.003;c.release.value=.18;const g=AC2.createGain();g.gain.value=1.35;c.connect(g);g.connect(AC2.destination);AC2.so=c}return AC2.so}\n"
    "function sndN(q,v,n){if(!NBF){const r=AC2.sampleRate,b=AC2.createBuffer(1,r,r),d=b.getChannelData(0);for(let i=0;i<r;i++)d[i]=Math.random()*2-1;NBF=b}const s=AC2.createBufferSource(),f=AC2.createBiquadFilter(),g=AC2.createGain();s.buffer=NBF;s.playbackRate.value=.85+Math.random()*.3;f.type=q[4];f.frequency.setValueAtTime(q[0],n);if(q[4]=='lowpass')f.frequency.exponentialRampToValueAtTime(110,n+q[2]);f.Q.value=q[1];g.gain.setValueAtTime(Math.max(.0006,q[3]*v),n);g.gain.exponentialRampToValueAtTime(.0005,n+q[2]);s.connect(f);f.connect(g);g.connect(sndOut());s.start(n,Math.random()*.6);s.stop(n+q[2]+.03)}\n"
    "function snd(t,v){if(!SET.snd||v===0||!AC2)return;if(AC2.state!=='running')return;try{")
rep("g.gain.exponentialRampToValueAtTime(.0005,n+q[2]);o.connect(g);g.connect(AC2.destination);o.start(n);o.stop(n+q[2]+.02)}catch(e){}}",
    "g.gain.exponentialRampToValueAtTime(.0005,n+q[2]);o.connect(g);g.connect(sndOut());o.start(n);o.stop(n+q[2]+.02);if(SNZ[t])sndN(SNZ[t],v===undefined?1:v,n)}catch(e){}}")

open(f, 'w', encoding='utf-8').write(s)
print('patch21a ok')
