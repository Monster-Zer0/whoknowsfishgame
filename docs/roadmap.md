# Roadmap

## 1. The arithmetic

- You have about 520 hours in the next twelve months.
- The closest structural precedent is Valheim: a procedural world, low-resolution assets under modern lighting, boats, ten players, portable characters, player-hosted and dedicated servers. It began as a solo project in 2017 and reached Early Access in February 2021 with five people.
- Your design is larger than Valheim's in several directions: sixteen players, free movement on shared boats, PvP rulesets, a trading economy, paint editors, three maps.
- Agents change how fast code gets written. They do not change how fast you can play, look and decide. Everything visual, and everything about feel, is limited by your ten hours.

**Twelve months buys a public playtest of one map. It does not buy an Early Access release of the game in `decisions.md`.**

## 2. Two baselines

| | A: recommended | B: the date holds |
|---|---|---|
| Month 12 | A free public playtest on Steam | A paid Early Access launch |
| Early Access | When M4's exit tests pass; my estimate is month 18 to 24 | Month 12, with the cuts in §5.2 |
| Risk | The date you wanted moves | A thin build spends your launch |

I recommend A. An Early Access launch is the one moment Steam gives a small game visibility, and reviews from that week follow it for good. Baseline B is laid out honestly below in case the date matters more than I know.

## 3. Milestones

Milestones end when their exit tests pass, not when the calendar says so.

### M0 — Prove it (weeks 1–6, about 60 of your hours)

**Scope.** Engine installed, both lanes working, and the risk slice: one boat, a storm sea, two networked players, a generated fjord, and one frame of the intended look.

**Exit tests. All five must pass.**

| # | Test | Pass means |
|---|---|---|
| 1 | **Deck** | Two networked players walk the deck of a boat in a storm sea for ten minutes at 150 ms latency and 2% packet loss. Nobody falls through; other players jitter less than 5 cm; boarding and going overboard work. Then again with a second boat alongside. |
| 2 | **Sea** | A server with no graphics card floats a boat. On a client, the water drawn under the hull matches the server's to within 10 cm. Water is cut out of the hull interior. |
| 3 | **Look** | One frame of sea, sky, fjord wall, a boat and two crew that you approve as a style, and it holds up in motion. |
| 4 | **World** | A generated 8 × 8 km fjord, sailed end to end at 30 fps or better at Steam Deck settings and 60 fps on a GTX 1660-class card. |
| 5 | **Loop** | Agents run engine tests, reference pictures and a soak overnight on your PC and leave a report you can review in half an hour. |

**Gates.**

- Two or more failures by week 8: switch to the fallback engine and keep the core.
- A failed look test: change the art rule before building anything else.
- If you ran the Bevy challenger (`tech/engine-decision.md` §9), compare here.

### M1 — First cast (months 2–4, about 110 hours)

**Scope.** The trip loop for one to four players. Fjord v1 with one village. Skiff. Cast and retrieve. Six species and a first ecology. Hold, sell, bank. Day and night, first weather. Player-hosted Steam lobby. Character save.

**Exit.** Four friends complete three trips in one session with no blocker, and at least three of them ask to play again. A solo trip holds your interest for thirty minutes.

This is the fun gate. If it fails, more content will not fix it.

### M2 — Crew (months 5–8, about 170 hours)

**Scope.** Eight to sixteen players and a dedicated server. Center console. Flooding, bailing, sinking, salvage. Trolling and traps. Chaos tiers 0 to 3, the director, eight event cards, the personal storm. First licences. Modular rods and boats from shop parts; palette recolour. Proximity voice, text chat, mute, block, kick. Town v1. The featured-seed pipeline with three approved seeds. The Steam page goes live.

**Exit.** Twelve players for ninety minutes on a dedicated server with no desync. The two-hour bot soak passes. A stranger can say what a personal storm means without being told.

### M3 — Public playtest (months 9–12, about 170 hours)

**Scope.** Onboarding, settings, controller and Deck polish, performance, stability. Twelve species, ten genes. The club, first version. Photo mode, first version. Hide-custom-designs. Opt-in telemetry and a feedback form.

**Exit.** The Steam Playtest is open. Targets: 99% of sessions crash-free; median session of 45 minutes or more; 40% of testers complete three trips; a wishlist count worth launching on (§7).

### M4 — Early Access (from month 13; estimated to finish between months 18 and 24)

**Scope.** Ice, harpoon and cast net. Workboat. Houseboat with tanks and trophies. Tiers 0 to 6, twenty-five cards, the fjord's first set-piece. Twenty species, twenty-five genes. Clothing, decals, pixel paint, design codes. First crafting and rarities. The Rivals ruleset, tournaments, trading, crews, catch cards. World-bound characters. Full moderation. Ready for translation.

**Exit.** The Early Access column of `design/game-design.md` §14 is met, and you would defend the build in its own reviews.

### M5 — Toward 1.0

The great lake. The archipelago as the first paid expansion. Tiers 7 to 10. The Mayhem ruleset. Workshop. Deep crafting and Cursed parts.

## 4. Why this order

1. **Risk first.** The five things most likely to kill the project are tested in six weeks, before any content exists.
2. **Fun second.** M1 proves that one trip is worth taking before anything is built on top of it.
3. **The north star throughout.** The world is in every milestone. The featured-seed pipeline arrives in M2, so a beautiful fjord exists before the public sees anything.
4. **Depth last.** Customization depth, crafting and the economy come after the loop they decorate is proven.

## 5. Cuts

### 5.1 The order things go when a milestone runs late

1. Pixel paint (keep palettes and decals)
2. Houseboat interiors (keep the slip and storage)
3. Crafting depth
4. Consignment stalls (keep direct trades)
5. Crews
6. Methods beyond casting, trolling and traps
7. Polish on one camera (pick first or third person and finish it; leave the other merely working)
8. Chaos tiers above 6
9. The player cap, from sixteen to eight

**Never cut:** the sea, movement on deck, the trip loop, the personal storm, moderation.

### 5.2 What baseline B ships at month 12

The M2 scope with M3's polish. Not in it: houseboat, crafting, decals and pixel paint, clothing, ice, harpoon and nets, tournaments, trading, crews, the Rivals and Mayhem rulesets, and every chaos tier above 3.

That is a co-op fishing game on one map with light customization. It would launch into a niche where a $5 game already has millions of players, with most of what sets yours apart still missing. That is the argument against B.

## 6. Money

Year one, against your $2k to $10k.

| Item | Lean | Full | Note |
|---|---|---|---|
| Agent subscriptions and usage | $1,200 | $3,000 | The engine of the whole plan |
| Model, texture and audio generators | $200 | $600 | |
| Ocean asset and small code assets | $240 | $450 | Crest; a voice plugin if Steam voice disappoints |
| Music and sound licences | $200 | $1,000 | |
| Steam fee | $100 | $100 | |
| Capsule and key art by a human illustrator | $500 | $1,500 | The one place I would insist on a human |
| Steam Deck for testing, if you lack one | $0 | $550 | |
| Test server hosting | $60 | $240 | |
| Contractor: an animation set or a technical-art pass | $0 | $2,500 | Where generated assets are weakest |
| **Total** | **$2,500** | **$9,940** | |

## 7. Market and launch

**The market moved in August.** How to Fish, a chaotic co-op fishing game at $5, launched on 20 August 2026 and passed a million players in two days, with a reported Steam peak between 268,000 and 370,000. Two things follow:

- Demand for fishing with friends where things go wrong is proven.
- The cheap, chaotic slot is taken. Your difference has to be the things that game does not have: a place worth sailing across, crews on real boats with something to lose, and gear that is unmistakably yours. Lead with the world. That is your north star anyway.

**Sequence.**

| When | What |
|---|---|
| M0 | Choose the title. Check trademarks. |
| M2 | Steam page live with real footage. Start collecting wishlists. |
| M2 onward | Short clips of things going wrong. Chaos is the marketing; build a clip key early (it shares code with the bug-report key). |
| M3 | Public playtest. |
| Between M3 and M4 | A Steam Next Fest demo. |
| M4 | Early Access. |

**Wishlists.** A commonly cited rule of thumb is seven to ten thousand before launch to be surfaced by Steam. Treat that as folklore until you check current data at M2, then set a real target.

**Generated art.** Steam requires you to disclose generated content, and part of the audience is hostile to it. Curate hard, keep the style coherent, and pay a human for the capsule. Whether generated assets can be copyrighted is unsettled in several countries; get advice before launch.

## 8. Risks

| # | Risk | Likelihood | Impact | First tested | Response |
|---|---|---|---|---|---|
| 1 | Scope against your hours | Certain | Fatal if ignored | Now | Baseline A; exit-gated milestones; the cut list |
| 2 | Tests pass and the game is not fun | Medium | Fatal | M1 exit | Fun gate before content; feel-only weeks |
| 3 | Procedural worlds come out bland | High | High | M1 postcards | Landmarks, scoring, featured seeds. Worst case: ship curated seeds only. |
| 4 | The art rule looks like a mistake | Medium | High | M0 test 3 | Change the rule before any content is made |
| 5 | Movement on deck does not hold up | Medium | High | M0 test 1 | Fall back to fixed stations in heavy seas |
| 6 | The agent-written codebase rots | Medium | High | Trend metrics | Workflow rules; cleanup weeks |
| 7 | The market: a crowded niche, and a trend that may pass | Medium | High | M2 page response | Lead with world and boats; test in public early |
| 8 | Chaos spillover used for griefing | High | Medium | M2, M3 with strangers | Visible storms, sanctuaries, host tools |
| 9 | Vendor: Unity terms or transition | Low to medium | High | — | URP, one pinned LTS, portable core |
| 10 | Steam Deck performance | Medium | Medium | M0 test 4 | Quality tiers; cloud quality goes first |
| 11 | Generated assets, especially animation | Medium | Medium | M1 | Segmented PS1 characters, one skeleton, contractor budget |
| 12 | Moderation of paint and voice | High | Medium | M3 | Tools are a release requirement |
| 13 | Home-hosted performance | Medium | Medium | M2 soak | Dedicated server; stated host minimum |
| 14 | Editable saves | Certain | Low | — | Per-world records; world-bound option |
| 15 | Backlash or legal trouble over generated art | Medium | Medium | M2 page | Disclosure, human key art, advice before launch |
| 16 | You | — | Fatal | — | Docs are product; gates carry slack; hire before you are the bottleneck |

## 9. What I need from you

1. **Engine.** Accept Unity, or run the Bevy challenger alongside M0.
2. **Baseline.** A or B.
3. **Your PC.** Can agents run on it overnight? This decides how fast lane B moves.
4. **The title.**
5. **The first four friends** for M1.
