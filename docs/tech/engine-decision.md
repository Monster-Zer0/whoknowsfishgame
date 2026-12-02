# Engine decision

Researched 2026-12-01. Versions and ecosystems move; re-check before committing.

## 1. Verdict

**Unity 6 LTS on its Universal Render Pipeline, with a bought ocean (Crest), wrapped around a game core written as a plain C# library that does not know Unity exists.**

- **Fallback:** Godot 4 with C#. The same core runs in it unchanged.
- **Challenger:** Bevy, if working from a terminal alone matters more to you than time. §9 says how to test that honestly.
- **Rejected:** Unreal.

This goes against your starting instinct, and you asked me to be hard on the ideas. The short version: Bevy is the engine an agent can *operate* best and the engine that gives *this game* the least. Your north star is a beautiful sea, and Bevy has no water, no terrain, no clouds and no world streaming. All of it would be custom rendering code that only a human eye can judge, and you have ten hours a week of human eye.

What Unity costs you: the engine half of the work has to run on your own PC, not in a cloud session like this one. §6 covers that.

## 2. What the choice has to serve

These come from your answers, and the weights are my judgment.

| # | Criterion | Weight | Because you said |
|---|---|---|---|
| 1 | Mature water, terrain and sky | 20 | The north star is a big beautiful world, and visual quality is the thing your scarce hours must judge |
| 2 | Multiplayer with boats | 15 | 8–16 players, walk freely on deck, player-hosted and dedicated |
| 3 | The model knows the engine, and the engine holds still | 15 | You direct; agents write nearly everything |
| 4 | Agents can build, run and check their work without you | 15 | Ten hours a week |
| 5 | The language catches mistakes before the game runs | 10 | Nobody will read most of the code |
| 6 | UI, animation, and tools for you to look and tweak | 10 | Customization-heavy game; you are not a programmer |
| 7 | Proof: similar games shipped by tiny teams | 10 | Solo, small budget |
| 8 | Cost, licence and vendor risk | 5 | $2k–$10k; premium game |

Consoles and an artist-friendly level editor are *not* on the list. You target PC and Steam Deck, and your worlds are procedural. Those are Bevy's two best-known weaknesses, and neither counts against it here.

## 3. Your premise, examined

You said Bevy is one of the most LLM-friendly engines. That is two claims, and only one is true.

| | True for Bevy? | Evidence |
|---|---|---|
| **An agent can operate it.** Everything is code and text; build, test and run from a terminal; the compiler rejects most mistakes. | Yes, best of the four | A community tool lets an agent query the running game, inject input and take screenshots. The whole server, physics included, runs inside ordinary tests. |
| **The model knows it.** The API it remembers is the API that exists. | No, worst of the four | Each release in the last year carried 64 to 117 breaking changes. Version 0.19 removed the render graph; 0.20 replaced the shader language. Both postdate most training data. There is no official documentation for agents. |

Two more facts bear on it. Unity now ships an official plugin for Claude Code, bundling engine skills, a command-line tool and live editor control (announced 9 September 2026). And Bevy's own contribution policy does not accept AI-authored commits, so an engine fix written by your agents stays in your private fork.

## 4. What each engine gives this game

| Hard part | Bevy 0.20 | Godot 4.7 | Unity 6 (URP) | Unreal 5.8 |
|---|---|---|---|---|
| Ocean and buoyancy | Nothing usable; build it | Community GPU oceans; server-side waves are yours to write | Crest: mature, bought | Built in, still experimental |
| Terrain and big worlds | Nothing; build it | Terrain3D plugin | Built-in terrain | Built in |
| Sky, clouds, fog | Atmosphere and fog built in; clouds are yours | Fog built in; rest is yours | Yours to write, or bought | Built in |
| Netcode | lightyear: full-featured, one maintainer, six breaking releases in 2026 | Basic replication; prediction via a plugin | FishNet or first-party netcode; dedicated-server target | Best in class |
| Walking on a moving boat | No documented solution | No documented pattern | Official example of characters on moving bodies | Built in; forum reports of jitter |
| UI | Weakest | Excellent | Strong, and text-based | Strong, but binary files |
| Editor for you | None | Yes | Yes | Yes |
| Where agents can run it | Anywhere | Anywhere (screenshots need a virtual display) | Your PC or a build server | Your PC; slow loop |
| Model knowledge | Stale | Good | Deepest | Good for C++, blind to Blueprints |
| Shipped proof | No 3D server-authoritative multiplayer game found | Webfishing (one developer, lobbies of 12) | Valheim, Raft, Sailwind, Dredge, How to Fish | Sea of Thieves, Windrose: large teams |
| Cost | Free | Free | Free under $200k revenue; Crest $240 | 5% above $1M |

## 5. Scorecard

Scores are 0 to 5; totals are out of 100.

| Criterion | Weight | Bevy | Godot | Unity | Unreal |
|---|---|---|---|---|---|
| Water, terrain, sky | 20 | 1 | 3 | 4 | 5 |
| Multiplayer with boats | 15 | 3 | 2 | 4 | 5 |
| Model knows it; it holds still | 15 | 1 | 4 | 5 | 4 |
| Agents run and check without you | 15 | 5 | 4 | 3 | 1 |
| Language catches mistakes | 10 | 5 | 3 | 4 | 2 |
| UI, animation, your tools | 10 | 2 | 5 | 5 | 4 |
| Proof | 10 | 1 | 3 | 5 | 2 |
| Cost and vendor | 5 | 5 | 5 | 3 | 3 |
| **Total** | **100** | **52** | **69** | **83** | **69** |

A scorecard can be made to say anything, so I tried to break this one. With half of all weight moved onto the two rows Bevy wins, Unity still led (78 to 69). Bevy overtakes Unity only if, on top of that, agents may never run on your PC, and then Godot edges Bevy (70 to 69).

## 6. The case for Unity, and the case against

**For.**

1. **The sea already exists.** Crest is years of specialist work on exactly the thing that fills most of every frame in this game. Sailwind, a one-person sailing game, shipped on it.
2. **The genre has been shipped on it by teams your size.** How to Fish (reportedly a two-person team; co-op for up to eight; released 20 August 2026) reached a million players in two days. Valheim is the closest structural match to your design: procedural world, low-resolution assets under modern lighting, boats, ten players, portable characters, player-hosted and dedicated servers. It began as a solo project in 2017 and reached Early Access in 2021 with five people.
3. **The model knows it best**, and C# is checked before the game runs.
4. **You get an editor.** For a director who does not code, being able to press Play, fly around and move a slider is worth a great deal.
5. **Hiring later is easy.** It is the largest talent pool in games.

**Against, and what the plan does about it.**

| Weakness | Mitigation |
|---|---|
| The editor must run on your PC. A cloud session cannot open the project. | Split the work (§10). Everything in the core runs anywhere. Only the engine shell needs your machine, and it can work overnight. |
| Scenes and prefabs are fragile files that agents corrupt when they edit them as text. | Code-first Unity: one bootstrap scene, everything else created from code and data. Agents never hand-edit engine files. |
| Unity is mid-transition: Unity 7 is due in 2027, and Unity describes its high-end pipeline as winding down. | Build on URP, the pipeline that survives. Pin one LTS version until Early Access. |
| Vendor risk: pricing changed in January 2026, and the 2023 fee episode is remembered. | The core is plain C#, so it moves to Godot without a rewrite. That is the fallback's whole purpose. |
| The ocean is a paid third-party asset with one small vendor behind it. | It is $240, and our own swell model sits underneath it (see `architecture.md` §3.3), so replacing the renderer later does not touch gameplay. |
| Less of the technology is yours. | The parts unique to this game (world generation, ecology, weather, chaos, deck movement, customization) are all yours and all hard. |

## 7. Why not the others

**Bevy.** Version 0.20.1 (28 October 2026) has good atmosphere, fog, reflections and GPU-driven rendering. It has no water, volumetric clouds, terrain, world streaming, inverse kinematics, networking or editor. The best netcode library, lightyear 0.31, is feature-rich but has one maintainer, had six breaking releases in 2026, and was rebuilt on a different core in June. No physics library has buoyancy. I found no shipped 3D multiplayer game with an authoritative server. Every one of those gaps is something to build, and every one needs your eyes.

**Godot.** A real contender, and the fallback. Scenes are text, the toolchain is tiny, it runs anywhere, it is free, and the retro look is its home turf. Webfishing proves the genre at lobby scale. But ocean, terrain, prediction and deck movement are all plugins or yours to write, the rendering ceiling is lower, and nothing shipped on it matches an 8 km world with sixteen players on boats.

**Unreal.** Nearly every hard part is in the box. But levels, Blueprints, materials, animation graphs and UI are binary files an agent cannot read, the build loop takes minutes, it is heavy on a Steam Deck, and 5.8 is reported to be the last UE5 release before UE6. It removes the premise of agent-driven solo development.

## 8. What would change the verdict

| If… | Then |
|---|---|
| You will not run agents on your own PC, ever | Godot |
| Owning the technology in Rust is itself a goal, and the calendar is not | Bevy |
| The M0 slice fails on Unity (see `../roadmap.md`) | Godot, keeping the core |
| Unity changes terms in a way that hurts a game this size | Godot, keeping the core |
| A team of Unreal specialists joins | Reconsider Unreal |
| Consoles become a requirement | Unity stays; Bevy and Godot get worse |

## 9. If you still want Bevy

Do not argue with me; test it. Agent time is cheap and your time is not, so let agents attempt the M0 slice in Bevy in the cloud while the Unity slice proceeds on your PC. It costs about three weeks of agent work and three hours of yours to compare them side by side.

**Pin this stack** (all confirmed to resolve together on 2026-12-01; nothing compiled):

| Role | Crate |
|---|---|
| Engine | bevy 0.20.1 |
| Netcode | lightyear 0.31.0 (brings bevy_replicon and Steam sockets) |
| Physics | avian3d 0.8.0 |
| Character controller | bevy_ahoy 0.3.0 or bevy-tnua 0.33 |
| Input, audio | bevy_enhanced_input 0.27, bevy_seedling 0.9 |
| Agent tooling | bevy_brp_mcp / bevy_brp_extras 0.24 |
| Water, terrain, clouds, streaming | Custom |

**Rules.** Stay on 0.20 until the first public playtest; upgrade at most twice a year, only after lightyear and avian have caught up. Keep version-pinned docs available to every agent session. Budget for carrying your own forks.

**Bevy passes** only if, within the same time box, it matches Unity on the five M0 exit tests in `../roadmap.md`, and the sea in particular is not visibly worse. If it does, its advantages (terminal-only work, a stricter language, no vendor) would justify switching. I do not expect it to pass on the sea.

## 10. Rules that hold whichever engine wins

1. **The game is the core; the engine is a shell.** World generation, waves, ecology, weather, chaos, items, fishing rules, economy and saves live in a library with no engine references, tested from a terminal.
2. **Code-first.** No hand-placed scenes, no references wired in an inspector, no visual-graph assets where text will do.
3. **Data is text.** Species, parts, events and recipes are files an agent can write and a test can validate.
4. **Pin everything.** Engine, packages and tools change only at milestone boundaries.
5. **Buy what only eyes can check; build what tests can check.**

## 11. Sources and confidence

I checked these myself on 2026-12-01:

- Bevy 0.20.1, lightyear 0.31.0, avian3d 0.8.0, bevy_replicon 0.45.9: versions and dates from the [crates.io](https://crates.io/crates/bevy) API.
- How to Fish: [GamesRadar](https://www.gamesradar.com/games/co-op/latest-steam-lottery-winner-how-to-fish-sells-1-million-copies-in-2-days-yes-well-be-adding-more-content/), [GamesRadar on peak players](https://www.gamesradar.com/games/co-op/amid-the-friendslop-renaissance-usd5-co-op-fishing-game-hits-370-000-peak-players-on-steam-in-5-days/). The developer's own figure is a million *players*; reports of copies sold and of the peak (268,000 to 370,000) vary by date and outlet.
- Unity's Claude Code plugin: [Unity blog](https://unity.com/blog/unity-plugin-for-claude-code). Whether it works without an open editor is not confirmed.
- Crest 5: [Asset Store listing](https://assetstore.unity.com/packages/tools/particles-effects/crest-water-5-oceans-rivers-lakes-268614). Price seen at $240, and at $120 on sale. **Not confirmed:** that it supplies wave heights on a server with no graphics card, and that it can cut the water out of a hull interior. Both are M0 tests.
- Characters on moving bodies: the [Netcode for GameObjects example](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/tree/develop-2.0.0/Examples/CharacterControllerMovingBodies).
- Valheim: [Wikipedia](https://en.wikipedia.org/wiki/Valheim), [Iron Gate press page](https://www.valheimgame.com/press).
- Unity's render pipelines: [strategy post](https://unity.com/topics/render-pipelines-strategy-for-2026). Sources disagree on whether and when the high-end pipeline is removed. The plan avoids depending on the answer.

The rest comes from two research passes run for this plan. Their limits:

- **Bevy.** The engine's website, documentation site and GitHub pages were blocked in this environment. Facts came from the website's source repository, cloned code, and crates.io. Anything that depended on issue trackers is unverified, including whether anyone has solved characters on moving platforms.
- **Alternatives.** Official Godot, Unreal and Unity forum pages were blocked, so much of it rests on search extracts and press. Agent benchmark figures (GameDevBench, UnityBench, CEGame-Bench) use different tasks and are not comparable across engines; one of them reports that the same game scores higher on engines that check more before play.
- Further links: [Bevy 0.20 notes](https://bevy.org/news/bevy-0-20/), [lightyear](https://github.com/cBournhonesque/lightyear), [avian](https://github.com/avianphysics/avian), [bevy_brp](https://github.com/natepiano/bevy_brp), [Bevy AI policy](https://bevy.org/learn/contribute/policies/ai/), [Godot 4.7](https://godotengine.org/releases/4.7/), [Terrain3D](https://github.com/TokisanGames/Terrain3D), [netfox](https://github.com/foxssake/netfox), [Unreal 5.8 notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes), [FishNet](https://assetstore.unity.com/packages/tools/network/fishnet-networking-evolved-207815), [CEGame-Bench](https://arxiv.org/abs/2610.26098).
