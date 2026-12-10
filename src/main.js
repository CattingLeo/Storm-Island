// Entry point: loads three.js and the official add-ons the game uses from npm, then starts the game.
// The game code (src/game.js) is a classic script that uses the global THREE, so it is added as a
// normal <script> after THREE is ready.
import * as T from 'three';
import {Sky} from 'three/addons/objects/Sky.js';
import {Water} from 'three/addons/objects/Water.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {SMAAPass} from 'three/addons/postprocessing/SMAAPass.js';
import game from './game.js?raw';

window.THREE = Object.assign({}, T, {Sky, Water, EffectComposer, RenderPass, UnrealBloomPass, OutputPass, ShaderPass, SMAAPass});
const s = document.createElement('script');
s.textContent = game + '\n//# sourceURL=storm-island-game.js';
document.body.appendChild(s);
