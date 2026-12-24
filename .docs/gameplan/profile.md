# Game Profile — Newton's Cradle: The Last Echo

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-24
Output root: `C:\Work\Game-dev\newtons-cradle\.docs\gameplan\`
Source brief: user message "Newton's Cradle — The Last Echo" (FACT-USER, 2026-12-24).

## Identity

- Working title: **Newton's Cradle — The Last Echo**
- One-line concept: A 2.5D side-view story puzzle in which Nomi, a tiny mechanical creature with a single moving sphere inside him, restores movement to a frozen world by creating deliberate chains of momentum that awaken machines and living creatures.
- Repository: `WaterWheelSite/newtons-cradle` (private, created 2026-12-24; DEC-011).
- Profile version: 1.0 (Gate 1 complete; full Standard design package delivered in the same one-go run).
- Status: design package complete (Gates 1–3 and 5); prototype and release verification `HOLD` pending real build evidence.

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)

- Primary player types: **mastery seeker** (reading mass, direction, power and timing to make a chain land exactly) and **explorer** (what is frozen here, what happens when it wakes, why did the world stop?).
- Secondary player types: **narrator-immersed player** (relatedness with Nomi, Tik, Vesper and the Warden) and **relaxer** (calm, untimed side-view mechanical world; four Relax levels with no backlash).
- Top three needs served:
  1. **Competence** — a deterministic, legible momentum network where a planned strike resolves into a clean chain; the player can predict the result and feel clever when it lands (`ASM`; Research: self-determination competence; Heuristic: flow and clear feedback).
  2. **Curiosity** — every sleeping creature and frozen machine is a small mystery, and the world's silence has a deliberate reason (`ASM`; Heuristic: information-gap curiosity and narrative transportation).
  3. **Relatedness / calm** — waking living mechanisms is an act of care; Nomi, Tik, Vesper and the Warden make the world feel inhabited rather than mechanical (`ASM`; Limited: restorative/narrative game research; Heuristic: narrative transportation and peak-end).
- Needs intentionally not targeted: social comparison, leaderboards, competitive urgency, FOMO, streak pressure, gambling-style variable rewards, spending-driven status.
- Why this player chooses this game: the identity is **movement as a way of caring for a living world** — every strike is a choice about what wakes next, and every chain is a visible consequence. The contrast between a silent museum and a waking world gives puzzle solving emotional weight.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each puzzle gave them a fair 'aha' about how motion travels, the creatures they woke felt like companions rather than switches, and they could stop at a clean point without being hurried or sold anything."* (re-checked in `ethics-audit.md`).

### Core experience

- Player fantasy: You are Nomi, the small creature whose single inner sphere started moving again — the first ripple in a silent world — and you can send that movement precisely where it is needed.
- Player promise: *"Nothing in this world moves alone: every strike begins somewhere, and every impact has a destination."* (FACT-USER core identity, phrased as the player promise.)
- Core action: Explore a compact side-view diorama; walk to Strike Posts and Release Levers; choose strike power (1–3) and direction; send a pulse through spheres, resonators, gates and living mechanisms; read the chain resolve; wake what the world needs.
- Core rule: A strike gives a sphere motion `v` (power 1–3), so its pulse is `P = mass × v` (mass 1–3). A sphere that receives pulse `P` moves with `v = floor(P / mass)` and passes `P_out = mass × floor(P / mass)` in the same direction; if `P < mass` the pulse stops. Gates activate when a direction-matching pulse meets `threshold` and does not exceed any `fragileLimit`; living mechanisms accumulate valid pulses up to `threshold` and then fire their outputs; resonators store pulses up to capacity and release the full charge later; any pulse above a fragile node's limit triggers Backlash. Complete rules and edge cases are owned by `mechanics.md` and `simulation.md`.
- Core loop: **Read** the frozen diorama and the fragile/required nodes → **Choose** a Strike Post, direction and power (or release stored resonance) → **Strike** and watch the queued chain travel sphere by sphere → **Consequence**: gates open, creatures wake, towers turn, world restores; or a fragile node rings out → **Next decision**: read the new network, inspect an optional Echo, or stop at the level's clean afterglow.
- Win condition: After a non-Backlash action finishes resolving, every required goal is active: all `required` goal nodes active, or at least `count` nodes in an `anyOf` goal list. Presentation holds 0.5 s of settle animation, then `Solved` fires once; no extra action is needed.
- Fail condition: Soft Backlash only. If a pulse reaches a node with `fragileLimit` and `P > fragileLimit` on a Backlash-enabled level, the chain stops, persistent state returns to the last stable snapshot (or level start if none), and a non-punitive overlay offers `Try Again`, `Undo` and `Reset`. Tutorial and all Relax levels have `backlashEnabled=false`. No death, no resource loss and no hard fail screen. (ASM-011, ASM-014.)
- Session length (target): 20–35 minutes = 2–4 puzzles plus one story beat; single puzzle 4–8 minutes; full game 2.5–4 hours (ASM-005; validate in prototype and vertical slice).
- Intended emotional / cognitive experience: quiet wonder at the frozen world, tactile satisfaction of a strike landing, delight when a sleeping creature answers, light tension when a fragile node is near the limit, warmth at restoration, and a thoughtful final choice rather than a power fantasy.
- Natural stopping point: after each level's 3–6 s afterglow and autosave, and after each chapter's closing beat. The Solved card states "Progress saved"; no timer or notification pressures the player to continue.

## Classification (axes kept separate)

| Axis | Value | Evidence |
|---|---|---|
| Primary experience / genre | puzzle | FACT-USER ("Story-Driven Puzzle Adventure"); DEC-004 |
| Secondary genre influences | narrative adventure | FACT-USER; DEC-004 |
| Session model | level session | ASM-005; DEC-005 |
| Content structure | chapters + handcrafted levels (4 chapters, 24 puzzles) | ASM-006; DEC-005 |
| Dimension | 2.5D | FACT-USER; DEC-003 |
| Camera | side-view, fixed per diorama with gentle parallax pan and Pulse View focus | FACT-USER; DEC-003 |
| Art style and representation | luminous hand-worn clockwork 2.5D look; 3D-rendered sprites on layered 2D sets | FACT-USER visual direction; DEC-003; DEC-009 |
| Interaction | move, strike with power/direction, release resonance, inspect, dialogue/choice | FACT-USER; DEC-004 |
| Narrative | character-led linear story with one final three-way choice | FACT-USER; DEC-007 |
| Complexity | layered | FACT-USER; DEC-004 |
| Platform and input | Windows PC (Steam) launch; keyboard + mouse and gamepad | ASM-002; DEC-006 |
| Business model | premium one-time purchase, no ads, no IAP, no live ops | ASM-003; DEC-006 |
| Production scale | small team, 9–12 months | ASM-007; DEC-001 |
| Audience | age 10+ intended; non-violent mechanical world, mild consequence tension | ASM-004; OQ-005 |
| Preset | Standard | ASM-001; DEC-001 |

## Audience and constraints

- Intended audience / age band: players 10+ who enjoy tactile puzzle adventures, clockwork/automaton worlds and gentle mystery; core target 16–35 puzzle/adventure players (ASM-004).
- Age / safety considerations: non-violent; no gore, weapons, horror, jump scares or frightening creatures. Backlash is a loud, warm mechanical "ring-out" with no one hurt. Themes include collective fear, caution and learning to move safely together. Rating questionnaire prepared for ESRB E10+ and PEGI 7/12 pending official rating (OQ-005).
- Accessibility needs: full keyboard and gamepad play; colourblind-safe palette with non-colour icons/patterns; full sound-off playthrough; reduced-motion mode; 150% text without clipping; screen-reader labels/announcements via an OS speech bridge plus on-screen narrator readout; photosensitivity-safe chain and reward effects. Measurable rules live in `accessibility-localization.md`.
- Team / skills: small cross-functional team of 5–7: 1 designer/product owner, 2 Unity developers (gameplay/simulation + UI/tools), 1 technical artist/animator, 1 narrative/level designer, 1 QA/audio contractor, shared producer/legal review (ASM-007).
- Time / budget constraints: 9–12 months to v1.0; budget assumptions recorded in `release-legal.md` and labelled `ASM` (OQ-002).
- Technical constraints: Unity 6 LTS + URP 2D, Windows 64-bit standalone, 60 FPS target with 30 FPS floor, deterministic custom pulse-network simulation (no Rigidbody outcomes), local saves with atomic backup, fully offline play.
- Reuse opportunities: portfolio Unity publishing pipeline `WaterWheelSite/unity-publishing-pipeline` for build/release automation (verified repository exists; Windows desktop lane to configure, `FACT-PROJECT`); Unity Input System, URP 2D, TextMeshPro, Unity Localization and Unity Test Framework configured as engine packages. Local portfolio folders contain design documents and authoring scripts only; there is no runtime game code or art/audio asset library to reuse, so game systems and assets are `NEW` (`reuse-register.csv`).

## Experience Hypothesis

> "For players who enjoy story-rich tactile puzzle adventures (mastery seeker + explorer), Newton's Cradle: The Last Echo delivers the fantasy of being the first small motion in a frozen world and choosing where each impact lands, through a deterministic directional pulse network with mass-different spheres, resonators, fragile nodes and living mechanisms, and succeeds if at least 4 of 5 target playtesters can explain how power and mass shape a pulse after the tutorial, solve the sample chain puzzle unaided within 8 minutes, and answer yes to wanting to wake the next region."

Observable outcome: after the prototype session, ≥4/5 explain that a sphere's pulse is mass × strike power and that receiving spheres quantize momentum by their own mass; ≥4/5 solve the sample chain puzzle unaided within 8 minutes; ≥4/5 answer yes to "Do you want to play more?"; median enjoyment ≥4/5 and perceived fairness ≥4/5; zero P0 blockers (Gate 4 thresholds owned by `references/quality-gates-and-validation.md`). (ASM-024; validate in prototype.)

## Risks and unknowns

- The one thing that must be fun: the **planned chain click** — choosing power/direction, watching the pulse travel through spheres and creatures, and seeing a fragile-looking network resolve exactly as predicted. If reading the network and landing the chain is not satisfying within the first three puzzles, the core concept fails.
- Largest design risk: the chain could play itself or feel like trial-and-error if pulse math is opaque; or fragile Backlash could make players afraid to experiment. Mitigation: show mass, power, predicted pulse and thresholds on every node; keep tutorials exact; make Backlash lossless; teach one rule per level; prototype `LVL-01-01..01-05` before content scale.
- Largest technical risk: keeping chain resolution deterministic, animation-synchronised and solver-verifiable across a growing network of gates, living mechanisms, resonators and outputs while meeting small-team art and schedule budgets. Mitigation: pure integer event-queue simulation independent of visuals; tested canonical solver; pre-rendered 3D-to-sprite pipeline; modular node kit; max 4 spheres/8 nodes per level.
- Assumptions (`ASM`): ASM-001..ASM-024 in `registers/assumptions.md`; key ones are Standard preset, Windows PC launch, premium model, 24 levels, and pulse/fragile/Backlash constants.
- Open questions (`OQ`): OQ-001..OQ-011 in `registers/open-questions.md`; title/trademark clearance (OQ-001), prototype result (OQ-004) and official age rating (OQ-005) remain open.

## Smallest prototype (Gate 4)

- Smallest prototype that tests the fun and both risks: a Unity greybox vertical slice of **3–4 levels** — `LVL-01-01` (first strike/power), `LVL-01-02` (heavy sphere/power threshold), `LVL-01-04` (directional forking) and `LVL-01-05` (resonance store/release) — using `TEMP-ASSET` shapes, with a pulse-network inspector showing mass, emitted pulse, direction, thresholds, resonance charge and state hash. Includes one living-mechanism preview in a debug gadget and one fragile Backlash fixture.
- Success criteria: Gate 4 pass test in `references/quality-gates-and-validation.md` — 5 target players; ≥4 of 5 understand the goal unaided; ≥4 of 5 want to play more; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes or P0 blockers. Prototype-specific check: ≥4 of 5 can predict the pulse delivered by a given sphere and power before striking.
- Test method: 30-minute moderated session per participant using the protocol in `test-notes.md` §5; observations logged without personal data; a second round of 3–5 testers after any design fix. Prototype outcome is recorded honestly as `HOLD — awaiting prototype test results` until evidence exists.
