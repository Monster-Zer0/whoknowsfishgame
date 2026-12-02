# Game design

Working title: undecided (see pushback 12 in `../PLAN.md`). "Fish Strippers" is a venue inside the game.

## 1. The pitch

Sea of Thieves, with rods. Crews of friends take boats they built and painted themselves out across a huge, gorgeous, procedurally generated sea. The sea, sky and land look modern and beautiful. Everything that floats on it or walks on it looks like it escaped from a 1998 PlayStation. Every angler carries a personal chaos dial, and whatever they dialled up arrives for everyone standing near them.

## 2. Pillars

Each pillar says what it demands and what it forbids. When two features compete, the higher pillar wins.

| # | Pillar | It demands | It forbids |
|---|---|---|---|
| P1 | **The sea is the star** | Voyages matter. Finding fish means going somewhere and reading the water. Every hour and every weather state is worth a screenshot. | Fishing that is best done from the starting dock. Free fast travel. Empty water between points of interest. |
| P2 | **One deck, many idiots** | Boats are shared spaces with jobs: helm, rods, net, bailing, lookout. Things go wrong in ways that are funny to watch and funnier to cause. | Crew members reduced to passengers. Systems only one player can touch. |
| P3 | **You signed the waiver** | Chaos is something a player chose, wears visibly, and brings with them. | Random punishment nobody opted into, with no warning and no way to flee. |
| P4 | **Arcade hands, real fish** | Ten to sixty seconds of readable, skillful play per fish. Real species in the places they really live. Knowledge decides where and when; fingers decide the catch. | Long passive waits. Simulation detail the player cannot see. |
| P5 | **Everything is yours** | Every rod, boat, outfit and houseboat is assembled from parts and can be painted. | Paid power. Gear you can identify at a glance as "the best one". |

## 3. Core loops

**Thirty seconds — one fish.** Find → present → hook → fight → land.

**Thirty minutes — one trip.** Provision at a harbor (bait, crew, dial) → sail out → fish and survive whatever the dial brings → return and bank the haul (sell, weigh in, stash) → spend.

**Many sessions — a career.** Licenses open methods, boats, waters and chaos tiers → the encyclopedia fills → builds and designs get sharper → tournaments and records.

The trip loop is where the game lives. Fish in a boat's hold are *unbanked* until that boat docks. Everything between the catch and the dock is exposure: weather, creatures, rivals. This is the same tension engine as treasure in Sea of Thieves, and it is the reason the world has to be big.

**Solo.** A solo player hosts a private world offline. There are no NPC rival crews and no story, by your choice. Solo is carried by the chaos director, the ecology, the collection and the licence ladder. It will be a quieter game than crews, and the plan accepts that.

## 4. The chaos system

### 4.1 The dial

Every character has a chaos tier from 0 to 10. Higher tiers are unlocked at the Licensing Office by signing Hazard Waivers of escalating absurdity.

- The dial can be **raised anywhere**, at any time, over the marine radio.
- It can be **lowered only while docked**. You can always make things worse. You cannot make them better until you are home.
- The tier is **public**: a pennant on your boat, a tag on your nameplate, a blip on other crews' radar.

### 4.2 How it spreads

Each player is an emitter. Chaos at any point is the highest nearby tier scaled by distance, plus a small stacking bonus when several high dials are together.

| Property | Value | Reason |
|---|---|---|
| Reach of full effect | 150 m + 60 m per tier (750 m at tier 10) | Big enough to swallow a harbor mouth or a fishing ground |
| Visibility of the warning | At least three times the reach | Proximity can only count as consent if it is avoidable |
| Stacking | +1 per additional emitter within two tiers of the highest, capped at +3 | A crew of veterans should be worse than one veteran |
| On a shared boat | The boat inherits its highest-tier crew member | "Do not let Dave on the boat" is the intended conversation |

The warning is the personal storm. From tier 3 upward a visible weather cell forms over the emitter and travels with them: darker cloud, a ring of rain, and at high tiers lightning and green light. Other crews see it from kilometres away and decide whether to run toward it or away.

### 4.3 The director

A server-side director turns chaos level into events. It works the way the AI director in Left 4 Dead works: it tracks intensity for each cluster of nearby players, builds toward a peak, then deliberately relaxes. It draws from a deck of event cards filtered by map, tier, place, time of day and weather.

| Category | Examples |
|---|---|
| **Nature turns violent** | Squalls, fog banks, gales, waterspouts, lightning, rogue waves, ice squalls, and one set-piece per map |
| **Weird and supernatural** | Mutant schools, bait thieves, boat-biters, pack hunters, leviathans; compass drift, raining fish, gravity hiccups, day flipping to night |
| **Player-made mayhem** | Your position leaks over the radio as a "hot bite"; a bounty is posted on your hold; rivals can drop chum slicks that raise chaos where you are |

Under the Friendly ruleset the player-made cards convert into co-op calls for help.

### 4.4 Tiers

| Tier | Waiver | Weather ceiling | Creatures and anomalies | Mutation chance | Size ceiling |
|---|---|---|---|---|---|
| 0 | Pleasure Craft | Breeze, light rain | Real fish only | 0% | ×1.0 |
| 1 | Small Craft Advisory | Squalls, fog | Unusually large individuals | 2% | ×1.1 |
| 2 | Hold My Bait | Gale gusts | Colour morphs; odd lights at night | 5% | ×1.2 |
| 3 | Weather Permitting (It Isn't) | Waterspouts | First true mutants; compass drift | 10% | ×1.3 |
| 4 | Sign Here, Here and Here | Lightning storms | Bait thieves; raining fish | 15% | ×1.4 |
| 5 | Liability Waived | Rogue waves | Boat-biters; gravity hiccups | 22% | ×1.5 |
| 6 | Not Covered By Insurance | Ice squalls or cyclone bands | Pack hunters; time skips | 30% | ×1.6 |
| 7 | Next of Kin Notified | The map's set-piece | Small leviathans; geometry glitches | 38% | ×1.8 |
| 8 | We Tried To Warn You | Set-pieces overlap | Leviathan boss fights; fish schooling in the sky | 46% | ×2.0 |
| 9 | There Is No Form For This | All of it | All of it | 55% | ×2.2 |
| 10 | Act of Cod | All of it, at once | The sea itself starts to de-rez | 65% | ×2.5 |

Danger comes from the chaos level where you are standing. Rewards come from your own tier, capped at the local level, with one bonus tier for bystanders ("storm chasers"). Following a veteran is dangerous and mildly profitable; it does not replace earning your own waivers.

### 4.5 The water remembers

Chaos leaves a residue. Where high tiers have spent time, the ecology records "taint", and the share of mutants in the local fish population rises for hours afterwards. Taint affects fish only, never events. A cautious player can find mutants by fishing where reckless players have been. It also means each world develops its own geography of strangeness, which is exactly what a procedural world needs.

### 4.6 Pushback: this is a griefing machine unless three things hold

You chose per-player chaos, full spillover, haul-loss stakes and PvP. Together they mean a tier-10 player parked at the harbor mouth can cost every newcomer their catch, even with PvP switched off. Three guardrails keep the design you chose from eating itself:

1. **You can see it coming.** The warning radius is at least three times the effect radius (4.2).
2. **Harbors are sanctuaries** under Friendly and Rivals. Chaos level is forced to zero inside the breakwater. Under Mayhem nothing is safe, and the host chose that.
3. **Hosts have tools.** Maximum allowed tier, kick, ban, and a spillover-off switch for hosts who want it, even though it is not your default.

These need to be tested with real strangers before Early Access, not after.

## 5. Fishing

### 5.1 Where the depth lives

You chose arcade fishing and a world-first north star. Those fit together only if the skill of *finding* fish is deep and the skill of *catching* them is quick. So:

- **Finding is knowledge.** Birds working over bait, surface boils, sonar arches, structure, temperature breaks, time of day and an approaching front are all real signals, because the ecology simulation (§6.3) really does put the fish there.
- **Catching is hands.** Every method is a short skill game with at most two analog axes and two buttons, fully playable on a Steam Deck.

### 5.2 Shared grammar

| Step | What the player does | What decides the outcome |
|---|---|---|
| Find | Reads the world and the instruments | Ecology, weather, time |
| Present | Places the bait: aim, power, depth, speed | Method and tackle filter which species respond |
| Hook | Reacts to a species-specific tell | Timing window, widened by tackle |
| Fight | Keeps tension in the band by answering the fish's moves | Reading tells; tackle widens the band, fish size narrows it |
| Land | Nets, gaffs or hauls, often a crewmate's job | Timing; a second player makes it much easier |

Fish have move-sets the way fighting-game characters do: runs, dives, jumps, head-shakes, bulldogging. Each has a tell and a correct answer. Mutants add one rule each: controls invert, the fish splits in two, it teleports, it shocks the line and you must let go on the flash.

### 5.3 Methods

| Method | The skill game | Crew role | Typical length |
|---|---|---|---|
| **Cast and retrieve** | Aim an arc, time the power, work the lure in the rhythm its type wants | Netter | 20–60 s |
| **Trolling and big game** | Set a spread of lines at speed; on a strike, clear the other lines, then pump-and-reel in the chair | Helm keeps the angle and backs down on the fish; deckhands clear lines | 1–5 min |
| **Cast net** | Throw timing and spread over a bait school | Spotter | 10 s |
| **Traps and pots** | Choose the ground, soak, then haul on the winch in rhythm and sort | Hauler and sorter | 30 s per pot |
| **Harpoon, gig, bow** | A skill shot that must allow for refraction | Spotter with a light | 5–15 s |
| **Ice** | Drill in rhythm, jig vertically, watch tip-up flags | Everyone has a hole | 20–60 s |

Traps stay in the world while you are away, so other crews can raid them. That is a deliberate PvP surface.

### 5.4 Authority

The server owns which fish bit, how big it is and whether the result is plausible. The client runs the minigame and reports the outcome. With portable, editable saves, deeper anti-cheat here would be wasted effort.

## 6. Fish, mutations and ecology

### 6.1 Species

Every species is a data file: habitat (depth, temperature, bottom type, structure, salinity, light), diet and lure affinity, activity by time and weather, size distribution, move-set, market value. Each map ships with 20 at first release and grows toward 35 to 40. Species lists are in `worlds.md`.

### 6.2 Mutations

A mutant is a real species plus a small genome:

| Gene | Effect |
|---|---|
| Size | Scales toward the tier's ceiling |
| Colour and pattern | Palette and stripe/spot rules applied to the low-res texture |
| Morphology (0–3) | Attachable parts: extra eyes, antlers, legs, fins, lures, a second head |
| Behaviour (0–2) | A move-set rule (see 5.2) |
| Aura (rare) | A world effect while hooked: local fog, static, floating |

Genes combine, so the catalogue is effectively endless, and names are generated from it ("Three-Eyed Antlered Walleye"). The encyclopedia tracks species, size records and every gene seen. Mutation parts use the same socket system as gear (`customization.md`), so the work is shared.

### 6.3 Ecology

The world is divided into cells of about 100 m. Each cell tracks biomass per species.

- Populations grow toward a carrying capacity set by how well the cell suits the species.
- Predators and prey are coupled; fishing removes biomass; biomass diffuses between neighbouring cells.
- Time of day and weather change *catchability*, not location, which keeps the model cheap and stable.
- Individual fish and schools are spawned from biomass near players, for looks and for bites.

Consequences the player feels: a hammered spot empties and recovers over hours; the hot bite moves, so crews must move; harbors pay less for whatever everyone is landing. All of it pushes people out into the world, which is pillar P1.

The whole simulation is a few hundred thousand numbers updated once a second. It is cheap to run and unusual to have.

### 6.4 Handling the catch

Keep it (the hold; value fades Fresh → Good → Old unless you have ice or a livewell), release it (reputation, and it stays in the ecology), or mount it (a trophy for the houseboat). Processing fish at a cleaning station yields crafting materials.

## 7. Boats and seamanship

| Class | Crew | Length | Top speed | Hold | Purpose |
|---|---|---|---|---|---|
| Skiff | 1–2 | 4–5 m | 9 m/s | 60 kg | Starter; shallow water |
| Center console | 2–4 | 7–8 m | 18 m/s | 250 kg | All-rounder; trolling |
| Workboat | 3–6 | 11–13 m | 9 m/s | 1,200 kg | Pots, big holds, bad weather |
| Sportfisher | 3–6 | 12–14 m | 16 m/s | 600 kg | Big game: chair, outriggers, flybridge |
| Houseboat | home | 12–15 m | 4 m/s | — | Your portable base (`customization.md`) |

An 8 km crossing takes about 7 minutes flat out in a center console and 15 in a skiff. That is long enough to be a voyage and short enough to do several per session.

- **Stations.** Helm, rod holders, fighting chair, net and gaff, pot hauler, bail bucket and patch kit, anchor, spotlight, sonar, radio, livewell, tow hook, horn.
- **Damage.** Hulls are divided into compartments. Holes flood a compartment, flooding adds weight and list, and a boat with enough water in it sinks. Crews bail and patch.
- **Sinking.** The hold spills as floating crates for a few minutes (salvage for your crew or anyone else), the crew swims, and the boat is recovered at a harbor for a fee.
- **Overboard.** Surface swimming, cold-water timers on the cold maps, ladders and thrown lines to get back aboard.
- **Navigation.** Compass, a chart that fills in as you explore, sonar, a radio weather forecast, bell buoys and lighthouses for fog and night. Charting a procedural world is itself a collection.

## 8. On foot

- Shore, pier, wading and ice fishing.
- Trails to hidden ponds with species found nowhere else on the map, photo spots, and caches of parts.
- Towns and venues: bait and tackle, boatyard, fish buyer, weigh station, Licensing Office, workshop, marina with houseboat slips, notice board, and the club.

## 9. Progression

| Driver | What it is | What it unlocks |
|---|---|---|
| **Money** | Selling fish and parts; contracts; tournament prizes | Parts, boats, recovery fees, entry fees, décor |
| **Licences** | Angler, Captain, Trapper, Harpooner, Ice, and Hazard Waivers | Methods, boat classes, restricted waters, chaos tiers, tournament classes |
| **Reputation** | Records, releases, contracts, tournament placings | Shop stock, rare recipes, slip upgrades |
| **Collection** | Encyclopedia, gene catalogue, size records, charts, trophies | Cosmetics, titles, club bookings |

Pace targets, to be tuned by playtest: first boat upgrade within 90 minutes, first waiver at about 2 hours, tier 5 at about 20 hours, tier 10 at 60 to 80 hours.

## 10. Stakes

You lose the current haul. Nothing banked is ever lost.

| Event | Friendly | Rivals | Mayhem |
|---|---|---|---|
| Sunk by weather or a creature | Hold lost; recovery fee | Same | Same |
| Sunk by another player | Not possible | Outside harbors; hold floats as salvage | Anywhere |
| Hold robbed | Not possible | At sea | Anywhere, including at the dock |
| Line cut, traps raided | Not possible | Yes | Yes |
| Gear durability | Small loss | Small loss | Medium loss |
| Money, gear, boats, licences, banked fish | Never lost | Never lost | Never lost |

## 11. Multiplayer rules

- **World settings.** Map and seed, ruleset preset, maximum chaos tier, spillover (on by default), character policy (open or world-bound), player cap, password.
- **Boats.** The owner sets who may drive and who may open the hold. A disconnected owner's boat stays in the world, vulnerable, for two minutes before returning to its slip, so quitting does not save a haul.
- **PvP verbs.** Ram, board, steal from the hold, cut lines, raid traps, tow, chum slicks, horns and spotlights. On foot it is shoving and slapping people with fish. No guns, no blood.
- **Tournaments.** Host-started or scheduled derbies: heaviest fish, total weight, species slam. Fish must be carried to a weigh station, so a tournament is also a convoy problem.
- **Trading.** Direct trades with two-sided confirmation, gifting, and consignment stalls at harbors. Each harbor pays differently depending on what has been sold there recently, which makes hauling between harbors a job.

**Pushback: the economy cannot carry real stakes.** Portable characters are saved on the player's machine, so money and items can be edited and duplicated. That is fine for a friends-scale game, and it is how Valheim and Terraria work. It does mean records and markets must be per world, global leaderboards are off the table, and hosts who care about fairness need the world-bound option.

## 12. Social

- **Proximity voice**, attenuated by distance, wind and walls; plus a marine radio item with a crunchy filter for talking across the map.
- **Text chat, emotes, pings.**
- **Photo mode and catch cards**: pose with a fish, export a card with species, size, genes, place and weather.
- **Crews**: a name, colours and a flag painted in the decal editor; shared records.
- **Moderation**, shipped with the first public build: mute, block, hide custom designs, report, host kick and ban. User-painted textures and open voice in a teen-safe game require it.

## 13. The Fish Strippers

A dockside club in each map's main town. Fish perform on a tiny stage under a mirror ball. Each wears exactly one accessory: a bow tie, a top hat, a feather boa. The act builds to the removal of the hat. The crowd goes wild. That is the entire joke, and it stays that way so the game stays teen-safe.

- **Social hub.** A warm, safe room with proximity chat where crews meet between trips.
- **Amateur night.** Enter a fish you caught. Mutations give it a Charisma score. Good acts earn tips and unlock accessories.
- **Audience.** Throw coins, cheer, heckle with emotes.

## 14. Content targets

| | First playable | Public playtest | Early Access | 1.0 |
|---|---|---|---|---|
| Maps | Fjord | Fjord | Fjord | All three |
| Species per map | 6 | 12 | 20 | 35–40 |
| Mutation genes | — | 10 | 25 | 60+ |
| Methods | Cast | + trolling, traps | + ice, harpoon, cast net | All |
| Boat classes | Skiff | + center console | + workboat, houseboat | All |
| Chaos tiers | 0 | 0–3 | 0–6 | 0–10 |
| Event cards | — | 8 | 25 | 60+ |
| Parts (all categories) | 15 | 60 | 150 | 400+ |

## 15. Things only a prototype can answer

1. Does the personal storm read as a warning from two kilometres, and do strangers treat it as one?
2. Is a 30-minute trip the right length when the hold can be lost?
3. Are the minigames still fun on the two-hundredth fish? If not, variety must come from mutants and methods, not from longer fights.
4. Does "finding is knowledge" survive contact with players who just follow the birds?
5. Is solo engaging without rivals, or does it need the notice board to do more?
