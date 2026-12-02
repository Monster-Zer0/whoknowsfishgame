# The plan

Written 2026-12-02 from a 44-question planning interview. The 43 decisions that came out of it are recorded in [decisions.md](decisions.md). This page is the summary; the linked docs carry the detail.

You asked for three things: an ambitious plan, a plan that is hard on your ideas, and one that is technically hard to build. The first and third are in the design and architecture docs. The second is the section called "Where I pushed back", and it is the part most worth reading.

## The game

**Sea of Thieves, with rods.** Crews of friends take boats they built and painted themselves out across a huge, beautiful, procedurally generated sea. The sea, sky and land look modern. Everything that floats or walks looks like it escaped from a 1998 PlayStation. Every angler carries a personal chaos dial, and whatever they dialled up arrives for everyone standing near them.

| Pillar | In one line |
|---|---|
| The sea is the star | Voyages matter, and every hour and weather state is worth a screenshot |
| One deck, many idiots | Boats are shared spaces with jobs, and things go wrong in funny ways |
| You signed the waiver | Chaos is chosen, worn visibly, and brought with you |
| Arcade hands, real fish | Quick skill games; real species; knowledge decides where and when |
| Everything is yours | Every rod, boat, outfit and houseboat is assembled and painted by you |

## Four verdicts

1. **The calendar.** Twelve months at ten hours a week buys a public playtest of one map, not Early Access. My estimate for Early Access is month 18 to 24. → [roadmap.md](roadmap.md)
2. **The engine.** Not Bevy. Unity, with a bought ocean, around a core that does not depend on Unity. Godot is the fallback. → [tech/engine-decision.md](tech/engine-decision.md)
3. **The first map.** The fjord. It delivers the most beauty for the least content. → [design/worlds.md](design/worlds.md)
4. **The first step.** Six weeks proving the five things most likely to kill the project, before any content is made. → [roadmap.md](roadmap.md), M0

## Where I pushed back

### 1. Twelve months does not buy this game

You have about 520 hours in the next year. Valheim is the closest precedent to your design, and it took from 2017 to 2021, starting solo and ending with five people. Agents write code quickly. They cannot play, look or decide for you, and everything about beauty and feel waits on your ten hours. The roadmap gives a recommended baseline (playtest at month 12) and an honest version of the one where your date holds, with what it would have to leave out.

### 2. Bevy is the wrong engine for this game

It is the engine an agent can operate best and the one that gives this game the least. It has no water, terrain, clouds or world streaming. Its best netcode library has one maintainer and had six breaking releases this year. Its API changes faster than any model's training. Nothing like this game has shipped on it. Your north star is a beautiful sea, and you would be asking agents to invent one while you judge it in ten hours a week.

On Unity that sea can be bought for $240. Unity has shipped this genre repeatedly with teams your size, and it is the engine the model knows best. The price is that engine work runs on your PC, not in the cloud. If you still want Bevy, there is a cheap way to test it.

### 3. "Fully procedural" fights "beautiful"

Procedural worlds default to bland. The generator therefore has five obligations: terrain from simulated geology, guaranteed landmarks, self-scored views, validated playability, and a list of featured seeds a human has approved. → [design/worlds.md](design/worlds.md) §1

### 4. Your chaos choices add up to a griefing machine

Per-player chaos, full spillover, haul loss and PvP together let one veteran parked at the harbor mouth ruin every newcomer's evening, even with PvP off. I kept your choices and added three guardrails: the storm is visible from three times its reach, harbors are sanctuaries, and hosts have tools. → [design/game-design.md](design/game-design.md) §4.6

### 5. Portable saves cannot carry an economy

A character saved on the player's machine can be edited. That is fine at friends scale. It rules out global leaderboards and means trading can never carry real stakes. Records and markets are per world, and hosts can require world-bound characters. → [design/game-design.md](design/game-design.md) §11

### 6. "Customizable everything" is five systems

Built separately they would consume the project. The plan builds one socket system, one stat pipeline and one tiny paint format, and uses them for rods, boats, clothes, houseboats and even fish mutations. → [design/customization.md](design/customization.md)

### 7. An HD world with PS1 actors can look like a mistake

The rule is: elements are HD, things are PS1. Whether that reads as a style or as mismatched assets cannot be settled on paper, so one approved frame is an exit test of the first milestone. → [tech/architecture.md](tech/architecture.md) §5.1

### 8. Arcade fishing can waste the world

If fish bite anywhere and fights are quick, nobody leaves the dock. So the depth goes into finding fish. A real ecology puts them in real places, moves them when they are overfished, and makes travel the skill. → [design/game-design.md](design/game-design.md) §5.1

### 9. Three maps is one map and two expansions

Each map needs systems the others do not: a city and ship traffic for the lake; clear shallow water, reefs and dense vegetation for the archipelago. Only the fjord is in the first release. → [design/worlds.md](design/worlds.md) §5

### 10. Spend "technically hard" where players can see it

The ambitious engineering goes into world generation, ecology, weather, the chaos director, movement on a moving deck, and customization. The ocean renderer and the network library are bought or standard, because the impressive version of those already exists. → [tech/architecture.md](tech/architecture.md) §1

### 11. Generated art has costs to price in

Steam requires disclosure. Part of the audience is hostile to it. Animation is where generators are weakest. Copyright in generated assets is unsettled. The plan leans on the PS1 style to hide the seams and budgets for a human illustrator on the store art. → [roadmap.md](roadmap.md) §6–7

### 12. "Fish Strippers" should not be the title

As a venue it is a good joke. As the name of a teen-safe game it invites adult-content filters and tells buyers the wrong thing about what they are getting. Keep it as the club; ship under another name; choose it before the Steam page goes up.

### 13. The market moved while you were planning

How to Fish, a $5 chaotic co-op fishing game, launched in August 2026 and passed a million players in two days. Demand is proven, and the cheap chaotic slot is taken. Your difference has to be the place, the boats and the gear, which is where your north star already points. → [roadmap.md](roadmap.md) §7

### Smaller flags

- **Solo will be the quieter game.** No rivals and no story, by your choice.
- **Moderation is a launch requirement.** Painted textures and open voice in a teen-safe game demand it.
- **A player-hosted world runs on the host's machine and upload.** There is a stated minimum, and a dedicated server.
- **Switchable cameras means one will be polished first.**
- **No diving, but people will fall overboard**, so a surface swim is unavoidable.
- **Ice without seasons** means permanently frozen zones.

## The three maps

| | Fjord | Great lake | Archipelago |
|---|---|---|---|
| In a line | A glacier-cut trench under thousand-metre walls | An inland sea with a rust-belt harbor city | A volcano, coral cays and a blue drop-off |
| Signature fishing | Deep jigging, crab pots, ice | Walleye, muskie, trolling, ice derbies | Flats, reef, big game |
| On the boat | Trench, sill whirlpool, glacier front, skerries, offshore bank | Breakwater, dam tailrace, shipwreck alley, shipping lane | Lagoon flats, reef passes, mangroves, the wall |
| Off the boat | Cabin village, lighthouse, frozen arm, high lake, whaling station | City, ice-shanty town, kettle ponds, flooded quarry | Resort town, stilt village, crater lake, smugglers' cove |
| Gets strange | The aurora lifts fish into the sky; the maelstrom opens | The lake tilts and a drowned town stands in the mud | The islands walk; the mountain wakes |
| Order | First | Second | Third; first paid expansion |

## The path

| | Milestone | When | Ends when |
|---|---|---|---|
| M0 | Prove it | Weeks 1–6 | Deck, sea, look, world and loop tests all pass |
| M1 | First cast | Months 2–4 | Four friends finish three trips and want a fourth |
| M2 | Crew | Months 5–8 | Twelve players, ninety minutes, dedicated server, no desync |
| M3 | Public playtest | Months 9–12 | The Steam Playtest is open and hits its targets |
| M4 | Early Access | From month 13; est. done by month 18–24 | You would defend the build in its own reviews |
| M5 | Toward 1.0 | After | Lake, archipelago, top chaos tiers, Workshop |

## What I need from you

1. **Engine.** Accept Unity, or run the Bevy challenger alongside M0.
2. **Baseline.** Playtest at month 12 (recommended), or Early Access at month 12 with the cuts.
3. **Your PC.** Can agents run on it overnight?
4. **The title.**
5. **The first four friends** for M1.

## Documents

| Doc | What it holds |
|---|---|
| [decisions.md](decisions.md) | Your 43 decisions, my 18 defaults, and how conflicting answers were resolved |
| [design/game-design.md](design/game-design.md) | Loops, the chaos system, fishing, ecology, boats, progression, stakes, multiplayer rules, the club |
| [design/worlds.md](design/worlds.md) | The procedural approach and the three maps in detail |
| [design/customization.md](design/customization.md) | The socket system, stats, paint, characters, the houseboat |
| [tech/engine-decision.md](tech/engine-decision.md) | The comparison, the scorecard, the sources, and how to test Bevy |
| [tech/architecture.md](tech/architecture.md) | Core and shell, waves, boats, deck movement, netcode, rendering, testing |
| [tech/agent-workflow.md](tech/agent-workflow.md) | How to run this at ten hours a week |
| [roadmap.md](roadmap.md) | Milestones with exit tests, cuts, money, market, risks |
