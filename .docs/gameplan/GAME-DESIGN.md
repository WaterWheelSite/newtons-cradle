# GAME-DESIGN — Newton's Cradle: The Last Echo

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Newton's Cradle: The Last Echo** |
| Slug | `newtons-cradle` |
| Repository | `https://github.com/WaterWheelSite/newtons-cradle` (private, branch `main`) |
| Output root | `C:\Work\Game-dev\newtons-cradle\.docs\gameplan\` |
| Preset | **Standard** (ASM-001; DEC-001) |
| Package version | 1.0.0 (Gate 1 + Gate 2 + Gate 3 + Gate 5 complete; Gate 4 and Gate 6 honestly `HOLD`) |
| Date | 2026-12-24 |
| Mode | One-go — Checkpoints 1–3 completed without waiting for `"continue"` as explicitly authorized by the user |
| Source material | User brief "Newton's Cradle — The Last Echo" (FACT-USER, 2026-12-24) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section file owns its rules and numbers; this document is the complete master snapshot rebuilt at handoff. If this snapshot and an owning file disagree, the owning file wins and the snapshot must be rebuilt. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** No Unity project, build, automated test execution, moderated playtest or legal/trademark sign-off exists in this session. Gates 1, 2, 3 and 5 pass at design level; Gates 4 and 6 are recorded with honest `HOLD` evidence status. The package is delivered under `newtons-cradle/.docs/gameplan/` and published to the new private repository `WaterWheelSite/newtons-cradle`.

---

## 1. Executive summary

**Newton's Cradle: The Last Echo** is a **2.5D story-driven puzzle adventure** (puzzle primary, narrative adventure influence). In the world of **Resonance**, every object and living creature carries **Motion**, an energy that passes from body to body. An ancient civilization built enormous interconnected mechanical structures to share movement across the world; one day everything stopped and the world became a silent museum. **Nomi**, a tiny copper-and-glass mechanical creature with a single moving sphere inside his chest, accidentally strikes an ancient sphere and creates the first movement in centuries. He discovers he can send motion through spheres, resonators, machines and living mechanisms — including a clockwork bird, a mossy turtle, a sleeping giant and a forgotten mechanical heart.

- **Core action:** Explore a compact side-view diorama; walk to Strike Posts and Release Levers; choose strike power 1–3 and left/right direction; send an integer pulse through relay spheres, gates, living mechanisms and resonators; watch the FIFO chain resolve; wake what the world needs.
- **Core rule:** a striker emits `P = mass × power` (mass 1–3, power 1–3); a relay sphere receiving `P` passes `P_out = mass × floor(P / mass)` in the same direction and stalls if `P < mass`; gates activate when a direction-matching pulse satisfies `threshold <= P <= fragileLimit`; living mechanisms accumulate valid pulses to threshold and emit fixed outputs; resonators store charge up to capacity and release full charge later; `P > fragileLimit` on a fragile node triggers Backlash. Full rules live in `mechanics.md` and `simulation.md`.
- **The one thing that must be fun:** the **planned chain click** — choosing power and direction, predicting the pulse, and watching the network resolve into waking gates and creatures exactly as read.
- **Largest design risk:** pulse arithmetic/network reading feels opaque and turns into trial-and-error, or Backlash makes players afraid to try (RSK-001, RSK-003); mitigated by live Power Ring previews, node inspection, tutorials, lossless Backlash and no-Backlash Relax levels.
- **Largest technical risk:** deterministic chain resolution staying in sync with cinematic pulse presentation and solver verification (RSK-002, RSK-006); mitigated by pure integer event-queue domain model, immutable event-log replay, 100-run determinism tests and BFS validation of all 24 levels.
- **Smallest prototype:** 4-level greybox slice (`LVL-01-01`, `01-02`, `01-04`, `01-05`) plus living-bird and fragile-gate fixtures; 5-player Gate 4 pass test (`test-notes.md` §5).
- **Business model / platform (ASM):** premium one-time purchase, Windows PC (Steam) launch, keyboard+mouse and gamepad, English only, offline single-player; no ads, IAP, subscriptions, live ops or retention notifications (DEC-006, DEC-010).
- **Scope:** 4 chapters × 6 handcrafted puzzles = **24 levels**, 8 fully specified samples, 12 optional Echoes, 3 endings, 28 story beats + 3 epilogues, 17 screens, 118 base art assets (197 visual outputs), 168 animation sheets, 73 SFX bases (86 outputs), 13 music cues (22 stems), 12 store assets and 2 open-licence fonts.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | You are Nomi, the small creature whose single inner sphere started moving again — the first ripple in a silent world — and you can send that movement precisely where it is needed. |
| Player promise | "Nothing in this world moves alone: every strike begins somewhere, and every impact has a destination." |
| Core action | Explore, choose power/direction at Strike Posts, strike or release resonators, wake living mechanisms, inspect chains, restore regions. |
| Core rule | Deterministic directional pulse network with integer mass/power/quantization, thresholds, fragile limits, living accumulation, resonance storage and FIFO outputs. |
| Core loop | Read diorama → Choose post/direction/power or release → Strike and watch chain travel → Gates/creatures wake or Backlash → Next decision or clean stop. |
| Win condition | After a non-Backlash action resolves, all `required` goal nodes are active and `anyOf` count (if present) is met; Solved fires once; presentation settles 0.5 s. |
| Fail condition | Soft Backlash only: accepted-direction pulse `P > fragileLimit` on a Backlash-enabled level stops the chain, restores the pre-action snapshot and offers Try Again/Undo/Reset. Tutorial and all 4 Relax levels disable Backlash. No death, no resource loss. |
| Session target | 20–35 min = 2–4 puzzles + story beat; puzzle 4–8 min; total game 2.5–4 h (ASM-005). |
| Natural stopping point | After each level's 3–6 s afterglow and autosave ("Progress saved"), and after each chapter's closing beat. |
| Audience | Intended 10+ / E10+; core 16–35 puzzle/adventure players; non-violent clockwork world with mild consequence tension (ASM-004; OQ-005). |
| Needs served | Competence, curiosity, calm/relatedness (SDT Research; narrative/restoration heuristics Limited/Heuristic). Needs not targeted: competition, social comparison, FOMO, status spending. |
| Experience Hypothesis | "For players who enjoy story-rich tactile puzzle adventures (mastery seeker + explorer), Newton's Cradle: The Last Echo delivers the fantasy of being the first small motion in a frozen world and choosing where each impact lands, through a deterministic directional pulse network with mass-different spheres, resonators, fragile nodes and living mechanisms, and succeeds if at least 4 of 5 target playtesters can explain how power and mass shape a pulse after the tutorial, solve the sample chain puzzle unaided within 8 minutes, and answer yes to wanting to wake the next region." |

**Classification axes:** puzzle (primary) + narrative adventure influence; level-session model; 4 chapters / 24 handcrafted levels; 2.5D; side-view fixed camera with gentle parallax and Pulse View overlay zoom; 3D-rendered sprites on layered 2D sets; move + strike + release interaction; character-led linear narrative with one final three-way choice; layered complexity; Windows PC keyboard/mouse + gamepad; premium one-time purchase; small team 5–7 people, 9–12 months.

---

## 3. Module Activation Report (owner: `module-activation.md`)

**Counts: 19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED.**

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding & profile | ACTIVE | Core; falsifiable hypothesis and Game Profile. |
| Mechanics & interaction | ACTIVE | Core rules, controls, state, objects, tutorial, hints, recovery. |
| UI & screens | ACTIVE | 17 screens, Power Ring, Pulse View, node inspector, settings, choice. |
| Player experience | ACTIVE | Always-loaded need/psych rationale lens. |
| Prototype & validation | ACTIVE | Gate 4/6 protocol and honest outcomes. |
| Reuse audit | ACTIVE | Portfolio/org inspection and component decisions. |
| Technical architecture | ACTIVE | Unity baseline, systems, save, determinism, CI. |
| Art & asset pipeline | ACTIVE | 2.5D look, asset contract, register, prompts. |
| QA & playtesting | ACTIVE | 77 test cases, solver, device matrix, playtests. |
| Accessibility & localization | ACTIVE | Contrast, patterns, sound-off, motion, text, English keys. |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit, 62 rows. |
| Game feel & reward | ACTIVE | 6-step combo and 18 reward rows. |
| Level & content design | ACTIVE | 24 levels, 8 samples, schema, pipeline. |
| Narrative & world | ACTIVE | 4 cast, 28 beats, 3 endings, restoration. |
| Progression & economy | NOT APPLICABLE | No currency, upgrades, shops or economic decisions; linear chapter unlock and non-economic Resonant/Echo Archive live in `levels.md`/`narrative.md`. |
| Simulation & systems | ACTIVE | Deterministic integer pulse network and chain resolver. |
| AI & procedural systems | NOT APPLICABLE | All 24 levels handcrafted; no runtime AI/generation; solver is authoring/QA tool. |
| Animation & audio | ACTIVE | 168 ANM, 73 SFX bases, 13 music cues, 3 haptics. |
| Monetization & live ops | NOT APPLICABLE | Premium one-off; no ads, IAP, events or live ops. |
| Retention | NOT APPLICABLE | Premium story adventure; no daily loop, streaks, events or notifications. |
| Analytics & privacy | ACTIVE | Opt-in 22-event schema, consent, KPIs, warning rules. |
| Release & legal | ACTIVE | Standard checklist, store, privacy, licences, production. |
| Asset prompts | ACTIVE | Mandatory 485-prompt pack + 2 source-only fonts; zero missing. |

No multiplayer/network was requested; no networking is designed.

---

## 4. Narrative and world (owner: `narrative.md`)

- **Setting:** Resonance, four floating regions: `CHAP-01` The Quiet Workshop (silent clockwork workshop), `CHAP-02` Mossbell Reach (frozen garden with sleeping creatures), `CHAP-03` The Long Ring (vast hall of giant suspended spheres), `CHAP-04` The First Cradle (original world cradle above dawn clouds).
- **World rules:** every object/creature carries Motion; striking a sphere passes momentum onward; mass shapes a pulse; living things have their own rhythms (bird 2, turtle 4, giant 6, heart 6); resonators hold and return motion; the First Cradle is one enormous Newton's cradle connecting all regions; care can be still or moving.
- **Cast (4):** `CH-01` **Nomi** — tiny copper-and-glass mechanical creature with one moving amber sphere inside him (he/him per user brief); wants to keep every bell ringing, flaw: believes more force/motion is always better, change: learns measured cadence and direction. `CH-02` **Vesper** — the Last Hushkeeper, clockwork engineer who deliberately stopped the First Cradle; wants the world safe from another Endless Reaction, flaw: equates silence with peace, change: learns bounded shared cadence can be safe. `CH-03` **Tik** — clockwork songbird with cracked glass wing; wants to fly to the high perch, flaw: rushes at full speed and overshoots, change: learns rhythm/patience; first living companion. `CH-04` **The Warden of the First Cradle** — colossal brass-and-stone guardian with a cradle in its ribcage; wants the first sphere never to fall into another Endless Reaction, flaw: fears its own heartbeat, change: trusts Nomi to set a gentle cadence.
- **Structure:** 28 numbered skippable beats `STB-001..STB-028` (max two short lines each, ≤72 English characters per line) plus three epilogues `EPI-001..EPI-003`.
- **Chapter arc:** Chapter 1 first strike and trail outward; Chapter 2 living mechanisms wake and Vesper appears; Chapter 3 Long Ring reveals the Endless Reaction and Vesper's deliberate stop, midpoint `STB-021` (Nomi's first strike is traveling home to the First Cradle); Chapter 4 reaches the First Cradle and Warden, twelve Echoes, final choice `STB-028`.
- **Mystery boxes:** every chapter's question planted, recalled and answered (`narrative.md` §5).
- **Endings (`DEC-007`, ASM-016):** `ENDING-01` **Let It Rest** (Nomi lets the Cradle settle into stillness; world rests listening; one small sphere keeps moving as a promise); `ENDING-02` **First Light** (strike the cradle at full force; world wakes in a bright wild cascade and something vast opens its eyes); `ENDING-03` **The Living Cradle** (requires all 12 optional Echoes; releases the twelve echoes as a measured cadence; Warden and creatures move in time; no motion alone). All three dignified, unranked, no moral score; `ENDING-03` shows exact missing Echo count until 12/12.
- **Restoration milestones:** `RESTORE-01A/01B` and `RESTORE-02..08` visibly change each chapter's art/ambient state after mapped levels.
- **Tone guardrails:** warm, tactile, gently funny through Nomi/Tik, no guilt/shame/panic, Vesper never villainised, Backlash never harms anyone.

---

## 5. Core mechanics and interaction (owner: `mechanics.md`)

### Player verbs and controls

`CTRL-01` walk; `CTRL-02` interact (open Strike Post Power Ring / use Release Lever); `CTRL-03` choose power 1–3; `CTRL-04` confirm strike; `CTRL-05` toggle Pulse View; `CTRL-06` inspect node/sphere; `CTRL-07` undo; `CTRL-08` hold-to-reset 0.5 s; `CTRL-09` hint; `CTRL-10` pause/back; `CTRL-11` story advance/skip; `CTRL-12` final choice. Keyboard/mouse and gamepad have parity; prompts switch to active device; feedback begins within 100 ms.

### State model

`Boot → MainMenu → ChapterMap → LevelIntro → Explore ↔ StrikePost / PulseView → Solved / Backlash / Paused / StoryBeat → Choice → Epilogue`. Exact transition conditions, boundary cases and Backlash-vs-goal order are in `mechanics.md` §3; **Backlash wins over goal if any node in the same chain exceeds a fragile limit**.

### Objects and mechanisms (`OBJ-001..OBJ-016`)

`OBJ-001` Nomi; `OBJ-002` Light Sphere (mass 1); `OBJ-003` Medium Sphere (mass 2); `OBJ-004` Heavy Sphere (mass 3); `OBJ-005` Resonator (store/release charge); `OBJ-006` Gate; `OBJ-007` Tik the Clockwork Bird (living); `OBJ-008` Frozen Turtle (living); `OBJ-009` Sleeping Giant (living); `OBJ-010` Forgotten Mechanical Heart (living); `OBJ-011` Optional Echo Node; `OBJ-012` Strike Post; `OBJ-013` Release Lever; `OBJ-014` Pulse Lens; `OBJ-015` Fragile Seal; `OBJ-016` Echo Archive Terminal.

### Mechanics list (`MECH-001..MECH-012`)

Explore/Strike Posts; power & momentum; mass quantization; directional impact; resonators; living mechanisms; chain reactions/goals; fragile seal & Backlash; completion/Resonant/Echo Archive; hints/undo/reset/Steady Hand; Pulse View/inspection; Final Motion choice. Each has rules, mastery arc, need + principle + evidence strength and UX risk mitigation in `mechanics.md` §9.

### Tutorial, hints, undo and recovery

- Tutorial: `LVL-01-01` Strike Post/Power Ring, `LVL-01-02` heavy sphere/threshold, `LVL-01-03` chain spheres; no Backlash; skippable/replayable; prompts in `mechanics.md` §6; `LVL-01-04..LVL-02-04` extend direction, resonator, Relax, living bird, turtle accumulation, giant fan-out, heart chain.
- Hints: free unlimited tiers 1→2→3 from solver; tier 1 mechanism, tier 2 next action, tier 3 exact action + predicted chain; never auto-applies; no cost.
- Undo: unlimited persistent-state snapshot undo; Reset/Restart restores level start in <1 s, keeps Echo Archive/story seen; Backlash restores pre-action snapshot automatically.
- Steady Hand assist: after 3 Backlashes on the same level in one session, offered once; raises fragile limits +2 for the attempt and marks safe powers; using it counts as Backlash-equivalent for Resonant only; no effect on Solved/story/ending access.
- Resonant: Solved + `optionalEchoCount > 0` + all optional Echo nodes in level active at Solved + zero Backlashes in attempt (12 levels). No score, stars, currency or leaderboard.

---

## 6. Simulation and systems (owner: `simulation.md`)

- **Model:** deterministic event-driven pulse network; no Unity Rigidbody affects outcomes; each action resolves atomically in a pure integer FIFO queue; presentation replays the returned event log at 120–260 ms per hop with a 1.8 s cap.
- **Units/ranges:** mass 1–3; power 1–3; pulse 1–12; stored 0..threshold; charge 0..capacity; thresholds/fragile limits/output momentum 1–12; capacity 1–12.
- **Strike:** `P = mass × power` (1–9) in chosen direction to `out[dir]`.
- **Relay sphere:** `v = floor(P / mass)`; if `v=0` stall; else `P_out = mass × v` in same direction.
- **Gate:** same-direction pulse, not active, `P >= threshold`, and (`fragileLimit` null or `P <= fragileLimit`) → activate and queue outputs in order. Active gate ignores later pulses.
- **Living:** same-direction pulse, not active, fragile check; `stored = min(threshold, stored + P)`; when stored reaches threshold → activate and queue fixed outputs. Active living ignores later pulses.
- **Resonance:** same-direction pulse, fragile check; `charge = min(capacity, charge + P)`; Release requires `charge >= minRelease`, sends `P=charge` in fixed `outDirection` to `outTarget`, resets charge 0.
- **Fragile/Backlash:** direction mismatch deflects before fragile check; `P > fragileLimit` on matching direction stops queue immediately and sets Backlash; snapshot restored; goals not evaluated.
- **Update order:** validate action → capture snapshot → seed queue → FIFO process (sphere pass/stall, direction deflect, fragile check, gate/living/resonance logic, enqueue outputs) → if Backlash restore snapshot and return; else evaluate goals (`required` all active and `anyOf` count) → Solved once or return; queue cap 64 events.
- **Tuning `PARAM-01..12`:** all `ASM` starting values; calibration plans in `simulation.md` §8. **Validation `VAL-SIM-01..06`:** pulse boundaries, fragile/direction, resonance/living, FIFO/fan-out/cap, 24×100 determinism/BFS, undo/Backlash/Reset.
- **Save continuation:** mid-puzzle state not saved; completed levels, Resonant marks, Echo Archive, story, settings, consent and ending choice are saved; mid-puzzle relaunch restarts level with discoveries kept.

---

## 7. Levels and content (owner: `levels.md`)

- **Chapters and counts:** `CHAP-01` The First Impact (The Quiet Workshop); `CHAP-02` The Sleeping World (Mossbell Reach); `CHAP-03` The Endless Reaction (The Long Ring); `CHAP-04` The Final Motion (The First Cradle). 24 puzzles, 6 per chapter: 3 Tutorial, 13 Standard, 4 Relax (`LVL-01-06`, `02-05`, `03-05`, `04-04`), 3 Story/Boss (`02-06`, `03-06`, `04-06`), 1 Bonus/Spectacle (`04-05`).
- **Progression of ideas:** Strike Post/Power Ring → heavy mass threshold → relay chain → directional fork → resonance store/release → Relax+Echo → living bird → living accumulation → giant fan-out → heart resonance chain → Relax → living chain story → fragile/Backlash → different safe powers per direction → mass quantization+fragile+charge → chained resonators+fragile exact hit → Relax → full Chapter 3 synthesis → dual-direction fragile gates → linked resonators around living relay → three living contributors → Relax → Bonus spectacle → finale with giant, heart and First Cradle gate.
- **Optional Echoes:** exactly **12** `ECHO-001..012` across 12 levels (chapter distribution 1 / 4 / 4 / 3), all solver-reachable in non-Backlash paths; optional counters and `ENDING-03` gate depend on them.
- **8 full samples:** `LVL-01-01` The First Nudge (Tutorial), `LVL-01-04` The Forked Path (Easy), `LVL-01-06` The Quiet Bench (Relax), `LVL-02-02` The Slow Shell (Medium), `LVL-03-03` The Sifting Shaft (Hard), `LVL-03-06` The Endless Reaction (Expert Story/Boss), `LVL-04-05` The Cartographer's Cadence (Hard Bonus), `LVL-04-06` The First Cradle (Expert Finale/Story-Boss).
- **Data format `cradle-level/1`:** validated JSON with spheres, nodes (gate/living/resonance), goals (`required`/`anyOf`), canonical `hintSolution`, story/music/restoration refs, optional Echo count; two machine-readable files (`LVL-01-05.json`, `LVL-04-06.json`) match specs; all 24 validated by local BFS verifier with canonical=BFS minimum and 12 Echoes reachable.
- **Difficulty curve:** sawtooth ramps with 4 Relax relief levels; first-try targets 95% tutorial → 45–55% Expert; action budgets are solver/authoring limits, never player fail conditions.
- **Pipeline:** editor authoring → schema validator → BFS solver/hints/Echo reachability → 100-run replay → human playtest → rejection criteria → Git content versioning and rollback by IDs.

---

## 8. Reward map and game feel (owner: `reward-map.md`)

- **6-step colour combo:** step 1 strike/post tick (`#F2B65A`/`#FFE1A6`, 120 ms, C5, HAP-001) → step 2 relay pass/gate/charge (`#F0A45A`/`#FFD08A`, 180 ms, D5) → step 3 living accumulate/wake/optional Echo (`#F0925C`/`#FFC27A`, 260 ms, E5, HAP-002) → step 4 fan-out/resonator release/fragile safe exact (`#E87862`/`#FFB56B`, 320 ms, G5) → step 5 full ring burst Solved (`#D95A6A`/`#FFD7A8`, 900 ms, A5 + chord, HAP-003) → step 6 gold motes/halo restoration/ending (`#FFD36A`/`#FFF1C9`, 1400 ms, C6 + chord, HAP-003).
- **18 reward rows `DM-001..DM-018`:** post/strike tick, relay pass, gate active, living accumulate, living wake, resonator charge, resonator release/fan-out, fragile safe exact, Level Solved payoff (200 ms quiet dip before chord), Resonant (quiet static badge), chapter restoration, ending epilogue, Backlash comfort, hint, story advance, optional Echo, Living Cradle availability (shown on next Archive/Map view, not stacked), session closure.
- **Rules:** rewards come only from play/discovery, never payment/chance; intensity 4–6 never stacked; every row has exact ms timing, feedback level 1–6, need/principle/evidence strength, reduced-motion variant and colour step; no full-screen white flash; ≤3 flashes/s.
- **Reduced motion:** removes shake, zoom, slow-motion, parallax, particles, card rise, button translate/bounce, Pulse View zoom and pulse-ribbon travel; retains static/fade cues, icons, text and sound.

---

## 9. Screens and UI (owner: `screens-and-ui.md`)

- **17 screens/overlays:** `SCR-SPLASH-01`, `SCR-MENU-01`, `SCR-CONSENT-01`, `SCR-MAP-01`, `SCR-LEVEL-INTRO-01`, `SCR-GAME-01` (Explore/Strike Post/Pulse View), `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-BACKLASH-01`, `SCR-SOLVED-01`, `SCR-SETTINGS-01`, `SCR-ECHO-ARCHIVE-01` (Echo Archive/Story Log/Echo Theatre), `SCR-CHOICE-01`, `SCR-EPILOGUE-01`, `SCR-CREDITS-01`, `SCR-SYSTEM-01`.
- **N/A screens:** shop, purchase/restore, ad offer, daily reward/puzzle, rate prompt, parent gate, notification settings, language selector — none exist in a premium offline game.
- **Design system:** reference 1920×1080 landscape, 16:9–21:9, 64 px safe area, 8 px spacing scale, 48×48 px interactive targets, Power Ring wedges 72 px; 2.5D look elevations `ELEV-0..3` (bevel 0/6/8/12 px, border 3/4/5 px, shadow 4/6/12/20 blur at 25/35/45%); calm indigo/copper/amber/jade palette; verified contrast ratios (cream on surface 10.88:1, cream on deep 14.61:1, deep on copper 5.33:1, deep on jade 5.51:1, danger 5.01:1; full table in `accessibility-localization.md` §2).
- **Typography:** Space Grotesk (display, SIL OFL 1.1 pending proof) + Atkinson Hyperlegible (body, SIL OFL 1.1 pending proof) with Segoe UI/Arial fallbacks; body 24/32 px, 150% mode 36/48 px; no baked text except logo wordmark and input glyphs.
- **Core HUD:** mass/threshold/charge chips with icon/pattern, Power Ring with predicted `P` and target/fragile summary, pulse meter, goal checklist, Echo counter, node inspector, Echo Card, pulse ribbon, Backlash modal.
- **Flow/back:** gameplay Back pauses, never instant quit; popup stack closes top first; focus loss auto-pauses/mutes; 300 ms navigation/strike debounce; focus restored on close.
- **Components:** primary/secondary/icon buttons with full state animations, toggles, sliders, tabs, cards, modals, toasts, meters, Power Ring, chips, Echo Card, hint panel, choice card, level nodes, tutorial hand/ring, direction markers, reticle.

---

## 10. Art direction and assets (owner: `art-assets.md`, `data/asset-register.csv`)

- **Five adjectives:** tactile, clockwork, luminous, airy, wistful. Six worded reference images in `art-assets.md` §1 (frozen workshop at dawn, Mossbell garden, Long Ring, First Cradle at dawn, Nomi close-up, Vesper and Tik).
- **Dimension/representation:** 2.5D side-view; 3D-rendered sprites from 3D blockouts/rigs on layered 2D sets; orthographic-like side camera with parallax; gameplay on a single 2D plane; no runtime 3D meshes required.
- **2.5D look rules:** fixed top-left 45° key light; lit top-left highlight and shaded bottom-right; 4 px `#141B24` outline (6 px large foreground props); 2–4 layers; 2–3 stop gradients; soft drop shadow +6 px right/+8 px down, 12 px blur, 35% `#0B1118`; 8% top-face tilt; bevels 6/8/12 px; press travel equals bevel; elevation `ELEV-0..3`. No flat unshaded final rectangles.
- **Environment stacks:** 4 layers per chapter — `FAR` ×0.15, `MID` ×0.35, `NEAR` ×0.70, `FG` ×1.15 transparent ≤10% edge coverage, each with ambient `ANM-BG-*-LOOP`.
- **Art asset count:** **118 base `AST-*` assets** expanded to **197 visual outputs** (brand 3, backgrounds 16, maps 4, restoration overlays 9, epilogues 3, characters 4 + portraits 4, creatures 3, gameplay objects 10, VFX 8, UI 42, Echo vignettes 12) + **12 store assets** + **2 source-only fonts**. Every asset has contract fields in `data/asset-register.csv`, summary in `art-assets.md` §5, and standalone prompts in `asset-engine.md`.
- **Placeholder policy:** prototype uses `TEMP-ASSET-*` (10 placeholders listed in `test-notes.md` §5); zero `TEMP-ASSET-*` remains in final asset pack/release candidate.
- **Naming/atlas/import:** `ast_<area>_<nnn>_<name>_<state>.png`; `ATL_UI_01` max 4096² padding 8 px; character/creature atlases 2048²; gameplay atlas 4096²; backgrounds standalone 2560×1440 imported max 2048; BC7/ASTC; sRGB; budgets in `art-assets.md` §7.

---

## 11. Animation, audio and haptics (owner: `animation-audio.md`)

- **Animations:** **168 ANM outputs** — 29 core characters (Nomi 8, Vesper 6, Tik 9, Warden 6), 18 creature animations (turtle 6, giant 6, heart 6), 4 camera overlays, 16 background/foreground ambient loops, 9 world restoration overlays, 14 gameplay object/mechanism animations, 16 VFX (including colour steps `ANM-VFX-010..015`), 62 UI/button/screen/overlay animations. Every row has duration, easing, loop, layers, interrupt rule, reduced-motion alternative, sound ID, haptic and priority; exact grid/frame specs in `asset-engine.md`.
- **Audio:** **73 SFX bases / 86 outputs** across UI, movement, gameplay, resonance/Echo/warning, character/creature and world restoration/payoff; **13 music cues / 22 stems** (menu, map, four chapter themes, Tik's Flight, strain drone, Vesper's theme, finale with choice pad, epilogue, credits, logo sting); **3 haptic patterns** (`HAP-001..003`, default off).
- **Audio direction:** warm acoustic-chamber clockwork palette: celesta/music box, harp, felt piano, soft strings, wooden flute-like synth reed, muted brass, small bells, glass resonator tones, mallet-on-metal strikes; no lyrics/vocals; Nomi/Vesper/Tik/Warden motifs and creature vocalisations; no harsh alarms or gambling sounds.
- **Mixing/loudness:** Master 0 dB, Music −6 dB, SFX −3 dB, UI −8 dB, Characters −7 dB, SFX-Live −4 dB; music ducks −6 dB under story/choice/Backlash, −8 dB in Pause; 200 ms quiet dip before payoff chord; max 24 one-shot voices; `-16 LUFS` integrated / true peaks `< -1 dBTP` (`ASM`, verify per platform).
- **Accessibility:** every animation row has reduced-motion replacement; every SFX has sound-off visual/text substitute; whole game completable sound-off; haptics never sole feedback.

---

## 12. Technical plan (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS (`6000.3.x`, exact patch pinned at bootstrap), URP 2D Renderer, IL2CPP Windows x64, Input System, uGUI + TextMeshPro, Unity Localization, Addressables, Test Framework; exact package versions recorded in `Packages/manifest.json`/`BUILD.md` at bootstrap (not fabricated).
- **Assemblies/layers:** `NewtonCradle.Domain` (pure integer pulse/node rules, chain resolver, solver core), `Application` (session FSM, hints, story/Archive/choice), `Infrastructure` (save/settings/consent/analytics queue/logging), `Presentation` (input intent, UI/Power Ring/Pulse HUD, camera/Pulse View, animation/audio), `Content` (level/story/localization data), `Editor` (level editor/solver/validators/debug), `Tests.EditMode`, `Tests.PlayMode`.
- **Systems `SYS-001..SYS-018`:** boot/lifecycle, input intent, pulse-network simulation & chain resolver, node rule engine, session/goal FSM, content loader/validator, solver/hint tool, save/migration, UI stack/Power Ring/Pulse HUD, camera/Pulse View, audio/haptics, story/Archive/choice, analytics consent wrapper, settings/accessibility, localization, diagnostics/performance, build/release pipeline, error handling/recovery.
- **Save `save_v1.json`:** progress IDs, Resonant IDs, tutorial flags, story state (seen/skipped beats, restoration milestones, echoArchive, optionalEchoesFound, choice/ending/epilogues), settings, consent, stats; atomic temp-write with checksum + backup, corruption fallback, migration chain (v1→v2→v3 fixtures), debounced saves after level/story/Echo/settings/choice/pause; mid-puzzle state not saved.
- **Performance budgets (`ASM`):** 60 FPS target / 30 floor at 1080p min-spec (i3-8100/8 GB/UHD 630-class), ≤180 gameplay draw calls, ≤4 GB RAM, ≤8 s cold start, ≤2 s level load, restart <1 s, ≤1.5 GB download / ≤2.5 GB installed, 0 B/frame domain GC, ≤1 GB texture memory, 30-minute soak stable within 5%. Recommended/4K tiers in `technical-plan.md` §5.
- **Platform:** Windows 10 22H2/Windows 11 x64, keyboard+mouse and gamepad, 16:9–21:9 windowed/fullscreen, focus-loss pause/mute, fully offline, local save. Touch/mobile/console/macOS/Linux/WebGL/network/cloud are post-launch/out of v1.0 scope (ASM-002, ASM-020).
- **CI/build:** clean CI compile → EditMode → PlayMode smoke → content validation → asset validation → Windows IL2CPP build → size check → debug strip scan → launch smoke; org `unity-publishing-pipeline` reused with Windows desktop lane to configure (OQ-010); rollback artifact retained.
- **Debug menu:** unlock chapters, complete/Resonant level, set Echo count, force ending, trigger beats, set resonator charge, force Backlash, show solver solution, pulse overlay, teleport Nomi, FPS overlay, reset save, skip tutorial; dev/editor only, stripped by define constraints + release scan (`TC-REL-003`).

---

## 13. Accessibility and localization (owner: `accessibility-localization.md`)

- **Contrast (measured 2026-12-24):** `#F3EAD8` on `#223247` 10.88:1; `#C9D2DA` 8.49:1; `#A6B4C2` 6.15:1; `#F3EAD8` on `#2E455C` 8.28:1; on `#121A27` 14.61:1; `#121A27` on copper 5.33:1, amber 9.66:1, jade 5.51:1; white on pressed jade 4.64:1; success 8.83:1; warning 9.35:1; danger 5.01:1; focus 9.63:1; selected/Echo 12.29:1; Light 10.52:1; Medium 9.66:1; Heavy 4.52:1; Resonance 8.42:1; Living 8.72:1; Fragile 5.01:1; disabled 3.70:1 paired with lock/text. Full table in owner file.
- **Colourblind backup:** Light = sky + single band/ring; Medium = amber + two bands/double ring; Heavy = plum + three bands/triple ring; Resonator = jade + concentric rings + jar icon; Living = coral + scallop + creature icon; Fragile = rust + zigzag + cracked bell; Optional Echo = gold + dashed halo + open-circle; Active/Goal = green + solid outline + check; Locked = lock glyph; plus text labels. `Colourblind Patterns` toggle strengthens patterns/outlines.
- **Other rules:** sound-off full playthrough; reduced-motion toggle removes shake/zoom/parallax/particles/slow-mo/bounce/pulse-ribbon travel and replaces with static/fade cues; Text Scale 100/125/150% without clipping; keyboard-only and gamepad-only full flow with visible focus and no trap; 48×48 px targets at 1080p; independent haptics toggle default Off; high-contrast outlines; ≤3 flashes/s and no full-screen white flash; screen-reader labels/announcements through Windows OS speech bridge interface plus on-screen narrator readout (bridge validation OQ-011); accessible tutorial variants.
- **Localization:** English (`en`) only at launch (ASM-008, DEC-010); every string keyed (`ui.*`, `screen.*`, `level.<ID>.title`, `story.STB-xxx.line1/line2`, `epilogue.*`, `choice.*`, `hint.*`, `error.*`); no text baked into images except logo/glyphs; Space Grotesk + Atkinson Hyperlegible Latin Extended coverage (proof pending); fallbacks Segoe UI/Arial; 35% expansion pseudo-locale test; RTL N/A at launch; integer pulse formatting invariant.
- **Tests:** `TC-A11Y-001..006`, `TC-LOC-001..002` (specified; execution `HOLD`).

---

## 14. Analytics and privacy (owner: `analytics-privacy.md`)

- **Model:** opt-in analytics only; default off; zero events before explicit consent; decline as easy as accept; play unchanged; withdrawal in Settings clears queue and stops future events; no ads, IAP, accounts, cloud, trackers or personal data.
- **22 events `ANL-001..ANL-022`:** app_open, session_start, session_end, consent_changed, tutorial_step, tutorial_complete, level_start, level_solved, level_quit, pulse_strike, resonance_released, echo_activated, hint_used, undo_used, reset_used, backlash_occurred, assist_offered, assist_used, story_beat, setting_changed, ending_chosen, technical_health. Each row has version, trigger, typed parameters, consent category, offline rule, dedupe key and purpose.
- **Privacy:** no PII, location, contacts, account, ad IDs, free text, file paths or tokens; random per-session ID not persisted; offline queue cap 100 dropping oldest; sanitized logs ≤1 MB rotating; collector retention 90 days (`ASM`); data inventory and privacy policy outline in `release-legal.md` §5.
- **KPIs and warning rules:** tutorial completion ≥85%, first-attempt solve targets per tier, abandon ≤15% (warn >25%), Backlash rate ≤30% (warn >40%), hint rate ≤40% (warn >60%), assist offers ≤15% of attempts, chapter continuation ≥70%, crash-free ≥99.5%, save failures ≤0.1%, perf p95 ≤22 ms on ≥90% samples; every warning has owner-assigned **design fix** action — never add pressure, ads or grind.
- **Experiments:** only presentation/tutorial/hint/reward presentation, pre-registered metrics/guardrails/rollback; no manipulative tests; no live config in v1.0; local QA flags only, stripped from release.
- **Tests:** `TC-ANL-001..003` (execution `HOLD`).

---

## 15. Ethics audit summary (owner: `ethics-audit.md`)

- **Coverage:** `EQ-01..EQ-21` all checked across **62 rows `ETH-001..ETH-062`** — product model, mechanics, all 17 screens, story/cast/endings, analytics, accessibility, audio/animation/art, settings and consent.
- **Result:** **62 PASS (design), 0 open FIX**; runtime re-audit `HOLD` until Gate 6 (`TC-ETH-002`).
- **Key hard-rule evidence:** no paid randomness/gambling look-alikes; no fake urgency/countdowns; no pay-to-win/paywall (premium, all 24 levels + 3 endings included); no guilt/shame copy; clean session stops; truthful exact previews; no purchase prompts in play/tutorial/failure; no ads/IAP/continue offers/paid hints/notifications/streaks; children protected (no accounts/ads/IAP/social, minimal data); accessibility complete; consent opt-in and withdrawal; no guaranteed retention/revenue claims.
- **Thank You Test:** player leaves with a fair personal pulse "aha", warm living companions, optional Echoes chosen rather than pushed, and a clean stop without spending beyond purchase, ads, FOMO or guilt; final confirmation awaits real playtest (`TC-PT-001`, OQ-004).

---

## 16. QA, validation and gate outcomes (owner: `test-notes.md`)

- **77 test cases** across 15 areas: input (2), gameplay/rules/simulation (20), UI (7), levels/content (5), narrative (5), save (4), accessibility (6), localization (2), analytics (3), audio (3), animation (3), art (3), performance (3), platform (3), ethics/release/playtest/traceability (`TC-ETH-001..002`, `TC-AS-001`, `TC-REL-001..003`, `TC-PT-001`, `TC-QA-001`). All have steps, expected result, type, priority and platform.
- **Coverage vs preset:** Standard applies; economy/ads/retention/mobile/network N/A. Solver validation is 24 levels × 100 runs + BFS shortest-solution checks; economy/ad simulators N/A.
- **Playtests:** Round 1 prototype (5 target players, 30-min protocol, Gate 4 thresholds, pulse prediction check); Round 2 vertical slice/content (5–8 players incl. ≥2 accessibility/low-skill testers). Consent/guardian rules and no-PII notes included.
- **Gate 4 outcome:** `HOLD — awaiting prototype test results` (OQ-004); no prototype built or tested here.
- **Gate 6 outcome:** `HOLD — verification pending`; 11 required verification items in `test-notes.md` §7 (build/CI, content/BFS/determinism, Gate 4, P0/P1 tests, performance/soak, accessibility, ethics re-audit, analytics consent, legal/store/licences/rating, smoke 12/12/debug strip, asset-engine coverage/TEMP scan).
- **Package validation executed:** `tools/verify_level_solutions.py` — ALL 24 canonical solutions valid, BFS minima match, 12 optional Echoes reachable; `tools/validate_package.py` — PASS, zero errors (requirements, registers, 17 screens, 24 levels, 28 story beats, 12 Echoes, 485 prompt rows + 2 fonts, asset register, JSON/spec match, no forbidden placeholders, reference resolution, traceability, registry coverage).

---

## 17. Release, legal and production (owner: `release-legal.md`, `registers/policy-register.md`)

- **Policy rows `POL-001..POL-012`:** Steam store assets, store page, age/content survey, controller support, cloud save (post-launch optional), GDPR-style data protection, CCPA/CPRA, COPPA, WCAG 2.2 AA, ESRB/PEGI ratings, Windows 10/11, Unity licence terms. Each has URL, date recorded, conservative value, owner and review date; **verify current platform policy** at submission.
- **MVP scope:** 24 levels, all 17 screens, all mechanics/objects, 4 chapters, 28 beats + 3 epilogues, English, Windows PC, all 118 base assets/168 ANM/86 SFX outputs/22 music stems/12 store assets, local save/backup/migration, keyboard+mouse+gamepad, opt-in analytics. **Cut list:** VO, extra launch languages, cloud/accounts/achievements, mobile/console/other PC OS, full remapping, extra epilogue scenes, live ops, multiplayer, mod support, speedrun/score mode.
- **Post-launch:** maintenance only; optional Update 1 stability/a11y (weeks 1–4), Update 2 localization pack (weeks 5–10, conditional), Update 3 optional content/quality pack (weeks 9–16, conditional); every update uses CI gates and rollback artifact; no live events or paid randomness.
- **Production:** RACI roles; milestones M0 design baseline (done) → M1 prototype T0+2 wk → M2 vertical slice T0+7 wk → M3 content T0+21 wk → M4 beta T0+25 wk → M5 soft launch/demo T0+28 wk → M6 launch T0+29–32 wk → M7 post-launch 90 days (buffer to 36–48 wk, ASM-007). Budget envelope $280k–$450k `ASM` (208 person-weeks + contractors/hardware/legal/contingency) — verify with vendors. 15 risks `RSK-001..RSK-015` active.
- **Store/launch:** Steam checklist with 12 `STORE-*` assets, short description (206 chars), long description, 6 feature bullets, What's New template, 16 keywords/tags, differentiation, trademark/similarity pending OQ-001 (generic "Newton's cradle" risk), 7-beat 30-second preview video storyboard, 5 real-gameplay screenshot plan, soft-launch 2–4 week gates (Proceed/Tune/Fix/Stop), 90-day plan, rollback.
- **Legal/privacy:** age-rating prep (E10+/PEGI 7–12 pending OQ-005), data inventory (local save/settings, opt-in analytics + queue, sanitized logs, playtest notes, storefront purchase data, support messages), privacy policy outline, consent flow, children rules, no-ads/no-IAP disclosures, licence register `LIC-001..LIC-015` (engine/packages/fonts/art/audio/tools; proofs pending), IP/trademark clearance pending, support/incident process, sign-off table with pending legal reviewer.
- **Standard legal depth:** checklist-level; legal/trademark/rating sign-off explicitly pending, not claimed.

---

## 18. Reuse and asset engine (owners: `reuse-register.csv`, `asset-engine.md`)

- **Reuse audit (23 candidates):** `ORG-PIPE-01` `WaterWheelSite/unity-publishing-pipeline` REUSE as build/release tooling (README proves six targets incl. Linux desktop, not Windows — Windows lane to configure, OQ-010); `ORG-SKILLS-01` reference-only REUSE; Unity Input System, URP 2D, TextMeshPro, Unity Localization, Test Framework, uGUI, Addressables CONFIGURE; `CMP-001..CMP-015` game systems/assets NEW (local portfolio has docs/authoring scripts only; no runtime code/assets). No component claimed without evidence.
- **Asset engine:** `asset-engine.md` is mandatory and final. **Summary:** total generated outputs **485** = 197 visual AST outputs + 168 animation sheets + 86 SFX variants + 22 music stems + 12 store assets; plus **2 source-only font entries**. Coverage table: every group has 0 missing; **"Coverage result: PASS — zero missing prompts"**; prompt check failures 0; no `TEMP-ASSET` in final pack. Batches: 1 visual, 2 animation, 3 SFX, 4 music, 5 store, 6 source-only fonts.

---

## 19. Registers snapshot

| Register | Count | Status / note |
|---|---|---|
| `registers/requirements.md` | 32 (`REQ-001..REQ-032`) | P0–P2; all atomic, measurable, linked to tests; status `Specified` (execution `HOLD`). |
| `registers/id-registry.md` | Generated from all package IDs | Types/counts listed inside; every entity ID has owning file, reference count, status `Specified` or `Planned`. |
| `registers/assumptions.md` | 24 (`ASM-001..ASM-024`) | All `Open` pending user confirmation/measurement; key values: Standard preset, Windows PC launch (ASM-002), premium model (ASM-003), 24 levels (ASM-006), pulses `P=m×power` and relay quantization (ASM-010), gate `threshold <= P <= fragileLimit`/Backlash (ASM-011), resonance capacity/release (ASM-012), compact diorama reachability (ASM-013), lossless Backlash rules (ASM-014), 12 Echoes/Resonant/third ending (ASM-015/016), perf budgets (ASM-017), 3D-rendered sprite pipeline (ASM-018), text+wordless vocals (ASM-019), local save (ASM-020), prototype/prediction/hypothesis thresholds (ASM-021..024). |
| `registers/decision-log.md` | 15 (`DEC-001..DEC-015`) | Standard preset, separate repo/folder, 2.5D pre-rendered sprites, deterministic pulse network, 24 levels, premium PC model, 3 endings, no stars + Resonant, 4-layer 2.5D look, English launch, repo creation, Unity 6 LTS baseline, lossless Backlash, opt-in analytics, org pipeline reuse. |
| `registers/open-questions.md` | 11 (`OQ-001..OQ-011`) | Title/trademark ("Newton's cradle" generic), team/budget, storefront lane, prototype result, age rating, VO, epilogue asset scope, Resonant extra reward, remapping, Windows pipeline validation, screen-reader bridge. |
| `registers/risk-register.md` | 15 active (`RSK-001..RSK-015`) | Opacity/readability, presentation drift, Backlash anxiety, difficulty spikes, art production, queue/loop bugs, save corruption, performance, accessibility, scope creep, narrative tone, policy change, solver lateness, privacy/consent, title/trademark weakness. |
| `registers/policy-register.md` | 12 (`POL-001..POL-012`) | Source URL, date recorded, conservative value, owner, review date; all require current-policy verification at submission. |
| `registers/traceability.csv` | 80 links across 32 REQs | Every REQ links design/system/component/asset-or-data/test; validator passes. |

**Gate outcome snapshot:** Gate 1 PASS (design); Gate 2 PASS; Gate 3 PASS (design); Gate 4 **HOLD**; Gate 5 PASS (design); Gate 6 **HOLD**. **Checkpoints:** 1 Profile, 2 Design, 3 Prototype result/handoff all completed internally in one-go mode; Gate 4/6 items remain honestly open.

---

## 20. Traceability summary (owner: `registers/traceability.csv`)

- **Depth:** Standard (core requirements): every one of the 32 `REQ-*` rows maps to at least one design ID, system ID (`SYS-*`), component ID (`CMP-*`), asset/data reference and test ID (`TC-*`). 80 requirement→test links cover all applicable areas; inactive areas (economy/ads/retention/touch/mobile/network) are N/A with reasons.
- **Validation:** `tools/validate_package.py` verifies all traceability test IDs exist in `test-notes.md`, every REQ appears, link fields are non-empty, all screens/levels/story beats/12 Echoes/asset-engine rows/asset register/ID references resolve. Result: **PASS, zero validation errors**.
- **Execution status:** all links are design-specified (`Specified - verification pending`); no test is marked passed without build log/playtest evidence.

---

## 21. Deliverable manifest summary (owner: `deliverable-manifest.md`)

| Status | Deliverables |
|---|---|
| Written | `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `reuse-register.csv`, `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `test-notes.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `simulation.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `analytics-privacy.md`, `release-legal.md`, `asset-engine.md`, `deliverable-manifest.md`, all 8 registers, 2 level JSON files, `data/asset-register.csv`, tools scripts, repo README/.gitignore. |
| N/A — reason | `economy.md` (no currency/economy), `ai-procedural.md` (handcrafted levels, no runtime AI), `monetization.md` (premium, no ads/IAP/live ops), `retention.md` (no daily loop/streaks/notifications). |
| HOLD — verification pending | Gate 4 prototype test evidence (`OQ-004`); Gate 6 build/test/performance/accessibility/ethics re-audit/legal/trademark/age sign-off (`OQ-001`, `OQ-005`, `OQ-010`, `OQ-011`). |

Every manifest row is `Written` or `N/A — reason`; no empty placeholder files were created for inactive modules.

---

## 22. Final self-check

- [x] Output root resolved to `C:\Work\Game-dev\newtons-cradle\.docs\gameplan\` and recorded in `PROGRESS.md`; no save-location question asked; existing Laser Escape and Balance Beam packages untouched (DEC-002).
- [x] Gates processed in three checkpoints (Profile, Design, Prototype/handoff); one-go mode made no `"continue"` waits; Gate 4 and Gate 6 recorded honestly as `HOLD` with required verification items.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; all active modules have their files; inactive modules marked N/A with reason.
- [x] All registers current: 32 REQs, 24 ASMs, 15 DECs, 11 OQs, 15 RSKs, 12 POLs, 62 ETHs, 80 traceability links; Ethics audit has 0 open FIX at design stage.
- [x] `id-registry.md` generated and covers all package entity IDs; `tools/validate_package.py` reports PASS with zero errors; `tools/verify_level_solutions.py` reports ALL 24 canonical solutions valid, BFS minima match, 12 optional Echoes reachable.
- [x] `GAME-DESIGN.md` is complete current master snapshot; `asset-engine.md` has 485 prompt rows + 2 source-only fonts, coverage PASS, missing 0, prompt check failures 0, zero `TEMP-ASSET` in final pack.
- [x] No fabricated build, test, playtest, rating, licence or trademark sign-off; required evidence assigned to owners and milestones in `PROGRESS.md` and `release-legal.md`.
- [x] Repository `WaterWheelSite/newtons-cradle` (private) created and package pushed to `main`; no Claude branding/attribution in repo files or commit messages per user preference.

**Handoff:** Design and implementation plan complete. Next owner actions: review/confirm `ASM-001..ASM-024`, bootstrap Unity and pin versions, run the 4-level prototype Gate 4 playtest (`OQ-004`), then resolve remaining OQs by milestone. Prototype and release statuses remain `HOLD` until real evidence exists.
