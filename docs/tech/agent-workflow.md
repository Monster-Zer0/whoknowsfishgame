# Working with agents at ten hours a week

## 1. The real constraint

Ten hours a week is about 520 hours of you in a year. Agents can write code around the clock. They cannot tell you whether the game is fun, whether the sea is beautiful, or whether a joke lands. **Checking is the bottleneck, not writing.**

So the whole plan is arranged to move checking away from you and onto tests, and to spend your hours only on what a human must judge.

## 2. Two lanes

| | Lane A: the core | Lane B: the shell |
|---|---|---|
| What | World generation, ecology, weather, chaos director, items, fishing rules, saves, data, tools, docs | Rendering, physics, netcode, UI, audio, Steam |
| Where agents run | Anywhere, including cloud sessions like the one that wrote this plan | Your PC, with the engine installed |
| Loop | Edit → build → tests → images and metrics. Seconds to minutes. | Edit → compile → engine tests → screenshots and captures. Minutes. |
| When | Any time, unattended | Whenever your PC is on: evenings with you, overnight without you |

Lane B can be a local Claude Code session using Unity's official plugin, or a cloud session connected to your PC through Remote Control. Queue its tasks before bed and read the report at breakfast.

This split is the answer to Unity's main weakness. It also means that about half the project never depends on your PC being on.

## 3. What "done" means

A change is done when all of these hold:

1. It builds with no warnings.
2. Its tests pass, and it added a test, a scenario or a reference picture for what it changed.
3. Data and assets pass validation.
4. The acceptance check written before work began is met and shown: a number, a log or a picture.
5. Any docs it made stale are updated.
6. It says plainly what was not done and what it is unsure about.

## 4. Rules for a codebase nobody reads

You will not review most of this code, and neither will anyone else until you hire. These rules are what keep it alive. CI enforces the ones it can.

| # | Rule | Why |
|---|---|---|
| 1 | The core never references the engine | It stays testable anywhere and portable to the fallback engine |
| 2 | One bootstrap scene; everything else is created from code and data | Scenes and prefabs are the files agents corrupt |
| 3 | Agents never hand-edit engine-serialized files; changes go through editor scripts or the command line | Same |
| 4 | Nothing is wired by hand in an inspector; assets load by name | Hand-wired references fail silently at runtime |
| 5 | Shaders and UI are text, never visual graphs | Agents can read, diff and fix text |
| 6 | Data is text with a schema | A bad species file fails in CI, not in a playtest |
| 7 | Versions are pinned; upgrades happen at milestone boundaries as their own task | Churn is the main way agents go wrong |
| 8 | No new dependency without a short written decision | Each dependency is a future breakage |
| 9 | Every system has a one-page README: what it does, what it owns, how to test it | This is the onboarding document for agents now and hires later |
| 10 | Decisions are recorded with their reasons | Otherwise they get silently re-made |
| 11 | No feature lands without a test, a scenario or a reference picture | Unchecked work is unfinished work |
| 12 | One task, one branch, one pull request; CI must pass | Small changes are reversible |

## 5. Your week

| Hours | Activity | What it is |
|---|---|---|
| 4 | **Play** | Two sessions: one alone, one with people. Use the bug-report key constantly. |
| 2 | **Direct** | Write or approve next week's task briefs and rank them. |
| 1.5 | **Look** | Approve postcards, reference pictures and generated assets. |
| 1 | **Decide** | Read the weekly report; answer open questions; accept or reject recorded decisions. |
| 1.5 | **People** | Playtesters, community, the Steam page. Grows from month six as Direct shrinks. |

## 6. What only you can do

- **Taste.** Is it fun, beautiful, funny?
- **Priorities.** What gets cut.
- **People.** Finding eight to sixteen humans to play together.
- **Money and the store.**
- **Anything irreversible.**

Everything else should be delegated, including the weekly report that tells you what needs your attention.

## 7. A task brief

```
Goal:        One sentence.
Why:         Which pillar or exit test this serves.
Acceptance:  A number, a log line or a picture that proves it. Written first.
Out of scope: What not to touch.
Lane:        A (anywhere) or B (your PC).
Read first:  The docs and system READMEs that apply.
```

Example:

```
Goal:        Boats flood through hull holes and sink.
Why:         Pillar P2; M2 exit test.
Acceptance:  Scenario "three holes" sinks a center console in 90–150 s;
             bailing by two bots keeps a one-hole skiff afloat for 10 min.
Out of scope: Visuals of water inside the hull.
Lane:        A.
Read first:  architecture.md §3.4, game-design.md §7.
```

## 8. Playtests

| Rhythm | Who | What |
|---|---|---|
| Weekly | You, alone | 45 minutes on the weekly build |
| Every two weeks, from M1 | Four friends | The trip loop, three times |
| Monthly, from M2 | 8 to 16 people | A full session on a dedicated server, rotating rulesets |
| Before the public playtest | Strangers | Chaos spillover, PvP and moderation can only be tested on people who are not your friends |

## 9. How this way of working fails

| Failure | Early sign | Response |
|---|---|---|
| Tests pass and the game is bad | You stop wanting to play the weekly build | Stop features. One week of work on feel only. |
| The code rots | Tasks take longer each month; fixes break other things | A cleanup week every milestone. Track build time, test time and size per system. |
| Agents build the wrong thing quickly | Reports describe work you did not ask for | Tighter briefs, acceptance check written first |
| The core outruns the game | Systems exist that you cannot play | Nothing counts as done until it is playable in the weekly build |
| Usage costs run away | Monthly spend above plan | Set a cap. Smaller tasks. |
| You burn out | Skipped weeks | Milestones are gated by exit tests, not dates. A skipped week moves nothing but the calendar. |

## 10. Automation to set up in M0

- CI for lane A on every push: build, plus test layers 1 to 4 from `architecture.md` §9.
- A nightly job on your PC for lane B: layers 5 to 7.
- A weekly build pushed to a private Steam branch for playtesters.
- A weekly report written by an agent: what changed, test and performance trends, and the questions that need you.
