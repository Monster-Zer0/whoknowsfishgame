# Customization

You asked for customizable everything: rods, boats, gear, tackle, clothing. Then you chose the deepest option: modular parts with stats, plus crafting and loot, plus player-made designs.

## 1. Pushback, and the answer to it

That is five systems (modular rods, modular boats, modular characters, crafting with loot, a paint editor), each multiplied by networking, saving and UI. Built as five systems it would consume the whole project.

The plan builds **one system and uses it five times**:

1. **A socket graph.** Every customizable thing is a tree of parts plugged into typed sockets.
2. **A stat pipeline.** Parts carry modifiers; the assembled object has derived stats; gameplay reads only those.
3. **Indexed low-resolution paint.** Every part has a tiny palette-based texture, exactly as on the original PlayStation.

The third point is where the PS1 art direction pays for itself. A painted part is about two kilobytes. A whole custom boat is smaller than one screenshot thumbnail. Designs can therefore be saved inside the character file, sent to every player in the lobby automatically, and shared as a short code.

## 2. The socket graph

A **part** is a mesh with a category, the socket types it fits, the sockets it provides, its paintable regions and its stat modifiers. An **item** is a root part plus whatever is plugged into its sockets, recursively.

| Object | Root | Sockets |
|---|---|---|
| Rod | Blank | Grip, reel seat → reel → spool → line → leader → terminal tackle; guides; tip |
| Boat | Hull | Engine mounts → engines; helm → electronics; deck points → fittings; hold; canopy; lights; flag |
| Character | Skeleton | Head, torso, arms, hands, legs, feet; hat, face, back, belt |
| Houseboat | Hull | Room modules → furniture, tanks, trophy mounts, benches |
| Fish (mutations) | Species body | Morphology sockets: eyes, head, back, belly, tail |

Fish mutations use the same system. A mutant walleye with antlers is a walleye with a part in its head socket.

A part definition is a small data file. The exact format follows the engine; this shows the shape:

```
id:             reel.spin.2500.brass
category:       Reel
fits:           [reel_seat.spin]
provides:       [spool]
mesh:           reels/spin_2500
paint_regions:  [body, handle, spool]
texture:        64 px, 16 colours
stats:          DragMax +6.0 kg, RetrieveRate +0.74 m/turn, LineCapacity +180 m
rarity:         Stock
affix_slots:    1
requires:       Angler licence I
price:          120
```

Parts are data, not code. Adding the two-hundredth reel is a file and a mesh. That matters for agent-driven development, and it is what makes mods possible later.

## 3. Stats

Parts add or multiply. The total is clamped and turned into the numbers gameplay actually uses.

| Object | Stats | What they change |
|---|---|---|
| Rod and tackle | Power, action, length, sensitivity, drag, line strength, line capacity, lure weight and action | Cast distance and accuracy, hook window, width of the tension band, which species respond |
| Boat | Thrust, top speed, turn rate, stability, draft, hull strength per compartment, hold, stations, engine noise | Handling in each sea state, where it can go, how much it carries, how much it scares fish |
| Electronics | Sonar range and detail, radar range, radio range | How much of the "find" step the boat does for you |
| Clothing | Warmth, grip, buoyancy | Cold-water survival, footing on a wet or icy deck, time afloat |

Two rules keep this healthy:

- **Looks are separate from numbers.** Every equipped part has an appearance override, so nobody wears an ugly jacket for its stats.
- **Trade-offs, not ladders.** A stiffer rod casts further and loses more fish at the boat. A bigger engine is louder. There should be no single best build, which is pillar P5.

## 4. Getting parts

| Source | What it gives |
|---|---|
| Shops | Stock parts; inventory depends on the harbor, your licences and reputation |
| Crafting | Parts and upgrades from materials, at a workshop or your houseboat bench |
| Loot | Wreck salvage, chaos-event drops, mutant drops, tournament prizes |

**Rarities.** Stock → Tuned → Custom → Tournament → Cursed. Higher rarities have more affix slots. Cursed parts come from high chaos and pair a strong bonus with a quirk: "+15% drag; your compass spins while this is equipped."

**Materials.** From cleaning fish (scale, bone, oil, skin), from mutants (glow gland, antler, third eye), from salvage (brass, teak, fibreglass, carbon) and from chaos (storm glass, aurora dust, pumice).

**Durability.** Parts wear with use and when things go wrong. Worn parts lose performance and broken parts stop working until repaired. Nothing is ever destroyed, which matches the stakes you chose.

## 5. Player-made designs

### 5.1 Three depths, one format

| Depth | What the player does | Ships in |
|---|---|---|
| **Palette** | Recolour any part by editing its 16 colours | Public playtest |
| **Decals** | Place stamps, stripes, numbers and text on a part; they are baked into its texture | Early Access |
| **Pixel paint** | Paint the part's texture directly, pixel by pixel, on the 3D model | Early Access |

All three produce the same thing: a palette and a small indexed image per part.

### 5.2 Storing and sharing

- A design is stored by the hash of its contents, so identical designs are stored once.
- It lives inside the character save and travels with it.
- When you join a world, other players' games fetch any design they do not already have, in the background.
- A design can be exported as a short code or a file. Steam Workshop comes after Early Access.
- A crew flag is a 64 × 64 design shared by its members.

### 5.3 Moderation

Players will paint things you would not put in a teen-safe game. The first public build ships with: a "hide custom designs" setting that swaps in default palettes, per-player block, report, and a host action to strip a design. This is a release requirement, not a nice-to-have.

## 6. Characters

PS1 characters were often built from rigid segments, one per bone, with no skin deformation. This plan uses that on purpose:

- **It looks right.** It is the authentic look of the era.
- **It makes clothing trivial.** A jacket is a different torso segment and two different arm segments. No skin weights, no clipping fixes.
- **It suits generated assets.** A segment is a small rigid mesh, which is what 3D generators are best at.

Body types are a few proportion presets. Faces are 32 × 32 textures and can be painted. One skeleton and one animation library serve everyone. In first person the camera sits at the head of the same body, so switching views costs almost nothing.

## 7. The houseboat

Your home is a boat, built with the boat system, saved with your character.

- **Rooms** are modules on its deck: cabin, workshop, tank room, trophy wall, galley, sun deck.
- **Tanks** hold live catches, including mutants. **Mounts** hold trophies with their catch cards.
- It carries **storage**, a **crafting bench**, a **paint booth** and your **spawn point**.
- On joining a world it is assigned a slip in the main harbor, inside the sanctuary. You can also cast off and take your entire house into a storm. It is slow, and its contents are never lost.
- Friends can visit; the owner sets permissions.

## 8. Asset rules

Every generated or procedural asset passes an automatic check before it enters the game.

| Asset | Triangles | Texture | Notes |
|---|---|---|---|
| Small part (lure, reel, hat) | 50–200 | 32–64 px, 16 colours | |
| Character segment | 30–120 | 64 px | 15 segments per character |
| Fish | 100–300 | 64–128 px | Swimming is a vertex animation, not a rig |
| Boat hull | 400–1,500 | 128–256 px | Plus a simple collision hull and buoyancy points |
| Building kit piece | 100–600 | 128 px | |
| Tree, rock, prop | 20–200 | 64 px | |

Sockets are named empties in the mesh file. A command-line tool turns raw generated models into conforming ones: it reduces triangles, snaps texture coordinates, shrinks and quantizes textures, checks sockets and budgets, and rejects what it cannot fix.

## 9. Fairness

- Paid expansions add maps and cosmetic parts. They never add power.
- Stat ceilings keep a veteran's boat better, not untouchable, under the Rivals and Mayhem rulesets.
- Characters are portable and editable, so nothing here is protected against cheating in open worlds. Hosts who care use world-bound characters (`../decisions.md`, A9).

## 10. Staging

| Milestone | Customization in the build |
|---|---|
| First playable | Fixed presets. The socket graph exists underneath; no editor yet. |
| Public playtest | Modular rods and boats from shop parts; palette recolour |
| Early Access | Clothing by segment; decals; pixel paint; design codes; houseboat with tanks and trophies; first crafting recipes and rarities |
| After Early Access | Deep crafting and Cursed parts; Workshop; data mods for parts and species |
