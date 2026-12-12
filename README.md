# Storm Island

An original 3D battle royale for the browser, made with [three.js](https://threejs.org). Drop from the battle bus, loot chests, build or play Zero Build, drive cars and outlast up to 99 bots on an island with five biomes and a closing purple storm. Plays with touch (made for iPad), or keyboard and mouse.

Storm Island has its own art, characters and names.

![Storm Island](docs/screenshots/meadow.jpg)

## Play it

- **Online:** deploy this repository on Vercel (see below) and open the link. On iPad: Share > Add to Home Screen for full screen.
- **On your computer:**
  ```bash
  npm install
  npm run dev
  ```
  Then open the address Vite prints (with `--host` it also prints an address you can open on an iPad on the same Wi-Fi).

## Deploy on Vercel

1. On [vercel.com](https://vercel.com), choose **Add New... > Project** and import this GitHub repository.
2. Vercel finds the settings by itself (`vercel.json`: framework Vite, build `npm run build`, output `dist`). Press **Deploy**.
3. Every push to `main` updates the live game. Every other branch and pull request gets its own preview link, so you can try a change before it goes live.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html` | The page: menus, HUD and buttons. |
| `src/main.js` | Loads three.js r187 and its add-ons from npm, then starts the game. |
| `src/game.js` | The game itself (world, players, bots, weapons, storm, lobby, battle pass, sound). |
| `src/style.css` | All the styles. |
| `tests/run.mjs` | Headless test runner: runs `src/game.js` in Node with the real three.js and a stand-in renderer. |
| `tests/sim/` | Game tests (bullets, loot, storm, battle pass, crosshair, falls...). |
| `tests/browser/` | Screenshot and speed scripts for a real browser (Playwright). |
| `tools/build-single.mjs` | Builds the whole game into one HTML file (`dist-single/index.html`), for places that need a single file. |
| `docs/` | Changelog, things that were asked for but not built, screenshots. |
| `history/` | How the game was built before this repository: the patch scripts used for each update. |

## Commands

| Command | What it does |
| --- | --- |
| `npm run dev` | Local server with instant reload. |
| `npm run build` | Builds the site into `dist/` (what Vercel runs). |
| `npm run preview` | Serves the built `dist/` to check it. |
| `npm run build:single` | Builds and then makes the one-file version in `dist-single/`. |
| `npm test` | Quick check: a solo match starts, you land and the world runs without errors. |
| `bash tests/regression.sh` | The main game tests (about 15 minutes). |
| `node tests/run.mjs tests/sim/<test>.js` | One game test. |

Tests print their results; a line with `FAIL` or `ERR` means a problem. The GitHub Actions workflow in `.github/workflows/ci.yml` builds the game and runs the quick check on every push and pull request.

## Updating three.js

three.js is a normal npm dependency (`three` in `package.json`). To move to a newer version: `npm install three@<version>`, then run `npm run build`, `npm test` and look at the game, because three.js sometimes changes how lights or colours work.

## Sprites

Small elemental companions, only in Battle Royale (not Reload or Blitz). Find them in chests (rare chests more often), lying around the island, or dropped by eliminated players. Carry one at a time: it floats by your shoulder, gives a power and levels from 1 to 5 with eliminations and opened chests. Dying drops it. Win while carrying one to add it to your collection, then pick it in the Locker to bring it into your next match. Sprites ride on your back, and each has an ability on the Ability button (key Q) with a cooldown. The Sprites tab in the lobby shows all of them with a 3D preview. Sprite Dust: carry a Sprite to one of the 3 cyan Extraction Sites (they open after the first storm circle closes), press Extract and survive 20 s, or win while carrying one. Dust buys summons of collected Sprites at the start of a match (Rare 50, Epic 100, Legendary 200, Mythic 400) and Loot Hacks: Rare Chest Hack (more rare chests), Sprite Magnet (Sprites drop twice as often) and Ammo Hack (every chest also drops ammo). Rare: Tide, Stone, Ember, Gust. Epic: Echo, Shade, Leech, Spark. Legendary: Lucky, Titan. Mythic: Prism, Omen.

## Modes (pick in the lobby)
Each mode family has its own original island, built when the page loads; switching to a mode on another island reloads the page.
- Battle Royale: 100 players, solo, on the big half-moon island with the dam.
- Reload: 40 players, solo, on the Reload island (reservoir, dam and canal, central city). When you die you drop back in from the sky as often as you like until the 5th storm circle (or fewer than 10 players left). Storm sickness: from 100 storm damage taken in a life the storm hurts 5 times as much, at 150 you are knocked out.
- Blitz: 50 players, solo, on the small three-cornered Blitz island, storm closes about 2.3x faster. On the small map the storm edge moves at most about 6 units a second, slower than you walk (7) or sprint (11), so you can always outrun it if you head for the circle.
- Player count: pick a mode, press Match settings, pick how many players (2-100). The numbers above are the defaults.
- Build or Zero Build: a switch in the lobby. Zero Build hides the build buttons and bots stop building too.
- Every mode has its own loot pool (see Loot pools below). Match settings shows which pool a match uses.

## Touch controls
- Left stick moves, right side of the screen looks. You can look almost straight down (about 89 degrees), like in Fortnite, to see and shoot right at your feet. Hold Fire and drag the same finger to look while shooting.
- Buttons: Fire, Jump (also opens, closes and redeploys the glider), Reload, Crouch / Slide (standing still crouches, moving slides; its label shows what it will do), Sprint (toggle), Aim (toggle), Open / Drive / Reboot / Exit, Pick up and Next, Wall / Floor / Ramp and a material switch (Wood / Stone / Metal), Emote, pause (II).
- Hotbar: tap a slot to switch. Tap the minimap for the full island map.

## Keyboard and mouse (defaults, all rebindable in Controls)
WASD move, Space jump, Shift sprint, Ctrl crouch (standing still) or slide (moving), left click fire, right click aim, R reload, E use, G pick up, H next item, Z/X/C build wall/floor/ramp, B material, M big map, T emote, 1 pickaxe, 2-6 the five item slots, arrow keys look, Esc or P pause. Mouse wheel switches slots. Deep lake water makes you swim. Builds must connect to the ground (cut-off builds fall), the bus doors open after 4 seconds, and everyone drops with 50 Overshield that takes damage first and recharges after 6.5 seconds. A slide keeps your speed; press slide again to stop it, or jump out of it to carry the speed into the air.

## What is in the game
- Lobby with your character on a stage, party panel, level bar, mode card and Play button.
- Match loading screen: a red comic-style action poster with focus lines, speed lines, halftone dots, a glowing scope reticle and your own outfit (flat cel shading and black ink outlines) in a jumping pose with a rocket launcher, plus the mode, player count, loot pool, a progress bar and a tip. It is drawn live by the game, not a picture file.
- Your own loading picture: Settings > Loading picture > Choose picture, then pick any picture from your device. It shows full screen while a match loads, with the mode and progress bar on top. It is shrunk to at most 1600 pixels and kept only on that device (not in the game file and not in the account save). Use default switches back to the poster.
- Modes: Battle Royale (100), Reload (40) and Blitz (50). Duos, Trios and Squads are still in the code but hidden from the menu. To change the player count, pick a mode, press Match settings on its card (or on the mode card at the bottom right), then pick how many players: quick buttons or the slider, from 2 up to 100, in steps of the team size. Each mode remembers its own count. The Battle Royale island is 1,520 m across with mountain ranges, cliff plateaus (a chest on each) and rolling hills; Reload and Blitz use smaller circles. With fewer than 20 players there are no off-screen eliminations, so the fights you see are the real ones.
- Crosshairs change with what you hold: Assault Rifle and Storm Rifle 4 lines, Burst Rifle an X, Pistol a T, SMG 4 dots, Minigun a dashed circle, Pump Shotgun a circle with ticks (it matches the pellet spread), Tactical Shotgun a dashed circle with diagonal ticks, Revolver and Final Shot Revolver a bar with a small ring, Slug Shotgun the same, Hunting Rifle and Marksman Rifle a long thin cross, Scoped / Anti-Shield / Tactical AR 4 lines, Auto Shotgun the dashed shotgun circle, Rush and Precision SMG 4 dots, Bolt Sniper a small ring (and a cross in the scope), Rocket Launcher a ring with drop marks, Pickaxe a circle, grenades a drop arc, heals a dot. The crosshair is dynamic, like Fortnite: it is tight when you stand still, opens a little when you walk, more when you sprint or slide, and the most when you are in the air (jumping or falling), and it closes again smoothly when you stop. Crouching and aiming make it smaller and shooting blooms it. It shows the real spread: shots land inside the lines, so standing still or crouching is the most accurate, and shots while jumping spread about 10 times wider.
- Lobby music: an original track generated live in the browser (no audio files), 112 BPM, with an intro, a groove part and a melody part. It plays in the lobby and on the end screen and fades out when a match starts. Turn it on or off with the Music button in the lobby or in Settings (Lobby music, Music volume).
- 34 outfits (9 of them from the Battle Pass, see below). Older ones: Shadow Ninja, Desert Scout, Sakura, Arctic Ops, Shark Diver, Cactus Kid (free), Astronaut (Level 2), Pumpkin Head (Level 3), Robo Unit (Level 4), Neon Runner (Level 5), Toxic Hazard (Level 6), Lava Lord (Level 8), Galaxy Walker (Level 10), Royal Knight (Level 12), Storm King (win a match), Golden Legend (win 3 matches). Pirate Captain is now free (the Pirate Token is gone). Each level is 1000 XP. The lobby shows the next outfit you can unlock, and the end screen tells you when you level up or unlock one.
- Bots wear the outfits too. Teammates have a blue marker over their heads instead of a blue shirt.
- Bus with balloon, freefall, glider with unlimited redeploy. In the air you only move when you push the stick or press a move key: with nothing pressed you fall straight down (no automatic forward drift). Bots spread out over the whole map when they drop.
- Map: the same island every match, so you can learn it. Five biomes:
  - Green Meadows (middle): green grass, flowers and mixed trees, with Neon Heights in the centre.
  - Frostlands (north-west): snow on the ground and roofs, snow-capped pines, log cabins, taller snowy hills, frozen lakes you can walk on and falling snow.
  - Sunscorch Dunes (north-east): sand, cacti, red rocks, big two-step rock mesas (a chest waits on top of each one), adobe houses with terracotta roofs, teal oasis water and blowing dust.
  - Ember Woods (south-west): orange, red and yellow trees, golden grass, pumpkins by the doors and falling leaves.
  - Murkwater Marsh (south-east): flat dark ground, many ponds with lily pads and reeds, dark wood houses, thicker green fog and fireflies.
  Each town's name fits its biome. The minimap and big map are coloured by biome and show the biome names, and the name of the biome shows under the minimap when you are not in a town.
- Named places:
  - Neon Heights (centre): a city with 8 buildings of 2 to 5 floors, stairs inside up to the roof, a chest on every floor and roof, neon signs, a plaza with a fountain, a street grid and parked cars.
  - Rustworks: a factory with a big hall, a catwalk with stairs, a conveyor, chimneys, silos, shipping containers and an office.
  - Stonewatch Keep: a castle on a hill with walls you can walk on (stairs up), 4 towers, a gate and a 3-floor keep in the middle.
  - Beacon Point: a striped lighthouse on the coast with a house next to it.
  - Gull Harbor: a long pier on the biggest lake, two boats and a boathouse.
  - Pump & Go and Pit Stop: gas stations with a shop along the long roads.
  - 22 towns with their own names (Owl Hill, Frostpine, Tumbleweed Ranch, Copper Gulch, Maple Hollow, Kettle Cove, Mossy Mill, Croakwater, Cedar Crossing and more), with houses, barns and towers.
  - Paved roads with shoulders, edge lines and a dashed centre line link every place. They curve around steep hills (never steeper than 14%), cross two rivers on bridges with railings, and have street lamps, guardrails on drops and town-name signs. About 95 drivable cars are parked along them, plus lakes, hills and mountain ranges.
- Place names: the big map shows every name (big places in yellow), the minimap shows roads and buildings, and the name of the place you are in shows under the minimap.
- Blitz is played in the middle of the island (Neon Heights, Gull Harbor and the towns next to them).
- Chests move: every chest spot has up to 3 other places nearby (another corner of the room, the other side of the roof), and each match picks one at random. Outdoor chests are put at new random spots every match. About 4 in 5 chests are somewhere else than in your last match. Chests are only placed inside the first storm circle, and small modes get extra chests (about 2 per player).
- Floor loot spawns on free ground or on building floors (about a third indoors), never under water or inside rocks. Items from a chest always land on the chest's side of the wall.
- Broken walls, furniture and trees are repaired when the next match starts.
- Speed: loot further than 120 units, chests further than 230 and parked cars further than 420 (or past the fog) are not drawn. In the city this cut the draw calls per frame from about 1,600 to 560, and in the marsh from about 3,500 to 270.
- Bullets hit instantly (hitscan), like Fortnite: the shot is checked along its whole path on the same frame, and a fast tracer line is drawn for looks. Only the Bolt Sniper, Hunting Rifle and Rocket Launcher still fly as real projectiles with travel time (and drop for the snipers). Shots go from your chest to where the crosshair points, out to about 420 units (snipers 260). Bots use instant bullets too, but they aim where you were a moment ago (a longer delay the further away you are), so running sideways or bouncing up and down (jumps, Bounce Pads) still makes them miss about as often as before. Shots work at point blank, crouched and looking straight down. Pump and Tactical pellets spread in an even oval around the crosshair. Shotgun damage numbers add up into one number per shot. Bullets that hit a build deal the gun's damage to it (at least 5), and walls and builds stop bullets.
- Storm: 7 moving circles. Damage is dealt once per second and rises as it closes: 1, 2, 4, 6, 8, 10, 12 per second. The next circle shows as a dashed white ring on the map. The last two circles are at least 10 and 6 units wide. When the camera is in the storm the whole screen turns purple and the storm wall fades (a tiny last circle used to look like a purple wedge behind you).
- No shield at spawn. Shield goes up to 100.
- Inventory: the pickaxe plus 5 item slots. Keys: 1 pickaxe, 2-6 slots (Fortnite's PC default, change them in Controls). The mouse wheel goes through all 6.
- Fall damage: up to about 3 walls (12 units) is free, then it rises fast. A fall can never eliminate you: a big fall leaves you on 1 health ("Big fall! 1 HP left"), and at 1 health falls do nothing more. It only takes health, not shield. Landing with the glider or skydiving is safe, and you can press Jump in the air to open the glider.
- Heals (tap Use once, switching slots cancels): Bandage +15 health (now up to 100, like the December 2026 change), Medkit +100 health, Small Shield Potion +20 shield, Shield Potion +65 shield (both up to 100), Jug (Reload pool) 10 seconds: +10 health and +10 shield together every second, so it always ends on 100 health and 100 shield, and it stops early if both are already full (a ring next to the crosshair shows the seconds left, and you can see the character drink it; bots drink their Jugs over time too, and stop when they see an enemy), Fizz Juice +75 over time, Heal Splash +20 health or shield, Pepper Splash +20 health or shield and 30% faster for 6 seconds, Shield Barrel (place it: +5 shield every half second for you and your team within about 5 units, for 10 seconds). Grenades and other throwables use the same button.
- Weapons: Pistol, Assault Rifle, Burst Rifle, SMG, Minigun, Pump Shotgun, Tactical Shotgun, Revolver, Hunting Rifle, Bolt Sniper, Rocket Launcher, Heavy Assault Rifle, Drum Gun, Double Barrel Shotgun, and the Exotic Storm Rifle. Shockwave Grenade (Zero Build pocket item): launches you into the air and knocks back anyone nearby, with no damage and no fall damage on that landing.
- New-season weapons (generic names, modelled on the December 2026 loot pool):
  - Scoped Assault Rifle: 27 rounds, 4 shots a second, zooms in further when you aim, 1.85x headshots.
  - Anti-Shield Rifle: very fast, low damage, 60% extra damage to shields.
  - Auto Shotgun: full auto, 12 shells, the magazine grows by 2 with every elimination (up to +12). Exotic version: every hit puts a shell back in the magazine.
  - Slug Shotgun: one heavy slug that breaks into 4 ricochet fragments when it hits. Exotic version: the fragments explode.
  - Rush SMG: fires about 60% faster for 1.6 seconds after you sprint.
  - Precision SMG: accurate and quiet, so bots do not hear your shots.
  - Final Shot Revolver: 5 rounds, the 5th one does 2.5x damage (gold tracer).
  - Marksman Rifle: semi-auto, heavy ammo, long zoom.
  - Tactical Assault Rifle (Reload): fast and accurate.
- New items: Sticky Grenade (sticks to the first enemy or surface, explodes after 1.8 s), Bounce Pad (throw it, step on it to fly up about 11 units, no fall damage on that landing, lasts 30 s), Wall Climbers (25 s: run into a wall to climb it), Shield Bubble (a dome that stops all bullets for 12 s; Blitz pocket item).
- Crouch: press Slide while standing still. You move slower (crouch-walk), your hitbox gets shorter, your camera drops and your spread is 30% smaller. Press it again, jump, sprint or start falling and you stand up. While moving, the same button still slides.
- Loot is rolled like Fortnite: first the rarity, then a weapon that exists at that rarity (Rocket Launcher and Minigun start at Rare), so the real odds match the tables below (checked by opening 40,000 chests per mode).
- Chests in Solo, Duos, Trios and Squads use the odds from your screenshot. Standard chest weapon: uncommon 71.5%, rare 26.5%, epic 1.4%, legendary 0.6%. Rare chests (blue glow, about 14% of chests): uncommon 18.1%, rare 65.6%, epic 11.4%, legendary 4.9%. Exotic: 0.369% (standard) and 0.685% (rare).
- Loot pools, updated to the newest season (December 2026, researched, see the CHANGELOG). Match settings lists every weapon, item and Exotic in the pool.
  - Battle Royale (Solo, Duos, Trios, Squads with Build): Scoped Assault Rifle, Anti-Shield Rifle, Assault Rifle, Auto Shotgun, Slug Shotgun, Pump Shotgun, Rush SMG, Precision SMG, Final Shot Revolver, Pistol, Marksman Rifle. Exotics: Auto Shotgun and Slug Shotgun. Heals: Bandages, Small Shield Potions, Shield Potions, Medkits, Fizz Juice, Heal Splash, Pepper Splash, Shield Barrel. Items: Sticky Grenades, Bounce Pads, Shockwave Grenades, Wall Climbers. No Jug, Rocket Launcher, Minigun or sniper.
  - Zero Build (any mode with the Zero Build switch): the same weapons; you start with a Common Pistol, one Small Shield Potion and two Shockwave Grenades. More shields and more mobility (Shockwave Grenades, Bounce Pads, Wall Climbers), no building materials, and falling never kills you (it can bring you down to 1 health).
  - Reload: every chest spawns, about 18% are rare chests. Classic weapons: Assault Rifle, Heavy and Tactical Assault Rifle, Burst Rifle, Pump, Tactical and Double Barrel Shotgun, Drum Gun, SMG, Revolver, Bolt Sniper, and the Exotic Storm Rifle (the Pistol, Hunting Rifle and Rocket Launcher were vaulted). Bounce Pads added. Higher rarity, more floor loot.
  - Blitz: you drop in with a Rare new-season weapon and a Shield Bubble. Every chest spawns, a quarter are rare chests, most weapons are rare, epic or legendary. The new guns, Wall Climbers, Sticky Grenades and Shield Bubbles; Bandages and Medkits; Exotics: Auto Shotgun, Slug Shotgun, Storm Rifle.
- Floor ammo matches the guns in the pool (no rockets in a pool without a launcher).
- Pickup fix: heals stack (bandages 15, small shields 6, shield potions 3, medkits 3) and if your bar is full you swap with the selected slot.
- Materials: Wood, Stone and Metal counted separately (max 999). Building costs 5. Pickaxe breaks house walls, furniture, rocks, trees, containers and cars and gives the matching material.
- Cars: 700 health, shown while driving. Bullets hit the car, not you. At 0 it explodes and hurts everyone nearby. Cars collide with other cars, walls, trees and builds, and slide along walls instead of sticking. Running someone over deals at most 30. Bots drive cars to reach the storm or far loot.
- No one-shots: damage to you is capped at 70 within any 0.3 seconds.
- Slide keeps your speed (no boost) and only speeds up downhill.
- Stuck fix: you are moved out automatically if you end up inside something, and the pause menu has an Unstuck button.
- Bots: harder aim, faster reactions, longer bursts, heal and shield up, build walls when hurt (not in Zero Build). Only some bots hunt other bots, so matches last longer.
- Look: characters, cars, chests, weapons and items have rounded edges and smooth shading; rocks are lumpy and round; pine trees, oaks, bushes and cacti are smooth shaded instead of faceted. Houses and builds stay square on purpose.
- Sound: the game sounds and lobby music are made live in the browser (no sound files). Sound starts at your first tap or key press (browsers only allow sound after a tap; on iPad and iPhone the finger lift counts). It also plays when the iPad or iPhone is in silent mode. Gunshots have a noise crack and a low thump, explosions a rumble, and a limiter keeps many shots at once from distorting. If you hear nothing: check Settings > Sound is on, the device volume, and tap the screen once.
- Graphics: made with three.js r187 and its official add-ons. A physically based sky (three.js Sky) with sun glow and high clouds that blends into each biome's fog at the horizon; lakes with real reflections of the world, moving waves and sun glints (three.js Water, on Ultra with effects on; marsh ponds, frozen lakes and lower settings use a lighter water); grass and trees that sway in the wind; an animated storm wall; colour management and tone mapping (lighting in linear light, Neutral tone mapper) for richer colours that keep their look in bright light. On High and Ultra the picture goes through EffectComposer: a glow on tracers, loot beams and the sun (UnrealBloomPass, filtered so lit sand, snow and outfits do not glow), OutputPass, a colour pass with a soft vignette, and SMAA edge smoothing. Turn the effects off in Settings (Glow, colour and water reflections) if your device gets slow.
- Realistic graphics (High and Ultra, on by default): every surface uses physically based materials lit by an environment map made from the sky; world-space surface detail with bump shading (plaster, bark, rock, ground, leaves) and darker contact shade where things meet the ground; a dense field of swaying grass blades around the player (meadows, forests and marsh, none on roads, under buildings or in snow); leafy tree crowns made of leaf-cluster cards with leaf-shaped shadows; pines with drooping branch tiers; and soft lit clouds. Grass and shadows reach about 500 m on Ultra (a far shadow cascade takes over past the sharp near shadows), characters wear a detailed ranger outfit, and parked cars come in five types (sedan, pickup, hatchback, SUV, sports coupe). Turn it off in Settings (Realistic graphics) and restart if your device gets slow.
- Stylized detail (High and Ultra, same setting): golden-hour sun with cool fill light, shaped characters with rim light, textured wood, brick and metal builds with a blueprint pop-in, detailed houses, city blocks, cars, guns and rocks, pebbles, and shader effects (light through leaves and grass, wind waves over grass, snow sparkle, lake-bed light patterns, desert heat haze), star muzzle flashes and impact dust.
- Settings: Graphics Low / Medium / High / Ultra (Ultra is the default), realistic graphics, shadows, glow, colour and water reflections (High and Ultra), auto sprint, damage numbers, bot difficulty, sound, lobby music and music volume.
- Battle Pass (lobby tab "Battle Pass", free): Season 1: Storm Surge, 50 tiers, 1000 XP per tier, tier 1 is unlocked at once. Every tier gives one reward: 9 outfits (Volt Rider, Coral Queen, Sky Pilot, Frost Warden, Midnight Fox, Circuit Breaker, Bloom Warden, Night Mage and Stormbreaker at tier 50), 6 headgear (Headphones, Party Hat, Bunny Ears, Sweatband, Wizard Hat, Flame Crown), 5 back bling (Shield Disc, Mini Jug, Guitar, Sword, Storm Cell), 6 emotes, 4 pickaxes, 6 weapon wraps, 5 glider colours, 2 glider styles (Saucer, Kite), 5 bullet trails and 2 outfit colours. Tap a tier to see it on your character in the lobby (Preview, or Play for emotes) and Equip it once it is unlocked. The lobby level box shows your tier and the next reward.
  - XP comes from matches (placement, eliminations, a win bonus and time played, plus 25 per chest opened and 40 per storm circle survived) and from quests.
  - Daily quests: 3 new ones every day (500 XP each), like "Eliminate 3 opponents", "Open 5 chests" or "Use 4 healing items". Season quests: 8 bigger goals (1,500 to 3,000 XP), like win a match, 25 eliminations, 40 chests, 5,000 damage, top 10 five times, 30 storm circles, drink 2 Jugs.
  - The end screen shows your new tier, quests done and rewards unlocked.
- Items in hand: your character holds the selected item: the pickaxe (with its style), the gun (with its wrap) or the heal. The pickaxe swings when you hit. With nothing in hand the arm hangs down.
- Emotes: press T or the Emote button. Hello There is free, the other 6 come from the Battle Pass. Moving, shooting, jumping or switching slots stops the emote.
- Pickaxes and weapon wraps: pick them in the Locker (Pickaxe, Weapon wrap rows). Wraps colour every gun you hold.
- Saving: settings, outfits, controls, HUD layout, stats, level and wins are saved in the browser and, when the game runs as the claude.ai artifact and you are signed in, also to your account (on Vercel it is saved in the browser only), so they survive game updates.

## Known limits
- Tested with headless game tests and in a desktop browser with software graphics, not on a real iPad. If Ultra is slow on your device, pick High or Medium in Settings, or turn off Glow, colour and water reflections.
- Sound on iPad and iPhone was fixed for how Safari works, but could not be tried on a real device here.
- The game does not use Fortnite's name, bus design or logos, since it is a separate game.
