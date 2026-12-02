# Decisions record

Everything in this file was decided in the planning interview on 2026-12-01.
The other docs are built on it. Change an answer here and the plan changes with it.

## What you decided

### Vision

| # | Question | Answer |
|---|---|---|
| 1 | What "make it hard" means | An ambitious plan, hard on the ideas, technically hard to build. Not selected: punishing gameplay. |
| 2 | "Fish Strippers" | One gag feature: a dancing-fish venue. It is not the premise of the game. |
| 3 | Tone and rating | Absurd comedy, teen-safe |
| 4 | Closest reference | Sea of Thieves, with rods |
| 5 | North star: the one thing that must be excellent in the first public build | A big beautiful world |
| 6 | Art mix | HD world, retro actors |
| 7 | Retro look | PS1 low-poly |
| 8 | Camera | Switchable first and third person |

### Chaos

| # | Question | Answer |
|---|---|---|
| 9 | Kinds of chaos | Nature turns violent; weird and supernatural; player-made mayhem. Not selected: slapstick system failures. |
| 10 | Whose progress drives it | Each player's own. It follows the individual and spills onto whoever is nearby. |
| 11 | Shape over time | A dial you choose: opt into higher tiers for better rewards |
| 12 | Bystanders at a lower tier | Full effect. If you are close, you are in it. |

### Multiplayer

| # | Question | Answer |
|---|---|---|
| 13 | Players per world | 8 to 16 |
| 14 | Hosting | Player-hosted and dedicated, from one authoritative server codebase |
| 15 | Interaction | Co-op crews; tournaments and records; PvP and sabotage; trading and economy |
| 16 | Shared boats | Yes, walk freely on deck |
| 17 | PvP rules | Host picks a ruleset (Friendly / Rivals / Mayhem) |
| 18 | Solo play | Works offline as a private world. No NPC rival crews. |
| 19 | Where progression lives | With the character, portable between worlds |
| 20 | Social features in the first public build | Proximity voice; text chat and emotes; photo mode and catch cards; persistent crews |
| 21 | NPC speech | Written barks with a gibberish voice |

### Fishing and creatures

| # | Question | Answer |
|---|---|---|
| 22 | Depth of the fishing itself | Arcade skill: fast, readable minigames with lots of variety |
| 23 | Methods | Rod and reel casting; trolling and big game; nets, traps, spear and ice. Not selected: fly fishing. |
| 24 | Creatures | Real species that mutate as chaos rises |
| 25 | Living-world systems | Day/night and weather; fish ecology. Not selected: seasons, tides. |

### World

| # | Question | Answer |
|---|---|---|
| 26 | Map size | Large: about 16 to 64 km² each |
| 27 | Setting | Grounded, getting strange |
| 28 | How worlds are built | Fully procedural: seeded worlds that differ per server |
| 29 | The three maps | Nordic fjord; tropical archipelago; northern great lake |
| 30 | Off the boat | Fish and explore on foot; towns and venues; a home base. Not selected: swimming and diving. |
| 31 | Home base | A houseboat that travels with the character |

### Customization and progression

| # | Question | Answer |
|---|---|---|
| 32 | Customization depth | Modular parts with stats, plus crafting and loot, plus player-made designs (paint and decal editors, sharing, possibly mods) |
| 33 | Progression drivers | Money and gear; collection; licenses and reputation. Not selected: story and quests. |
| 34 | Stakes | You lose the current haul: unbanked fish plus some gear durability; boats are recovered for a fee |

### Production

| # | Question | Answer |
|---|---|---|
| 35 | Team | Solo now, hiring later |
| 36 | Your role | Mostly directing AI agents; limited hands-on coding |
| 37 | Your time | Evenings and weekends, about 10 hours a week |
| 38 | First-year budget | $2k to $10k |
| 39 | Platforms | Windows, Linux and Steam Deck |
| 40 | Goal | Early Access in about 12 months |
| 41 | Business model | Premium with paid expansions |
| 42 | Art sources | Procedural in code; AI-generated assets. Not selected: bought packs, hand-made by artists. |
| 43 | Engine | Open: recommend the best fit |

## Defaults I chose

You did not decide these. I picked them so the plan could be concrete. Override any of them.

| # | Default | Why |
|---|---|---|
| A1 | Maps are capped at 8 × 8 km (64 km²), centred on the world origin | At that size 32-bit floats stay accurate to about half a millimetre, so the game needs no floating-origin system. That removes an entire class of engineering. |
| A2 | Swimming is surface-only; no diving | You declined swim-and-dive, but walking freely on deck means people fall overboard, so a minimal swim and a ladder are unavoidable. |
| A3 | Spearfishing is done from a deck, the shore or the ice (harpoon, gig, bow) | Consistent with no diving. |
| A4 | Ice is a place, not a season: each cold map has a permanently frozen zone | You chose ice fishing but declined seasons. |
| A5 | Sea level is fixed per map; no tides | Not selected. Tsunami-like level changes exist only as chaos events. |
| A6 | The chaos dial can be raised anywhere but lowered only while docked | Otherwise the correct play is to drop it the moment things go wrong. |
| A7 | Bystanders take full danger, but their rewards are capped at their own tier plus one | Full spillover was your call. Uncapped rewards would let new players skip progression by following veterans. |
| A8 | Harbors are sanctuaries (no chaos events, no PvP) under the Friendly and Rivals rulesets, not under Mayhem | Without a safe place to bank a haul, full spillover is a griefing tool even with PvP switched off. |
| A9 | Hosts can set a world to "world-bound characters" (progress stored on that world) | Portable characters are your default and stay the default. This is the cheap option for hosts who want honest tournaments. |
| A10 | Records, leaderboards and markets are per world; no global boards, no accounts, no backend | Portable local saves are editable, so global boards would be meaningless, and you have no server budget. |
| A11 | No NPC rivals, no story; a notice board offers small procedural contracts | Matches your answers. Contracts are economy errands, not quests. |
| A12 | Gamepad and keyboard/mouse are equal citizens; Steam Deck Verified is a release target | Implied by the platform choice. |
| A13 | Voice chat uses Steam's voice capture, relayed through the game server for proximity filtering | Steam is the only storefront; it avoids a paid voice service. |
| A14 | English first, with every string externalized for later localization | Cheap now, expensive to retrofit. |
| A15 | Free CC0 material scans (Poly Haven, ambientCG) are allowed for terrain and rock | Not "bought packs", and far better than generated PBR terrain today. |
| A16 | "Fish Strippers" stays the venue's name; the game ships under a different title | See pushback 12 in `PLAN.md`. |
| A17 | Performance floors: Steam Deck 30 fps at 800p; GTX 1660-class 60 fps at 1080p; RTX 3060-class 60 fps at 1440p | A floor has to exist before the water and sky are designed. |
| A18 | No fuel, no hunger, no survival meters | You declined "slapstick system failures"; the tone is arcade. |

## Tensions between your answers

Some answers pull against each other. This is how the plan resolves each one.

| # | Tension | Resolution | Where |
|---|---|---|---|
| T1 | Early Access in 12 months at 10 hours a week, against the scope of everything above | Re-baseline: month 12 is a public playtest; Early Access follows when exit criteria are met. A hard 12-month cut list is provided if the date must hold. | `roadmap.md` |
| T2 | "Fully procedural" against "a big beautiful world" as the north star | Directed generation: geology-driven terrain, guaranteed landmarks, vista scoring, and human-approved featured seeds. | `design/worlds.md` |
| T3 | Per-player chaos with full spillover, against a Friendly ruleset and haul-loss stakes | Chaos is visible from far beyond its reach, harbors are sanctuaries, rewards are capped. | `design/game-design.md` §4 |
| T4 | Portable, editable characters against trading, tournaments and records | The economy stays friends-scale and per-world; hosts can require world-bound characters. | `design/game-design.md` §11 |
| T5 | No swimming, but free movement on deck | Surface swim and ladders only (A2). | `design/game-design.md` §7 |
| T6 | No seasons, but ice fishing | Frozen zones (A4). | `design/worlds.md` |
| T7 | No story and no NPC rivals, but solo play must work | The chaos director, the ecology and the collection carry solo. Solo is knowingly second to crews. | `design/game-design.md` §3 |
| T8 | "Customizable everything" in five layers, built by one person | One socket-graph system applied to every object, with low-resolution paint; staged over milestones. | `design/customization.md` |
| T9 | Arcade fishing, but the world is the star | The depth lives in finding fish, not in fighting them, so travel and reading the water matter. | `design/game-design.md` §5 |
| T10 | Teen-safe, with a venue called Fish Strippers, user-painted textures and open voice chat | The act is a fish removing its hat. Mute, block, hide-custom-designs and host moderation ship with the first public build. | `design/game-design.md` §12–13 |
| T11 | "Technically hard to build" against 10 hours a week | Spend the difficulty where players can see it (sea, sky, world, ecology). Be deliberately boring everywhere else. | `tech/architecture.md` |
| T12 | "Hiring later" onto a codebase written almost entirely by agents | Documentation, tests and architecture rules are treated as product, enforced in CI. | `tech/agent-workflow.md` |
