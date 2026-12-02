# Worlds

Three maps: a Nordic fjord, a tropical archipelago and a northern great lake. Each is grounded and recognizable at chaos tier 0 and gets stranger as the dial goes up.

## 1. What "fully procedural" means here

A map is a **recipe plus a seed**. The recipe (an *archetype*) fixes what kind of place it is. The seed decides its exact shape. Every world a host creates is a different fjord, but always a fjord.

### Pushback: procedural worlds default to bland

Your north star is a big beautiful world, and you also chose fully procedural generation. Those two fight. Noise-based generators produce what designers call ten thousand bowls of oatmeal: every world technically unique, none of them memorable. The generator therefore has five obligations, and it is not finished until it meets all of them.

| # | Obligation | What it means |
|---|---|---|
| 1 | **Geology first** | Terrain comes from simulated processes (uplift, glacial carving, rivers, erosion, reef growth), not from layered noise. Real processes make shapes people read as real. |
| 2 | **Landmarks are guaranteed** | Each archetype lists features that always exist. The seed moves and reshapes them; it never deletes them. |
| 3 | **Composition is scored** | The generator measures its own views (§3.2) and rejects worlds with dull ones. |
| 4 | **Playability is validated** | Harbors reachable, channels navigable, every species has habitat, instance counts inside the performance budget. |
| 5 | **Featured seeds are curated** | New worlds default to a seed a human has looked at and approved. Random seeds remain available: validated, but unreviewed. |

Obligation 5 is the honest one. "Fully procedural" should describe how worlds are made, not a promise that nobody ever looked at them.

## 2. Size

| Property | Value |
|---|---|
| Map window | 8 × 8 km (64 km²), centred on the origin |
| Why not larger | At this size no floating-origin system is needed. Larger maps cost far more engineering than they return. |
| Terrain data | 2048 × 2048 height samples (about 4 m apart), plus procedural detail added at render time |
| Crossing time | About 7 minutes in a fast boat, 15 in a skiff |
| World package | 10 to 40 MB, generated once by the host, cached by hash, downloaded by clients on first join |

The host generates the world and sends it. Clients never regenerate it themselves, so the generator does not have to produce bit-identical results on every graphics card.

## 3. The generator

### 3.1 Pipeline

Every stage writes images and a metrics file. That is what lets an agent check its own work without a human looking.

| # | Stage | What it does | Automatic check |
|---|---|---|---|
| 1 | Blueprint | Places the archetype's regions and landmarks as a graph on the square | All required regions present at minimum size |
| 2 | Base terrain | Uplift and large landforms | Elevation distribution in range |
| 3 | Carving and erosion | Glacial troughs, river networks, hydraulic and thermal erosion, deposition | Rivers reach the sea; slope distribution in range |
| 4 | Bathymetry | Shelves, drop-offs, shoals, trenches, sills | Every depth class covers its minimum area |
| 5 | Water bodies | Sea level, lakes, ponds, rivers, waterfalls, frozen zones | Every pond reachable on foot |
| 6 | Climate and biomes | Temperature, moisture, snowline, wind exposure | Biome shares in range |
| 7 | Habitat | Bottom type, structure, salinity, temperature → carrying capacity per species | Every species has enough viable cells; enough distinct fishing grounds |
| 8 | Sites | Harbors, villages, lighthouses, wrecks, hidden ponds, chosen by constraints and scores | Every guaranteed landmark placed; spacing rules hold |
| 9 | Networks and towns | Piers, roads, trails; town layout grammar; buildings from a kit | Every site reachable on foot from a pier |
| 10 | Scatter | Trees, rocks, kelp, props from density rules | Instance counts inside the performance budget |
| 11 | Navigation and chart | Hazards, buoys, markers, the in-game chart | A marked channel links every pair of harbors |
| 12 | Scoring | Vista, variety and budget scores; accept or reroll | All thresholds met |

### 3.2 Scoring a view

From each harbor and a set of candidate viewpoints the generator traces what is visible and scores it:

- vertical relief in view;
- water filling between a third and two thirds of the frame;
- at least three depth layers (near, middle, far);
- a landmark in view;
- the sun setting over water as seen from the main harbor.

Worlds below the threshold are rerolled.

### 3.3 Postcards

For each candidate featured seed the build renders 24 screenshots automatically: six viewpoints at four times of day. An agent screens them first. You then approve or reject a contact sheet in about five minutes. Approved seeds go on the featured list. This is the single best use of your limited hours on the world, and it directly serves the north star.

## 4. The three maps

### 4.1 The fjord (first map)

*A glacier-cut trench between thousand-metre walls, a cabin village at its head, and open sea past the skerries.*

**Shape.** A mountain coast sloping to the sea. Rivers are found first, then the main valley and its tributaries are carved into U-shaped glacial troughs and deepened below sea level, leaving a shallow sill near the mouth as real fjords have. Tributary valleys left hanging above the trunk become waterfalls. A glacier survives at the head. The mouth breaks into a low rocky platform of skerries. One inner arm is permanently frozen.

| On the boat | What you do there |
|---|---|
| The trench (300–600 m) | Deep jigging for halibut, ling and redfish |
| The sill strait | Strong current and a whirlpool; the richest and riskiest water |
| Glacier front | Salmon and char in milky water among drifting ice |
| Skerries and kelp | Cod, pollack and wolffish around rock; crab pots |
| The offshore bank | Schooling cod, haddock and mackerel; trolling |
| The wreck | A sunken freighter holding big ling |

| Off the boat | What it is |
|---|---|
| Cabin village | Red cabins on stilts, drying racks, the main harbor and shops |
| Outer lighthouse | Second, smaller harbor; pays best for crab |
| The frozen arm | Walk out, drill, ice-fish; a shanty camp for derbies |
| Mountain farm and high lake | A trail to a landlocked char lake |
| Glacier viewpoint and ice cave | Photo spot; cache |
| Abandoned whaling station | Empty at tier 0. Not empty later. |
| Weather mast | Unlocks the radio forecast |
| Hot spring | A sheltered social spot |

**Starter species (20).** Atlantic cod, haddock, saithe, pollack, mackerel, herring, Atlantic halibut, plaice, wolffish, redfish, ling, tusk, monkfish, lumpfish, Atlantic salmon, sea trout, Arctic char, red king crab, brown crab, Greenland shark.

**Weather.** Low cloud on the walls, katabatic gusts falling off the glacier, sea fog at the mouth, snow squalls, long blue dusk, aurora.

| Tier | It gets strange |
|---|---|
| 1–3 | Cod the size of a door. Lights under the ice. The whirlpool is slightly bigger than yesterday. |
| 4–6 | Ice calves into waves that cross the whole fjord. Something in the trench takes a halibut off your line. |
| 7–10 | **The Lift**: the aurora pulls schools into the sky and you cast upward. **The Maelstrom opens** and the sill becomes a hole. A ship frozen into the glacier is no longer in the glacier. |

**Why first.** It delivers the most beauty for the least content. The terrain is dramatic by construction. The water is deep and dark, so the seabed rarely needs to be seen. Vegetation is sparse, and the settlements are small.

### 4.2 The great lake (second map)

*An inland sea with a rust-belt harbor city, a river with a dam and locks, and a north shore of pink granite islands.*

**Shape.** A corner of a glacial lake. The north shore is ice-scoured bedrock broken into hundreds of islands and inlets. The south shore is bluffs, dunes and sand spits built by longshore drift. A drowned river mouth holds the harbor city; the river climbs inland to a dam. Behind the shore lie low glacial hills dotted with kettle ponds and marsh. The north bay is permanently frozen.

| On the boat | What you do there |
|---|---|
| Breakwater and harbor | Perch, and salmon staging at the river mouth |
| Dam tailrace | Walleye stacked below the spillway; sturgeon |
| Shipwreck alley | Lake trout on deep wrecks |
| Granite shoals | Smallmouth bass |
| Weed bays | Pike and muskie |
| Open water | Trolling for salmon and steelhead with downriggers |
| The shipping lane | Ore freighters hundreds of metres long, with wakes to match |

| Off the boat | What it is |
|---|---|
| Harbor city | The largest town in the game: fish market, boatyard, the flagship club in an old cannery |
| Ice-shanty town | A village on the frozen bay; ice derbies |
| Lighthouse island | A second harbor |
| Kettle ponds | Hidden brook-trout ponds reached by trail |
| Flooded quarry | A deep, clear pit with one very old fish in it |
| Dunes, the lock tower, the fairground | Views, shortcuts and tournament weigh-ins |

**Starter species (20).** Walleye, yellow perch, northern pike, muskellunge, smallmouth bass, largemouth bass, lake trout, chinook salmon, coho salmon, steelhead, brown trout, brook trout, lake whitefish, burbot, lake sturgeon, common carp, freshwater drum, channel catfish, bluegill, black crappie. Bait and bounties: smelt, round goby, crayfish, sea lamprey.

**Weather.** Flat-calm dawn fog, afternoon thunderstorms, autumn gales, lake-effect snow off the frozen bay.

| Tier | It gets strange |
|---|---|
| 1–3 | A perch with three eyes near the old plant. A bell rings somewhere under the fog. |
| 4–6 | Lampreys as long as the boat. A freighter that is on no schedule and makes no wake. |
| 7–10 | **The Seiche**: the lake tilts, the bay drains and a drowned town stands in the mud to be walked through, until the water comes back as a wall. **The lake monster** is real and is a muskie. |

**Why second.** It reuses the fjord's cold-climate work (ice, conifers, snow, fog) and adds the two things the fjord lacks: a real town and freshwater fishing, which is the most widely loved kind.

### 4.3 The archipelago (third map)

*A smoking volcano, a ring of coral cays around a turquoise lagoon, and a wall where the reef falls into blue nothing.*

**Shape.** A chain of volcanic islands of different ages, the way real chains form. The youngest is a high island with a crater and knife-edged valleys cut by rain on its windward side. The middle one has sunk and eroded, and a barrier reef surrounds its lagoon. The oldest has sunk completely, leaving an atoll. The reef grows upward at sea level around each sinking island, which is how real atolls form and is simple enough to simulate. Trade winds set a rough windward side and a calm leeward side.

| On the boat | What you do there |
|---|---|
| Lagoon flats | Sight-casting to bonefish and permit in knee-deep water |
| Reef passes | Current rips; snapper, barracuda |
| Mangrove channels | Snook and tarpon |
| The wall | Trolling for marlin, sailfish, tuna and wahoo over a thousand metres of water |
| The seamount | Sharks; whatever else is down there |
| Weed lines and bird piles | Mahi-mahi under floating debris; bait balls marked by diving birds |

| Off the boat | What it is |
|---|---|
| Resort town | Boardwalk, marina, the club's beach branch |
| Stilt village | A second harbor in the mangroves |
| Volcano trail and crater lake | A hidden freshwater lake with something unique in it |
| Ruined fort, lighthouse, sea caves | Views and caches |
| Smugglers' cove | A trading post that never asks where the fish came from |

**Starter species (20).** Blue marlin, sailfish, yellowfin tuna, wahoo, mahi-mahi, king mackerel, great barracuda, tarpon, bonefish, permit, snook, red snapper, yellowtail snapper, black grouper, goliath grouper, queen triggerfish, lionfish (an invasive, with a bounty), spiny lobster, tiger shark, bull shark. Bait: ballyhoo, pilchard, flying fish.

**Weather.** Trade-wind cumulus, afternoon squall lines, glassy doldrums, and hurricanes.

| Tier | It gets strange |
|---|---|
| 1–3 | Flying fish in numbers that count as weather. A cay that was not on the chart yesterday. |
| 4–6 | A patch of sea where the compass spins and the time of day changes. Crabs that take things off the boat. |
| 7–10 | **The islands walk**: cays drift overnight and the chart is wrong. **The mountain wakes**: pumice rafts, boiling vents, a new island. |

**Why last.** It is the hardest to build well. Clear shallow water shows the whole seabed, so the reef must exist in detail. Vegetation is dense. Beaches need surf. It is the natural first paid expansion.

## 5. What each map costs

Each map needs systems the others do not. This is the real price of a second and third map.

| System | Fjord | Great lake | Archipelago |
|---|---|---|---|
| Ocean, sky, weather, terrain, ecology | Built here | Reused | Reused |
| Ice sheets, snow, cold water | Built here | Reused | — |
| Glacier, waterfalls | Built here | — | Waterfalls reused |
| Deep opaque water | Built here | Reused | — |
| Clear shallow water, reef, surf | — | — | **New** |
| Town generator | Small village | **City kit, new** | Resort variant |
| Large ship traffic | — | **New** | — |
| Changing water level (the seiche) | — | **New** | — |
| Dense vegetation | — | — | **New** |
| Volcano effects, moving islands | — | — | **New** |
| Species, events, kits | 20 + events | 20 + events | 20 + events |

## 6. Shared kit

Every town is assembled by a layout grammar from the same low-poly building kit, re-skinned per map: pier and slip modules, bait and tackle, boatyard, fish buyer, weigh station, Licensing Office, workshop, the club, houses, sheds, a lighthouse, a radio mast. A kit of roughly 40 pieces per map covers it.

## 7. Open questions

1. Is 8 × 8 km right, or does the fjord feel better at 6 × 10? Only sailing it will tell.
2. How many featured seeds per map at release? Five is a reasonable floor.
3. Does a world that differs per server hurt community knowledge ("the halibut hole is at…")? Featured seeds partly answer this; watch it in playtests.
4. Should chaos tier 9–10 be allowed to alter terrain permanently in a world? It would be memorable, and expensive.
