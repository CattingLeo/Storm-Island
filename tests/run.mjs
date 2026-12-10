// Headless test runner: runs src/game.js in Node with the real three.js (no graphics card; the
// renderer is a stand-in that draws nothing), then runs a test script inside the game.
// Usage: node tests/run.mjs tests/sim/s21-battle-pass-jug-fall-instant.js
// A test prints its results; a line with FAIL, ERR or LOADERR means something went wrong.
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import * as THREE from 'three';
import {Sky} from 'three/addons/objects/Sky.js';
import {Water} from 'three/addons/objects/Water.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {SMAAPass} from 'three/addons/postprocessing/SMAAPass.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const src = fs.readFileSync(process.env.GAME_JS || path.join(root, 'src/game.js'), 'utf8');
const mkEl=()=>new Proxy(function(){},{get:(t,k)=>{if(k==='style')return t._s||(t._s={setProperty(){}});if(k==='classList')return{add(){},remove(){},toggle(){},contains(){return false}};if(k==='children')return[];if(k==='dataset')return{};if(k==='querySelector')return()=>mkEl();if(k==='querySelectorAll')return()=>[];if(k==='getContext')return()=>new Proxy({},{get:()=>()=>{},set:()=>true});if(k==='closest')return()=>null;if(k==='firstChild')return mkEl();if(Symbol.toPrimitive===k)return()=>0;return t[k]!==undefined?t[k]:(()=>{})},set:(t,k,v)=>{t[k]=v;return true},apply:()=>mkEl()});
class FakeR{constructor(){this.domElement=mkEl();this.shadowMap={};}setPixelRatio(){}setSize(){}render(){}compile(){}}
const T2=Object.assign({},THREE,{Sky,Water,EffectComposer,RenderPass,UnrealBloomPass,OutputPass,ShaderPass,SMAAPass,WebGLRenderer:FakeR});
const ctx={THREE:T2,console,Math,performance:{now:()=>0},innerWidth:1024,innerHeight:768,devicePixelRatio:2,requestAnimationFrame(){},setTimeout:(f)=>{try{f()}catch(e){console.log("TOERR",e.stack.split("\n").slice(0,4).join(" | "))}},clearTimeout(){},addEventListener(){},localStorage:{},JSON,Object,Array,Float32Array,Map,Set,Number,String,Date,Promise,
 document:{documentElement:{style:{setProperty(){}}},getElementById:()=>mkEl(),body:{prepend(){},appendChild(){},classList:{toggle(){},add(){},remove(){}}},addEventListener(){},querySelectorAll:()=>[],querySelector:()=>mkEl(),createElement:()=>mkEl()}};
ctx.process=process;ctx.window=ctx;vm.createContext(ctx);
const test=fs.readFileSync(process.argv[2],'utf8');
try{vm.runInContext(src+'\n;(function(){try{'+test+'\n}catch(e){console.log("ERR",e.stack.split("\\n").slice(0,8).join("\\n"))}})();',ctx)}catch(e){console.log('LOADERR',e.stack.split('\n').slice(0,8).join('\n'))}
