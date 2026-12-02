# Architecture

The design here holds in any engine. §10 maps it onto the recommended stack and the two alternatives.

## 1. The one rule

**Build what tests can check. Buy what only eyes can check.**

You asked for a plan that is technically hard to build, and you have ten hours a week. Both are honoured by being selective. The hard, original engineering goes into systems that are unique to this game and that an agent can verify by running tests. Problems that are already solved, and whose quality only a person looking at a screen can judge, are bought or borrowed.

| Showpieces: built, and deliberately ambitious | Boring on purpose: bought or standard |
|---|---|
| World generation from geology, with self-scoring views | Ocean renderer |
| Fish ecology with chaos taint | Network transport and replication library |
| Weather that drives wind, waves, cloud and fog from one simulation | Physics engine |
| The chaos director | UI framework |
| Movement on the deck of a moving boat | Audio engine, voice capture |
| The socket graph and replicated pixel paint | Save-file format |
| Sky, cloud and storm renderer driven by the weather simulation | Steam integration |

## 2. Shape

```
┌──────────────────────────────────────────────────────────────┐
│ CORE  (plain library, no engine, runs anywhere, fully tested) │
│ world generation · wave model · buoyancy maths · ecology      │
│ weather · chaos director · items and stats · fishing rules    │
│ economy · saves · designs · data schemas · bots               │
└───────────────▲───────────────────────────────▲──────────────┘
                │                               │
┌───────────────┴──────────────┐ ┌──────────────┴───────────────┐
│ SERVER SHELL                 │ │ CLIENT SHELL                  │
│ physics · replication        │ │ rendering · input · audio · UI│
│ Steam sockets · world file   │ │ prediction · Steam · voice    │
└──────────────────────────────┘ └───────────────────────────────┘
        one process when a player hosts; separate when dedicated

TOOLS: world generator CLI · asset conformer · bot runner · screenshot harness
```

The core is most of the game's logic. It never references the engine, so an agent can build and test it from any terminal, and it survives a change of engine.

## 3. The simulation

### 3.1 Time

| Clock | Rate | Drives |
|---|---|---|
| Simulation step | 50 per second, fixed | Boats, characters, fishing |
| Network send | 20 per second | Replication; clients display about 100 ms in the past |
| Director, ecology | 1 per second | Events, populations |
| Weather | Every 5 seconds | Wind, sea state, cloud, fog |
| World day | About 40 real minutes, to be tuned | Light, fish activity |

### 3.2 The world package

The host generates the world once and writes a package: height and depth maps, biome and habitat maps, water bodies, sites, networks, scatter seeds and the chart. It is identified by a hash. Clients download it on first join and cache it. See `../design/worlds.md`.

### 3.3 Waves: two bands

The server has to know the height of the sea under every hull, and a dedicated server has no graphics card. Clients have to draw the same sea the server is floating boats on. One model serves both.

| Band | What it is | Who computes it | Affects gameplay |
|---|---|---|---|
| **Swell** | About 24 long waves, generated from the local sea state by a fixed recipe | Server and every client, on the CPU, from the same formula | Yes |
| **Chop** | Fine detail shorter than a skiff: ripples, small crests, foam | The ocean renderer, on the GPU | No |

- **Sea state** is a coarse map (cells of about 250 m) of wave height, direction and period. The weather simulation writes it; a precomputed shelter map damps it inside fjords and behind islands; shallow water damps it near shore.
- **The swell is injected into the ocean renderer** as its large-scale displacement, so what the player sees under the boat is what the server computed, to within centimetres.
- **Set-piece waves** (a rogue wave, a calving wave, the seiche) are individual travelling waves, replicated as objects and added to the swell.
- Cost on the server at sixteen boats is roughly 1.4 million wave evaluations a second, which is negligible.

Because the swell is ours and the renderer only draws it, the renderer can be replaced without touching gameplay.

### 3.4 Boats

A boat is one rigid body in the physics engine. The core supplies the forces:

- **Buoyancy** at 12 to 32 probe points per hull, from how deep each sits below the swell.
- **Drag**, **thrust** at the propeller, **rudder** and **keel** forces.
- **Flooding.** Each hull has two to six compartments. A hole leaks in proportion to its size and depth. Water adds weight where it sits, so a boat lists before it sinks. Bailing and patching work against it.

Boats are simulated on the server and shown slightly in the past on clients. Boats are heavy and respond slowly, so a tenth of a second of lag at the helm is not felt, provided engine sound and a little cosmetic lean respond instantly.

### 3.5 People on boats: deck space

This is the hardest problem in the game, and the design avoids it more than it solves it.

- Each boat keeps a **second, motionless copy** of its deck collision. Crew are simulated against that copy, as if the boat were dry land.
- **Gravity is rotated** into that space, so when the real boat rolls, people slide.
- A character's position is stored **relative to the deck**. Your own character is simulated on your machine with no delay. Everyone else's is shown relative to the same deck.
- **Changing frames** (boarding, stepping onto a dock, going overboard) converts position and velocity between the deck and the world. The client proposes the change and the server accepts it if it is plausible.

Why this works: a position relative to the deck does not depend on where the deck is. The boat can lag, stutter or be corrected, and nobody on it moves relative to it. The classic failure, in which a predicted character fights a corrected platform, cannot occur.

What remains hard, and is tested first in M0: collisions between a character on one boat and a second boat alongside, jumping between two moving boats, and being hit by a wave or a swinging boom.

### 3.6 Fishing

The server rolls the bite from the ecology: species, size, genes and a seed. The client plays the skill game. The server checks that the reported result is plausible for that fish and awards it.

### 3.7 Ecology

A grid of about 100 m cells holds biomass per species. Each second, populations grow toward a habitat-dependent capacity, predators eat prey, catches are removed, and a little biomass moves between neighbours. Chaos exposure accumulates as taint and raises the mutant share. The whole state is a few hundred thousand numbers, and it is saved with the world.

### 3.8 Weather

A coarse grid (64 × 64) carries pressure, wind, humidity, temperature, cloud and rain. Fronts and storm cells are objects that move across it and stir it. A player's personal storm is a cell tied to that player.

The same field feeds everything: wind sets the sea state, cloud cover and type feed the sky renderer, humidity and temperature make fog, and the director reads it to decide what is plausible. It is replicated as small keyframes every few seconds.

### 3.9 Chaos director

Reads every player's dial and position, computes the local chaos level, tracks intensity per cluster of players, and spends a budget on event cards. Cards are data files with conditions and effects. Its pacing can be tested without graphics: simulate ten hours and assert how many events of each kind occurred.

### 3.10 Items and designs

The socket graph, the stat pipeline and paint storage (`../design/customization.md`) are core code. A design is a content-addressed blob of a palette and an indexed image.

## 4. Multiplayer

### 4.1 Who decides what

| Thing | Decided by | What others receive |
|---|---|---|
| Boats | Server | Position and rotation, shown about 100 ms in the past |
| Your character | Your own machine, in the frame you stand in; the server checks speed and frame changes | Position relative to that frame |
| Fish and schools | Server | A school as a centre and a seed; individuals are drawn locally |
| Bites, catches, loot, money, trades | Server | Events |
| Weather, chaos events | Server | Keyframes and events |
| Waves | The shared formula | Nothing; only the sea state is sent |
| Paint designs | The owner's save file | Fetched by hash when first seen |
| Voice | The speaker | Relayed by the server to the nearest listeners |

**On cheating.** Movement is trusted and sanity-checked. Money and items are server-owned inside a world. Portable characters are not protected. This matches the trust model you chose and avoids spending effort where it cannot pay off.

### 4.2 Budgets

| Budget | Target |
|---|---|
| Download per client | About 100 kbit/s typical, 256 kbit/s peak |
| Host upload at 16 players | About 2 Mbit/s, capped at 4 |
| Voice | Nearest 8 talkers within 60 m, plus the radio |
| Relevance | 500 m grid, plus everything on your boat, plus boats and storms for radar |
| Minimum host | 6-core CPU, 16 GB RAM, 10 Mbit/s upload |

A player-hosted world runs the server inside the host's game, and the world pauses when the host leaves. A dedicated server is the same code without graphics. There is no host migration.

### 4.3 Saves

- **Character file** on the player's machine and in Steam Cloud: licences, money, inventory, designs, houseboat, collection.
- **World file** on the host: seed and package hash, ecology, taint, placed traps, records, crews, stalls, rules.
- Both are versioned, with tested upgrade steps and rolling backups.

## 5. Rendering

### 5.1 The art rule

**Elements are HD. Things are PS1.**

- *Elements:* water, sky, cloud, fog, rain, snow, ice, light, terrain and rock.
- *Things:* people, fish, birds, boats, buildings, trees and props.

The risk is that the two read as mismatched assets, not as a style. That is why a look test is one of the five M0 exit criteria and happens before anything else is built.

### 5.2 Elements

| Element | Approach |
|---|---|
| Ocean | Bought renderer drawing our swell, with its own chop and foam. Colour and clarity are set per map: black-green fjord, steel lake, turquoise lagoon. Water is cut out of hull interiors, and flooding shows as a rising level inside. |
| Sky | Custom. Physically based atmosphere; volumetric cloud shaped by the weather field; fog; rain, snow and lightning; aurora on the fjord. |
| Terrain | Height tiles from the world package. Material chosen by slope, height and biome; rock on steep faces; snow and wetness respond to weather. |
| Light | Sun and moon with cascaded shadows; ambient light from the sky. |

### 5.3 Things

One material does all of it:

- vertices snapped to a coarse virtual grid, giving the PlayStation wobble, with the strength as an art dial;
- optional affine texture warp;
- unfiltered, low-resolution, **16-colour indexed textures** with a per-object palette;
- simple vertex lighting, but receiving real shadows and real fog so things sit in the world.

Indexed textures are the technical heart of customization. Recolouring is a palette swap and costs nothing. A painted part is an index image of a few kilobytes. Thousands of objects sharing a mesh still draw in one batch.

Known trap: vertex snapping shimmers under temporal anti-aliasing unless motion vectors include the snap. It is on the look-test list.

### 5.4 Frame budget

Targets for a Steam Deck at 30 frames per second (33 ms). Desktop targets are the same shares of 16.6 ms on stronger hardware.

| Part | Budget |
|---|---|
| Ocean | 4 ms |
| Terrain | 3 ms |
| Sky, cloud, fog | 5 ms |
| Things | 3 ms |
| Shadows | 4 ms |
| Post-processing and upscaling | 3 ms |
| UI | 1 ms |
| Simulation and networking (CPU) | 4 ms |
| Headroom | 6 ms |

These are budgets, not measurements. M0 measures them.

### 5.5 Chaos on screen

Colour grading, weather and lighting carry most of it. At the top tiers, patches of the HD world are drawn with the PS1 material: the sea goes flat-shaded and warps. The two-style pipeline makes that nearly free.

## 6. World generator

A command-line tool in the core. Given an archetype and a seed it runs the twelve stages in `../design/worlds.md`, writes the package, a metrics file and preview images, and exits non-zero if any check fails. It needs no graphics card, so a dedicated server can generate worlds. Target: under three minutes on a six-core machine.

## 7. Content pipeline

- **Data** (species, parts, events, recipes, archetypes) is text, validated against schemas in CI.
- **Meshes** come from generators or code, then pass the conformer, which enforces the budgets in `../design/customization.md` §8 or rejects them.
- **Textures** are reduced to indexed images with palettes.
- **Animation** is one shared skeleton and one library; fish swim by vertex animation.
- **Strings** are keyed for translation from the first day.

## 8. UI

Text-defined UI throughout, designed for a gamepad first. Screens: lobby and world settings, HUD, inventory and hold, assembly bench, paint booth, shop, trade, licences, encyclopedia, chart, tournament board, photo mode, moderation. Boat instruments (sonar, radar, radio, chartplotter) are low-resolution screens drawn into the world, which is where the retro look and the gameplay meet.

## 9. Testing and observability

| # | Layer | Example | Runs |
|---|---|---|---|
| 1 | Unit and property tests | Stat pipeline; save upgrade round-trips | Anywhere, every change |
| 2 | Simulation scenarios | "Biomass is conserved over a day." "A boat with three holes sinks in 90 to 150 seconds." "Tier 5 yields 4 to 8 events an hour." | Anywhere |
| 3 | World checks | Generate 50 seeds; every pipeline check passes | Anywhere |
| 4 | Data checks | Every file matches its schema; every asset is within budget | Anywhere |
| 5 | Engine tests | Host and clients in one process; deck-walk under simulated lag and loss | Your PC or a build server |
| 6 | Pictures | Fixed shots rendered each build and compared with approved references | Your PC |
| 7 | Soak and performance | 16 bots for two hours; frame times at Deck settings; bandwidth; memory | Your PC and a Deck |

Also: a bug-report key that saves a screenshot, the last minute of state and input, and the logs; a metrics overlay; structured server logs.

## 10. Stack

| Role | Unity (recommended) | Godot (fallback) | Bevy (challenger) |
|---|---|---|---|
| Engine | Unity 6 LTS, URP | Godot 4, Forward+ | Bevy 0.20.1, pinned |
| Core language | C# library targeting .NET Standard 2.1 | The same library | Rust crates |
| Ocean | Crest 5 drawing our swell | Community FFT ocean drawing our swell | Custom |
| Terrain | Built-in terrain tiles | Terrain3D | Custom |
| Sky, cloud, fog | Custom render features | Built-in fog; custom cloud and atmosphere | Built-in atmosphere and fog; custom cloud |
| Netcode | FishNet (or Netcode for GameObjects) over Steam sockets | Built-in multiplayer with GodotSteam | lightyear 0.31 |
| Physics | Built in; one local physics scene per boat for deck space | Jolt, built in | avian3d 0.8 |
| UI | UI Toolkit | Control nodes | bevy_ui; egui for tools |
| Voice | Steam voice, relayed | Steam voice, relayed | Steam voice; custom playback |
| Agent tooling | Official Claude Code plugin and Unity CLI | Community servers; headless tests | cargo; bevy_brp_mcp |
| Where agents can run it | Core anywhere; shell on your PC | Anywhere | Anywhere |

## 11. What M0 must find out

1. Does deck space hold up with two boats alongside and people jumping between them under lag?
2. Can the bought ocean draw our swell exactly, and cut water out of a hull?
3. Does the art rule look intentional in one frame, and does it survive motion and anti-aliasing?
4. Does an 8 × 8 km generated fjord hit the frame budget at Deck settings?
5. Can agents run layers 5 to 7 on your PC overnight without you?

Each maps to an exit test in `../roadmap.md`.
