# Mechanics and Interaction — Newton's Cradle: The Last Echo

Owner of player actions, controls, rule tables, state transitions, objects, determinism summary, tutorial, hints, failure/recovery and mastery arcs. The integer system model and chain update order live in `simulation.md`; level data and progression live in `levels.md`; feedback timings and colour steps live in `references/game-feel-and-reward.md` and `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`.

## 1. Core loop and play layers

### Core loop statement

**Intention** ("The sleeping bird needs 2 motion, but my light sphere at power 1 only sends 1, and the fragile gate further down cannot take more than 6") → **Action** (walk to the right-side Strike Post of S1, open the Power Ring, select power 2, confirm the strike to the right) → **System response** (sphere pulse `P = 1 × 2 = 2` enters L1; living mechanism accumulates to threshold 2 and wakes; L1 emits a P=2 output to G1; G1 activates) → **Feedback** (Nomi's core flashes, pulse ribbon travels lane by lane, mass/threshold chips update, Tik wakes with a three-note chirp, gears turn in time) → **Consequence** (the perch gate opens, the region's lights warm, story line plays) → **Next decision** (read the new network, inspect an optional Echo, or stop at the level's clean afterglow).

```text
Explore diorama → walk to Strike Post / Release Lever → choose direction + power (1–3)
       ↑                                                               │
       │                                                               ▼
Restore world / story beat ← goals active, no Backlash ← queued chain resolves
       │                                                               │
       └────────────── next sphere / creature / mechanism ─────────────┘── hint, undo, reset, Backlash recovery
```

### Play layers

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Feel a strike and predict its pulse | Choose power 1–3, confirm a strike, inspect a node | 100 ms ring/confirm response, predicted pulse preview, 120–260 ms per hop pulse ribbon, node click/chime | Competence, calm | Immediate causal feedback supports agency and learning (Research: self-determination; Heuristic: feedback latency and game feel). |
| Level / puzzle | 4–8 min | Solve all required goals without Backlash | Read network, choose strikes/releases, watch chain resolve | Chain cascade, creature wake, gate opening, 4–6 s afterglow, story line, autosave | Competence, curiosity | "Aha" from a fair deterministic network; reward prediction error (Research) and flow/sawtooth pacing (Heuristic). |
| Session | 20–35 min | Complete 2–4 puzzles and one story beat, then stop cleanly | Chain puzzles on chapter map, read short beats, choose when to finish | Chapter restoration progress, Echo Archive entry, explicit "Progress saved" closure | Calm, relatedness | Peak-end rule and autonomy-supportive stopping (Heuristic; SDT autonomy Research). |
| Daily | 1 day | `N/A — premium single-player story adventure; no daily loop, streak, event or notification is designed.` | — | — | — | Deliberately not targeted; see `module-activation.md` Retention N/A. |
| Long-term | 2.5–4 h | Complete four chapters, optional Echoes, Resonant marks and one of three endings | Master sphere/mass/direction/resonance combinations, revisit for Echoes, make the final choice | Chapter restoration sequences, Echo Archive completion, epilogue cards | Curiosity, autonomy, relatedness | Narrative transportation (Heuristic), ownership (Heuristic), autonomy of a consequential non-scored choice (Research: SDT). |

### Timed sequences

- **Second-by-second loop:** see a frozen mechanism and its readouts (0–2 s) → walk to the relevant post/lever (1–4 s) → open Power Ring and read predicted pulse/limit (0.5–2 s) → confirm or cancel (0.2 s) → watch the pulse chain travel hop by hop (0.2–1.8 s) → read the new state (1–3 s) → repeat or move on.
- **Minute-by-minute loop:** read goal card (5 s) → identify target nodes and their thresholds/fragile limits (10–20 s) → compute which sphere/direction/power produces the required pulse (20–40 s) → execute one or two actions (20–40 s) → adjust with resonance release or a second circuit (30–60 s) → goals active → afterglow and story beat (6–10 s).
- **Session loop:** Main Menu → Continue → chapter map → 2–4 levels → chapter beat → "Progress saved" → map or quit. No forced timer and no login/streak pressure.
- **Natural stopping point:** after each level's afterglow and autosave, and after each chapter's closing beat. Pause always shows "Leave to map — this puzzle resets; memories and Echoes you discovered stay in your Archive."

## 2. Controls

Input is mapped to **intents**, not device events; gamepad and keyboard/mouse are first-class. Touch column is `N/A — touch is not a launch input (ASM-002)`; layout leaves room for a future port. On-screen prompts show the active device glyph.

| Control ID | Action | Keyboard / mouse | Gamepad | Tolerance / hit box | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Walk Nomi left/right | A / D or Left / Right arrow | Left stick horizontal / D-pad | Walk 3.4 sp/s; 120 ms acceleration; no jump or fall | `ANM-CH-001-walk`, `SFX-MOVE-001` soft roller ticks every 0.26 s; no haptic | Holding both directions stops; input ignored while chain animation resolves, Pause, story or modal is open. |
| `CTRL-02` | Interact: open Strike Post Power Ring or use Release Lever | E, Space or left click on highlighted post/lever | South button (A / Cross) | Interact radius 1.6 sp; prompt above post within 4 sp | `ANM-UI-001-pressed`, `SFX-GP-001` post engage; `HAP-001` light | Rapid double-press debounced 300 ms; using a lever with charge below minRelease shows "Not enough stored motion" and changes nothing. |
| `CTRL-03` | Choose strike power 1, 2 or 3 in the Power Ring | 1 / 2 / 3 keys, Left/Right then Space, or click a power wedge | Left stick/D-pad select; South confirm; East cancel | Power wedges 72 px each at 1080p; selection snaps to 1/2/3 only | `ANM-UI-007-choice-select`, `SFX-UI-007`; predicted pulse readout updates within 100 ms | Power Ring cannot open while a chain or layer animation is unresolved; leaving post cancels ring with no action. |
| `CTRL-04` | Confirm strike from Power Ring | Space / Enter / click selected wedge | South button | Confirm debounce 300 ms; ring closes on confirm | `ANM-GP-001-strike`, `SFX-GP-002`; `HAP-002` on strike release | If focus is lost while ring open, gameplay pauses and ring state is discarded; invalid direction impossible because post defines direction. |
| `CTRL-05` | Toggle Pulse View overlay | Tab or hold Alt | North button (Y / Triangle) | Toggle debounce 200 ms; shows all lanes, pulses, node thresholds | `ANM-CAM-001-pulse-in` 240 ms, `SFX-UI-003` | Cannot be opened during Pause/story/Backlash/Solved; closing returns to prior Explore state; selected node persists while view open. |
| `CTRL-06` | Inspect a sphere or node | Hover with mouse or hold I; D-pad/stick select in Pulse View | D-pad Left toggles detail label | Detail panel opens within 100 ms; node hit-selection radius 0.8 sp | `ANM-UI-004-card-in` 160 ms, `SFX-UI-004` | Inspector never blocks movement or strike; shows mass, power math, threshold, fragile limit, stored charge and predicted pulse. |
| `CTRL-07` | Undo last action | Z or Ctrl+Z | View/Back button (Select/Share) | One action per press; held repeat after 400 ms | `ANM-GP-005-undo` 180 ms. `SFX-GP-005` | No-op at empty history with soft tick; Undo is disabled after Solved; Backlash restores snapshot automatically and still allows Undo to previous action. |
| `CTRL-08` | Reset level | Hold X for 0.5 s (radial ring) | Hold Y/Triangle 0.5 s | Hold 0.5 s all inputs; cancel on release | `ANM-GP-006-reset` 220 ms, `SFX-GP-006` | Reset restores level-start state for nodes/charges; keeps Archive/story seen; Resonant eligibility resets. |
| `CTRL-09` | Hint | H or click Hint icon | D-pad Up | Button 48×48 px at 1080p; panel opens 180 ms | `ANM-UI-005-hint-in` 180 ms, `SFX-UI-005` | Free unlimited; tier cycles 1→2→3→1; never auto-applies an action; recomputes from current state. |
| `CTRL-10` | Pause / Back | Esc or P | Menu/Start; East/B in menus | Debounce 300 ms; Back closes top popup first | `ANM-UI-020-pause-in`, `SFX-UI-019` | In gameplay opens Pause and never instantly quits; in popup closes popup; on map returns to Main Menu with confirm only if choice pending. |
| `CTRL-11` | Advance / skip story beat | Space/Enter/left click advances; S skips | South advances; East/B skips | Skip visible from first frame; advance available after 150 ms fade-in | `ANM-UI-006-story-in/out`, `SFX-UI-006`, `SFX-MEM-007` | Skipping marks beat seen and never skips an Echo activation; skipped beats replay from Story Log. |
| `CTRL-12` | Final choice selection and confirm | Mouse click or Left/Right + Space | D-pad/stick + South | Choice cards 48 px spacing; locked option shows exact missing Echo count | `ANM-UI-007-choice-in/select/confirm`, `SFX-UI-007`, `HAP-003` | Confirm needs explicit second press; Cancel returns to Map before confirm; chosen ending saves atomically; locked `ENDING-03` cannot be selected. |

Keyboard and mouse are the default on Windows PC; gamepad prompts switch automatically when a gamepad input is detected. No action requires a simultaneous two-button chord except controller Reset hold, which has a single-key hold equivalent.

## 3. Rules

### Objective

In each level, read the pulse network, use Strike Posts and Release Levers to send momentum through spheres, resonators, gates and living mechanisms, and reach every required goal without exceeding a fragile node's limit.

### Pulse arithmetic (exact)

- **Mass** `m` ∈ {1, 2, 3}: 1 = Light, 2 = Medium, 3 = Heavy.
- **Nomi strike power** `v` ∈ {1, 2, 3}, chosen in the Power Ring. Striking a sphere from the left post pushes it right (`direction = R`); striking from the right post pushes it left (`direction = L`). Only directions listed in the sphere's `strikeDirections` have usable posts.
- **Strike pulse:** `P = m × v`, range 1–9. Examples: Light p1=1, p2=2, p3=3; Medium p1=2, p2=4, p3=6; Heavy p1=3, p2=6, p3=9.
- **Relay sphere receives pulse `P` travelling direction `D`:** it moves with `v_in = floor(P / m)`. If `v_in = 0` (i.e. `P < m`), it does not move and the pulse stops ("stall"). Otherwise it emits `P_out = m × v_in` to `out[D]` (same direction). Thus Light passes `P` unchanged; Medium rounds down to an even pulse; Heavy rounds down to a multiple of 3.
- **Direction-mismatched pulse at a node:** if a node's `acceptDirection` is `L` or `R` and the pulse travels the other way, the pulse is deflected and has no effect (no activation, no charge, no Backlash). `Any` accepts both.
- **Gate node:** if not active and direction accepted and `threshold <= P` and (no fragile limit or `P <= fragileLimit`), gate becomes active and queues all its `outputs` in listed order with their fixed `momentum` and `direction`. If already active, later pulses do nothing. If `P < threshold`, nothing happens.
- **Living mechanism node:** if not active and direction accepted and (no fragile limit or `P <= fragileLimit`), add `P` to its stored motion, capped at its `threshold`. When stored reaches `threshold`, living node becomes active and queues its outputs in listed order. Pulses arriving at an already-active living node do nothing. Stored value resets only on level Reset/Restart/Backlash snapshot restore.
- **Resonance node:** if direction accepted and (no fragile limit or `P <= fragileLimit`), add `P` to its stored charge, capped at `capacity`. Resonators never emit automatically. Nomi can use a Release Lever (or Pulse View release command when the lever is reachable; all release levers are reachable by level design) to release: requires `charge >= minRelease`, sends one pulse equal to the current charge in `outDirection` to `outTarget`, and resets charge to 0 before resolving the chain.
- **Queue resolution:** outputs, relay passes and releases are appended FIFO to a deterministic queue. Events are processed in FIFO order until queue empty, Backlash occurs, or the 64-event cap is reached (cap overflow is a content defect; levels are validated never to overflow). All state changes are computed atomically before presentation replays the event log.
- **No randomness:** no random numbers exist in the rule model.

### Win condition (exact)

When an action's chain has fully resolved with **no Backlash**:

1. If `goals.required` is non-empty, every node ID in `goals.required` is active.
2. If `goals.anyOf` is present, at least `goals.anyOf.count` nodes in `goals.anyOf.nodes` are active.
3. All `required` conditions and the `anyOf` condition (if present) must both hold.

The level enters `Solved` immediately when these conditions hold after an action resolves. Presentation plays a 0.5 s settle beat, then the Solved card; no additional player action is required. `Solved` fires once per level attempt. There is no score, star rating or time bonus (DEC-008). Optional mastery is the **Resonant** mark: level is Solved, `optionalEchoCount > 0`, every optional Echo node in that level is active at Solved, and zero Backlashes occurred in the attempt. `Resonant` never affects unlocking; `ENDING-03` checks global Echo Archive 12/12 (owned by `narrative.md`).

### Fail condition — Backlash (exact)

On a level with `backlashEnabled = true`:

- When a pulse reaches a gate or living node with a non-null `fragileLimit` and direction accepted, if `P > fragileLimit`, the chain stops immediately with `Backlash = true`. Nodes later in the queue are not processed; activations already queued in this action are rolled back.
- Backlash returns all persistent state (active nodes, living stored motion, resonance charge) to the **stable snapshot** captured immediately before the action; Nomi returns to the post; history keeps the pre-action entry.
- Backlash overlay title: **"The chain rang out — nothing is lost."** It names the node, incoming pulse and fragile limit (e.g., "G1 took P=6 but its fragile limit is 4"). Primary: `Try Again` (returns to playable Explore in <1 s at the stable snapshot). Secondary: `Undo Last Action` (if history exists). Tertiary: `Reset Level`. No ad, interstitial or purchase prompt exists.
- Echo Archive entries and story beats discovered before the action persist and are never deleted by Backlash, Undo or Reset. Optional Echo nodes are gates, so an action that Backlashes does not award its Echoes.
- Tutorial levels `LVL-01-01..LVL-01-03` and all Relax levels (`LVL-01-06`, `02-05`, `03-05`, `04-04`) have `backlashEnabled = false` and no fragile nodes; Backlash can never occur there.
- Backlash never deletes completed levels, Resonant marks, Archive entries or chosen ending.

### Limits, scoring and stars

- **Action limit:** none for the player. `actionBudget` is a solver/authoring cap only and is never shown as a fail condition.
- **Time limit:** none. Chain animation duration is presentation only.
- **Score:** `N/A — no score`. **Stars:** `N/A — no star rating`. Result overlay shows `Solved`, optional `Resonant`, Backlashes in attempt, optional Echoes `n / total`, and story/Archive changes.
- **Resonant boundary examples:** a level with optionalEchoCount=1 is Solved with the Echo node active and 0 Backlashes → Solved + Resonant; Solved with 1 Backlash earlier in the attempt → Solved only; Solved without the optional Echo → Solved only. A level with optionalEchoCount=0 never shows Resonant.
- **Truthful preview/near-miss:** the Power Ring shows the exact pulse the selected sphere will emit (`P = mass × power`), the node inspector shows exact threshold/fragile/capacity and a live preview of the next hop, and mode copy never claims a false percentage or chance. No near-miss prompt is tied to payment or luck.

### Simultaneous win/Backlash resolution order

Within one action, Backlash is checked during FIFO queue processing. If any node in the chain Backlashes, the whole action is a Backlash; goals are **not** evaluated. If queue completes with no Backlash, goals are evaluated once. A pre-existing Solved state never accepts another action. This order is deterministic and tested (`TC-GP-010`).

### State model and transition table

| State | Entry condition | Allowed inputs | Exit condition / event | Notes |
|---|---|---|---|---|
| `Boot` | App launch | None (system) | Load settings/save → `MainMenu` | Shows splash; no network needed. |
| `MainMenu` | Save loaded or new profile | Menu navigation, settings, consent, quit | Continue/New Game/Chapter Select → `ChapterMap`; Echo Theatre → `StoryBeat` replay; Quit | Confirm quit only if unsaved choice pending. |
| `ChapterMap` | From MainMenu or level end | Select unlocked level, open Story Log/Archive, settings | Select level → `LevelIntro`; Back → `MainMenu` | Locked levels show exact unlock condition. |
| `LevelIntro` | Level selected | Continue, settings | Continue or auto after 1.2 s → `Explore` (or `StoryBeat` first) | Goal card: goal, spheres/nodes, optional Echo count, Backlash/Relax status; no fail timer. |
| `Explore` | Level started or overlay closed | Walk, Interact, Pulse View, Inspect, Undo, Reset, Hint, Pause, story advance | Interact at post/lever → `StrikePost` or immediate release resolve; Pulse View → `PulseView`; Solved → `Solved`; Backlash → `Backlash`; Pause → `Paused` | Nomi can walk freely; no hazards in Explore. |
| `StrikePost` | Interact at a Strike Post | Select power 1–3, Confirm, Cancel (Power Ring open) | Confirm → resolve action → `Explore` or `Solved`/`Backlash`; Cancel → `Explore` | Input locked while chain resolves; max chain presentation 1.8 s; Skip presentation advances to settled state in reduced motion or on input hold after 0.4 s. |
| `PulseView` | Toggle Pulse View | Inspect nodes, select sphere/node, read predicted values, release resonance if lever reachable, close | Close → prior Explore; action allowed only if it was available in Explore | Pure inspection overlay; no time pressure. |
| `Paused` | Pause input from Explore/StrikePost/PulseView | Resume, Restart, Hint, Story Log, Settings, Leave, Quit | Resume → prior state; Leave → `ChapterMap` after confirm if dirty | Music ducks; input and animations freeze; focus loss enters Pause automatically. |
| `StoryBeat` | Before/after level or replay | Advance, Skip (not in replay close only), Close | Last line → prior state; Skip → same; replay close → caller | Max 2 short lines; skippable; never blocks Echo activation. |
| `Backlash` | Fragile limit exceeded in a resolving action | Try Again, Undo Last Action, Reset Level | Try Again → `Explore` at pre-action snapshot; Undo → `Explore` with previous history entry; Reset → `Explore` level start | No ad/purchase; no progress loss; Archive/story kept; marks a Backlash for Resonant. |
| `Choice` | Reached after `LVL-04-06` Solved and `STB-028` | Select ending, Confirm, Cancel | Commit → `Epilogue`; Cancel → `ChapterMap` | `ENDING-03` locked until Archive 12/12 with exact missing count. |
| `Solved` | Goals met after non-Backlash chain | Continue, View Echo Archive, Story Log, Settings | Continue → `ChapterMap`/next level; chapter end → `StoryBeat` then Map; finale → `Choice` | Autosave before overlay accepts input; terminal for Undo/Reset of this attempt; no Backlash after Solved. |
| `Epilogue` | Ending committed | Advance/close | Close → `MainMenu` (post-game chapter select available) | Ending and epilogue state saved; no new-game-plus required. |

### Edge cases and recovery

| Case | Rule |
|---|---|
| Strike a sphere in a direction not in `strikeDirections` | Impossible through UI because only existing posts expose that direction; a debug/harness call is rejected with result code `DirectionUnavailable` and no state change. |
| Power Ring opened, then chain starts elsewhere | Single-player local only; no concurrent action is accepted. Confirm debounced 300 ms; second confirm is ignored. |
| Pulse with `P < target sphere mass` | Sphere stalls; pulse dissipates; event log records `stall`; no state change beyond previous events in the queue. |
| Pulse exactly equal to `fragileLimit` | Safe: gate/living activates if threshold met; Backlash only when `P > fragileLimit`. |
| Pulse above threshold but below/equal fragile limit | Gate activates normally; no penalty. |
| Pulse above fragile limit on already-active node | Does nothing because active nodes ignore later pulses; no Backlash. |
| Pulse direction mismatch on fragile node | Deflected before fragile check; no activation and no Backlash. |
| Living node receives more than its remaining threshold | Stored motion caps at threshold; excess is absorbed; node activates and outputs fixed listed pulses. |
| Resonance charge overflow | Charge caps at capacity; excess is absorbed; no Backlash unless the resonance itself has a fragileLimit and incoming pulse exceeds it (none in launch levels). |
| Release with charge < minRelease | No action, no history entry, soft denial text; for launch resonance nodes minRelease is 1. |
| Static chain loop via spheres | Level validator rejects pure sphere cycles; runtime queue cap 64 events turns any unforeseen loop into a content defect result, never a hang. |
| Rapid inputs during chain presentation | Domain already settled; only presentation animation is playing. Additional inputs are blocked until the 1.8 s max chain presentation ends, except Pause and "Skip presentation" (hold Space/A 0.4 s) which snaps to settled state. Inputs attempted during presentation show no action and do not buffer. |
| Pause/focus loss during chain presentation | Presentation pauses at current hop; domain state already settled and saved/consistent; on resume presentation continues from current hop or jumps to settled state. |
| Gamepad disconnect | Controller prompts switch to keyboard/mouse; held Pause/selection cancels; game remains playable. |
| Window resize / aspect change | UI reflows between 16:9, 16:10, 21:9; Pulse View re-centres selected node; no state change. |
| Invalid level data | Validator blocks builds; release skips invalid level with friendly error to Map and logs P0 defect. |
| Simultaneous goal + Backlash | Backlash wins; goals are not evaluated if any node in the chain backlashes. |

### Restart and quit rules

- **Reset Level** (`CTRL-08`) resets all nodes, stored motion, resonance charges and Backlash counter for the attempt to level start; story beats/Echo Archive entries remain; Resonant eligibility resets.
- **Restart Level** from Pause does the same and returns to `LevelIntro`; target <1 s.
- **Leave to Map** or **Quit** while a puzzle has unsaved changes opens `SCR-SYSTEM-01`: "Leave this puzzle? Its mechanisms reset; memories and Echoes you discovered stay in your Archive." Buttons `Stay` (default) and `Leave`. A Solved level exits without confirmation.

## 4. Objects, mechanisms and living creatures

Physics values are domain values used by `simulation.md`. Animation and sound IDs link to `animation-audio.md`.

| Object ID | Name | Category | First level | Behaviour and states | Domain values | Counter-play / limits | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Nomi | Avatar | LVL-01-01 | Walks between posts/levers; opens Power Ring; core sphere glows with selected power; cannot be struck or fall. | Walk 3.4 sp/s; interact radius 1.6 sp; core glow levels 1–3. | Compact dioramas; all posts reachable; no precision platforming. | Competence/relatedness through a small brave body (Limited: embodiment heuristic). | `ANM-CH-001-*`, `SFX-CHAR-001-*` |
| `OBJ-002` | Light Sphere | Striker/relay mass 1 | LVL-01-01 | Can be struck if a post exists; receives pulses; passes Light pulse unchanged to its outgoing lane. | `mass=1`; `P=mass×power` (1–3); relay `P_out=P`. | Light carries low momentum but never loses a pulse. | Mass difference clarity (Heuristic: conceptual metaphor). | `ANM-GP-001-strike`, `ANM-GP-002-sphere-pass`, `SFX-GP-002-*` |
| `OBJ-003` | Medium Sphere | Striker/relay mass 2 | LVL-01-04 | Medium momentum; relay rounds pulse down to even number (quantization). | `mass=2`; strike P=2/4/6; relay `2×floor(P/2)`. | Can shave 1 point from odd pulses; needs P≥2 to move. | Deeper planning/optimization (Heuristic: mastery gradient). | `ANM-GP-002-sphere-pass`, `SFX-GP-003-*` |
| `OBJ-004` | Heavy Sphere | Striker/relay mass 3 | LVL-01-02 | Heavy momentum; relay rounds pulse down to multiple of 3; stalls if P<3. | `mass=3`; strike P=3/6/9; relay `3×floor(P/3)`. | High power but can overshoot fragile limits; stalls on weak pulses. | Weight/force intuition (Heuristic: physical grounding). | `ANM-GP-002-sphere-pass`, `SFX-GP-004-*` |
| `OBJ-005` | Resonator | Resonance node | LVL-01-05 | Stores accepted pulses up to capacity; Nomi releases full charge later via lever; states empty/charging/full. | `capacity 1..12`; release sends `charge` in fixed direction, resets to 0; `minRelease` 1. | Needs planning across turns; overflow capped; can be used once or recharged. | Delayed gratification/planning (Heuristic: prospective memory; Limited). | `ANM-GP-007-resonator-store`, `ANM-GP-008-resonator-release`, `SFX-RES-001-*`, `SFX-RES-002-*` |
| `OBJ-006` | Gate | Mechanism goal | LVL-01-01 | Activates on valid pulse ≥ threshold; latches on; fires outputs; states closed/open/fragile-ring. | `threshold 1..12`; `acceptDirection L/R/Any`; `fragileLimit` optional; fixed outputs. | Direction and exact power matter; active gate ignores later pulses. | Clear cause and consequence (Heuristic: feedback). | `ANM-GP-009-gate-open`, `SFX-GP-006-*` |
| `OBJ-007` | Tik the Clockwork Bird | Living mechanism | LVL-02-01 | Accumulates valid pulses to threshold, wakes, emits outputs; signature "bird" archetype. | `threshold 1..12`; stored cap; outputs fixed; optional fragile limit. | Needs sufficient total motion; wrong direction ignored; fragile limit can forbid brute force. | Relatedness/joy; waking a living companion (Limited: narrative transportation). | `ANM-CH-003-*`, `ANM-GP-010-living-wake`, `SFX-CHAR-003-*` |
| `OBJ-008` | Frozen Turtle | Living mechanism | LVL-02-02 | Slow accumulator; wakes and carries motion onward as fixed outputs. | Threshold/fragile/outputs per level; stored motion visible. | Requires multiple smaller pulses or one exact pulse; cannot be overcharged. | Patience and care (Heuristic: gentle pacing). | `ANM-CREAT-001-*`, `ANM-GP-010-living-wake`, `SFX-CHAR-005-*` |
| `OBJ-009` | Sleeping Giant | Living mechanism | LVL-02-03 | Requires large threshold; emits outputs to two paths when awake. | Threshold/fragile/outputs per level. | Heavy spheres/power may overshoot fragile limit; exact safe pulse matters. | Scale, awe, consequence (Heuristic: scale response). | `ANM-CREAT-002-*`, `ANM-GP-010-living-wake`, `SFX-CHAR-006-*` |
| `OBJ-010` | Forgotten Mechanical Heart | Living mechanism | LVL-02-04 | High-threshold living mechanism; wakes a city-scale chain and outputs to two gates. | Threshold/fragile/outputs per level. | Needs resonance charge or chain of contributions; fragile limit. | Emotional payoff, restoration (Heuristic: peak-end). | `ANM-CREAT-003-*`, `ANM-GP-010-living-wake`, `SFX-CHAR-007-*` |
| `OBJ-011` | Optional Echo Node | Optional collectible gate | LVL-01-06 | Extra gate marked with an Echo ribbon; activating records an `ECHO-NNN` in the Archive; no effect on base goals. | Threshold 1–12, accept direction, optional=true, echoId `ECHO-001..012`. | Extra action or alignment; contributes to Resonant and 12/12 ending gate. | Curiosity/autonomy, no coercion (Heuristic: optional collection). | `ANM-GP-011-echo-open`, `ANM-VFX-007-echo`, `SFX-ECHO-001` |
| `OBJ-012` | Strike Post | Interaction point | LVL-01-01 | Left/right post at a sphere; Nomi interacts to open Power Ring for that sphere/direction; states idle/near/active/spent. | Interact radius 1.6 sp; one direction and sphere per post. | Only available posts exist; direction shown by arrow; no inventory. | Reduces pointer precision and makes direction physical (Limited: input accessibility). | `ANM-GP-012-post-idle`, `SFX-GP-001` |
| `OBJ-013` | Release Lever | Interaction point | LVL-01-05 | Releases stored charge of linked resonator; states locked/ready/empty/pulled. | Requires charge ≥ minRelease; linked to one resonator. | Shows charge/capacity and outgoing target; pressing when empty does nothing. | Planning and delayed reward (Heuristic: ownership). | `ANM-GP-008-resonator-release`, `SFX-RES-002-*` |
| `OBJ-014` | Pulse Lens | Inspection tool | LVL-01-01 | Toggles Pulse View overlay showing lanes, pulse math and state; not an inventory item. | Toggle overlay; node selection radius 0.8 sp; live preview. | Read-only except allowed release/look; never changes state itself. | Transparency/comprehension (Heuristic: cognitive offloading). | `ANM-CAM-001-pulse-in`, `SFX-UI-003` |
| `OBJ-015` | Fragile Seal | Hazard marker | LVL-03-01 | Brass warning seal mounted on fragile nodes; shows numeric fragile limit and cracked-ring icon; states intact/warning/ringing-out. | Fragile limit 1..12; P > limit triggers Backlash; P == limit safe. | Player can lower power, use lighter sphere, or find alternate route; visible before acting. | Tension + care, no hidden trap (Heuristic: transparent risk). | `ANM-VFX-009-fragile-pulse`, `SFX-WARN-001-*` , `SFX-GP-013` |
| `OBJ-016` | Echo Archive Terminal | Journal/collection | LVL-01-06 | Records optional Echoes and story beats; found/undiscovered states; 12/12 shows Living Cradle availability. | Tracks `ECHO-001..012`; no currency. | Optional only; never required for base Solved. | Curiosity/ownership (Heuristic: narrative collection). | `ANM-UI-014-echo-list-row`, `SFX-ECHO-001` |

## 5. Physics and determinism plan

This is a **physics-like puzzle** implemented with a deterministic discrete event model rather than live rigid-body physics. Full model, update order and validation scenarios live in `simulation.md`.

- **No Unity Rigidbody2D/3D body** affects pulses, node states, Backlash or goals. Spheres, creatures and gears are kinematic presentation driven by domain events.
- **Integer arithmetic:** masses 1–3, powers 1–3, pulses 1–12, stored/charge 0–12; floor division only; no floating point in rule classification.
- **Chain resolution:** each action resolves completely in the domain before presentation; FIFO queue cap 64 events; sphere-only loops are rejected by the validator.
- **Determinism across devices:** no randomness, stable list order from level data, no time-dependent rules, state hash computed from sorted active nodes/stored/charge. 100-run repeatability tests compare state hashes across two launches and two Windows hardware classes.
- **Settle / stuck / out-of-bounds:** a chain is settled when its event queue is empty; actions are atomic and cannot be partially applied; nodes/charges are bounded integers; there is no continuous body to escape bounds. Backlash restores a snapshot; no stuck state exists because Undo/Reset are always available and every level is solver-validated.
- **Low FPS / resume:** domain state is already settled before animation; presentation replays event log with per-hop timing independent of frame rate. If focus is lost, presentation pauses; on resume it continues or snaps to final settled state. No offline time is simulated.
- **Body/event cap:** max 7 spheres, 12 nodes, 64 chain events, 4 simultaneous pulse-ribbon actors (pooled 32); no per-frame allocations in rule code.

## 6. Tutorial and onboarding

The first three levels are the tutorial: one idea each, no Backlash, no timer, skippable and replayable from Settings/Chapter Select, with sound-off, reduced-motion, 150% text and keyboard/gamepad variants. Wrong input receives a gentle nudge, never a penalty.

| Level | One idea taught | Exact short prompts (sequence) | Safe practice moment | Exit condition |
|---|---|---|---|---|
| `LVL-01-01` The First Nudge | Walk to a Strike Post; choose power 1–3 | "Move with A/D or left stick." → "Stand at the glowing Strike Post and press E / A." → "Choose power 1, 2 or 3; the ring shows the pulse it will send." → "Confirm to strike." | One light sphere (mass 1) and a gate with threshold 1; the preview shows `P=1` for power 1; any power works; no Backlash. | Gate G1 opens after a valid strike and the workshop lamp lights. |
| `LVL-01-02` Heavier Than It Looks | Heavy spheres multiply power into momentum; thresholds need enough pulse | "This sphere is heavy: mass 3." → "Power 1 sends 3, power 2 sends 6, power 3 sends 9." → "The gate needs 6." | Heavy sphere + gate threshold 6; power 1 fails with a soft "too weak" readout, power 2 succeeds, power 3 succeeds; no Backlash. | G1 opens with any valid pulse ≥6; prompt highlights the math row. |
| `LVL-01-03` The Long Shaft | One pulse can travel through a chain of spheres | "Strike the first sphere and watch the pulse move." → "Each sphere passes some motion on." → "Follow the glowing ribbon to the gate." | Three light spheres in a line to a threshold-2 gate; power 2 passes unchanged; wrong power simply fails with no penalty. | Pulse reaches G1 through S2 and S3; G1 opens. |
| `LVL-01-04` The Forked Path | Left/right Strike Posts change destination | "This sphere has two posts: one on each side." → "Striking from the left sends a right-moving pulse; from the right sends a left-moving pulse." → "Wake both gates." | One medium sphere with left and right gates, both threshold 2; power 1 from each side succeeds; no Backlash. | Both G_L and G_R active; story beat STB-005. |
| `LVL-01-05` The Echo Jar | Resonators store motion and release it later | "The resonator holds motion; it does not spend it yet." → "Fill it to 4, then use the Release Lever." → "Release sends the full stored pulse to its target." | One light sphere, resonator capacity 4, gate threshold 4; two power-2 strikes then release; overflow harmless. | G1 active after release; story beat STB-006. |
| `LVL-01-06` The Quiet Bench | Relax level with any two of three bells; optional Echo preview | "No Backlash here. Take your time." → "Any two of these three bells will complete the bench." → "The extra golden ribbon marks an optional Echo." | Three independent gates and one optional Echo node; Backlash disabled; any two goals win. | Any two of G1/G2/G3 active; optional Echo node can be activated for Archive. |
| `LVL-02-01` The Sleeping Bird | Living mechanisms accumulate motion, wake, and relay outputs | "Tik is a living mechanism. He stores motion until he has enough." → "L1 needs 2; when he wakes he passes 2 onward to the gate." | One light sphere, Tik threshold 2 outputting 2 to a threshold-2 gate; power 2 wakes both. | L1 and G1 active; STB-009. |
| `LVL-02-02` The Slow Shell | Living mechanisms can accumulate pulses across multiple actions | "The turtle needs 4 motion; no single light strike gives 4." → "Strike both posts; the shell keeps what it receives." → "When it is full, it carries the motion onward." | Two light spheres feeding a threshold-4 turtle; two power-2 strikes succeed; optional Echo node nearby. | L1 and G1 active; optional Echo-002 reachable; STB-010. |
| `LVL-02-03` The Giant's Hand | One living activation can fan out to two outputs | "The giant needs 6 motion." → "A heavy sphere at power 2 sends 6." → "When he wakes, both hands push 3 into two gates." | Heavy sphere, giant threshold 6, outputs 3 to two threshold-3 gates; power 2 wakes all; no Backlash. | L1, G1, G2 active; STB-011. |
| `LVL-02-04` The Heart's First Beat | Resonator and living mechanisms combine into a city-scale chain | "Two light spheres can fill the jar to 6." → "The heart needs 6; release the jar into it." → "The heart sends 4 to both gates." | Two light spheres, resonator cap 6, heart threshold 6 outputting 4/4 to two gates; no Backlash. | Heart and both gates active; STB-012. |

Every prompt is one short sentence, appears in the bottom-centre safe area and never covers the Power Ring, pulse preview or key node limits. The tutorial-complete flag is stored in save v1; returning players can skip prompt overlays.

## 7. Hints, undo and assist

- **Hint button:** visible on HUD (H / D-pad Up) and in Pause; free, unlimited, no ads.
- **Hint tiers:** Tier 1 highlights the next relevant sphere, post, node or resonator and explains why it matters. Tier 2 names the next single action from the current state (e.g., "Strike S1 to the right with power 2" or "Release R1 now"). Tier 3 shows the exact action, the full predicted chain of pulses/activations and the resulting goal state. Pressing Hint again cycles tiers 1→2→3→1; state changes recompute hints from the current state.
- **Truthfulness:** hints are computed from the same `cradle-level/1` data and solver as `CMP-005`. Applying the named action and then following the solver's remaining canonical solution must solve the level without Backlash. Hints never call a move "wrong"; multiple valid solutions are allowed and the solver returns a shortest canonical path. `TC-GP-016` replays every hint for all 24 levels.
- **Auto-assist:** after **3 Backlashes** on the same level in one session, a quiet card offers **Steady Hand**: all fragile limits increase by +2 for this attempt and the Power Ring marks safe powers for the selected target lane. Player chooses `Use Steady Hand` or `Keep Going`; declining never re-offers in the session. Solved and story/ending eligibility are unaffected; using Steady Hand counts as a Backlash-equivalent for the **Resonant** mark only and cannot be used in a Resonant attempt. The offer is recorded in `ANL-015`/`ANL-016`.
- **Undo:** unlimited history of full persistent-state snapshots (active nodes, living stored motion, resonance charge). Undo restores the exact prior state hash; Backlash restores the pre-action snapshot automatically and does not delete history. Undo is disabled after Solved; Undo does not remove story beats or Echo Archive entries.
- **Reset/Restart:** full attempt reset; no cost; Archive/story retained.

## 8. Failure and recovery

- **Restart target:** under 1 s from confirming `Try Again` on Backlash or `Restart Level` in Pause to state `Explore` with input accepted.
- **Backlash overlay:** title "The chain rang out — nothing is lost."; one line naming node, pulse and limit; `Try Again` primary, `Undo Last Action` secondary (if history), `Reset Level` tertiary. No store, ad or purchase entry.
- **Kindness:** no lost Echo Archive or story; no scolding; no red screen flash or harsh alarm; music ducks, presentation uses a warm "ring-out" and settles.
- **Interruption:** if the app closes during Backlash/Paused, the last autosave is the previous completed level; mid-level state is not saved. Archive/story discovered before the action persist because they save on discovery.
- **No permanent fail state** exists. Resonant eligibility is the only thing affected by Backlash/assist; completion, story and ending access are never blocked.

## 9. Mechanic list, mastery arc and rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc: first learn → practice → expert | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Explore and Strike Posts | Walk to left/right posts, interact to open the Power Ring, choose direction and power 1–3. | LVL-01-01 | Find post and strike → use both sides deliberately → route multiple posts without hesitation. | Competence: tactile body and low-friction controls (Research: autonomy; Heuristic: game feel). | New players may not find posts; glowing beacons and tutorial prompt; inspect shows post direction. |
| `MECH-002` | Power and momentum | Strike pulse `P = mass × power`; preview shows exact emitted pulse and target threshold. | LVL-01-01 / 01-02 | Light p1 → heavy power choice → plan pulses to match fragile limits. | Competence: predictable arithmetic made visual (Heuristic: worked examples, cognitive offloading). | Opaque math; live preview and node inspector reduce arithmetic load; RSK-001 playtest check. |
| `MECH-003` | Mass quantization through spheres | Receiving sphere passes `mass × floor(P / mass)` in same direction; stalls if `P < mass`. | LVL-01-03 / 03-03 | Equal-mass chain → see medium/heavy truncation → plan exact pulses through mixed chains. | Competence: deeper planning and mastery gradient (Heuristic: flow; Limited: transfer). | Remainders surprise; inspector shows incoming/outgoing pulse preview; tutorial `01-03` first, quantization introduced with clear display in `03-03`. |
| `MECH-004` | Directional impact | Left/right posts and acceptDirection gates route or deflect pulses; output directions can differ from input. | LVL-01-04 | Two posts on one sphere → wrong-direction deflect noticed → reverse-direction resonance/fan-out in Chapter 4. | Competence/autonomy: direction is a real choice with consequences (Heuristic: meaningful choice). | Players may forget side; post icon + arrow and preview loop show lane direction. |
| `MECH-005` | Resonators | Store pulses up to capacity; release full charge later to a fixed target/direction; charge capped, release resets to 0. | LVL-01-05 | Fill a jar to threshold → combine sources or partial charge → chain resonators and release timing. | Planning/delayed gratification (Heuristic: prospective memory; Limited). | Players may release too early; ring shows current/target charge and solver hints; undo/backlash recover. |
| `MECH-006` | Living mechanisms | Bird/turtle/giant/heart accumulate valid pulses to threshold, wake, and emit fixed outputs; stored motion caps at threshold. | LVL-02-01 | Single pulse wakes bird → two pulses fill turtle → heart chain; fan-out giant. | Relatedness/curiosity: waking a creature feels like helping, not flipping a switch (Limited: narrative transportation; Heuristic: care). | Creatures could feel like gates with skins; unique animations, voices, story beats and chain outputs make them characters. |
| `MECH-007` | Chain reactions and goals | Outputs queue in order; fan-out activates multiple goals; anyOf count goals on Relax; all conditions checked after chain. | LVL-01-03 / 02-03 / 01-06 | One relay chain → fan-out to two gates → multi-stage cascade across nodes and resonators. | Competence: systems thinking and part-whole reasoning (Heuristic: interleaving; Limited: cognitive load management). | Chain visual too fast to read; hop timing 120–260 ms, pulse ribbon, inspector and pause/skip presentation; reduced motion snaps to state. |
| `MECH-008` | Fragile seal and Backlash | Fragile nodes accept `P <= fragileLimit`; `P > limit` triggers Backlash and restores snapshot; direction mismatch ignored; disabled in Tutorial/Relax. | LVL-03-01 | See limit, choose lower power → avoid overshoot in both directions → plan exact fragile chains under action pressure. | Care/autonomy: real consequence without punishment; story theme of uncontrollable reaction (Heuristic: lossless failure; Research: autonomy). | Anxiety; lossless Backlash, visible numeric limits, only after Chapter 2, assist after 3 Backlashes; stress tested in prototype. |
| `MECH-009` | Completion, Resonant mark and Echo Archive | Solved when goals active after non-Backlash chain; Resonant for all optional Echoes in level + zero Backlashes; Archive tracks 12 Echoes. | LVL-01-06 | Find an Echo → aim for Resonant → collect 12/12 for Living Cradle ending. | Autonomy/curiosity: optional mastery without score pressure (Heuristic: ownership; Research: SDT autonomy). | Completionism pressure; optional only, exact counts, no currency or leaderboard. |
| `MECH-010` | Hints, undo, reset, Steady Hand assist | Free 3-tier solver hints, unlimited undo, hold-to-reset, assist after 3 Backlashes (fragile limits +2, safe-power markers). | LVL-01-01 | Use hints when stuck → learn to read predicted chain → self-solve; assist only after repeated Backlashes. | Competence: scaffolding without punishment or paywall (Heuristic: scaffolding). | Hints solve too directly; tiers require repeated presses; no auto-apply; assist never blocks Solved. |
| `MECH-011` | Pulse View and inspection | Overlay showing lanes, live pulses, masses, thresholds, fragile limits, charge and stored motion; inspect any node. | LVL-01-01 | Toggle view to check numbers → select node for detail → use preview to predict hop outcomes. | Competence/calm: reduces arithmetic load and supports planning (Heuristic: cognitive offloading). | Clutter; view is an overlay, not always-on; selected-node detail keeps it focused. |
| `MECH-012` | Final Motion decision | After `LVL-04-06`, choose Let It Rest, First Light, or The Living Cradle (12/12 Echoes); ending saved. | LVL-04-06 | Read story/Archive → decide whether to seek remaining Echoes → confirm ending and view epilogue. | Autonomy/relatedness: meaningful choice grounded in story and curiosity (Research: SDT autonomy; Heuristic: narrative transportation). | One ending seen as "correct"; all three dignified, no moral score, Living Cradle earned by exploration not obedience (RSK-011). |

## 10. Prototype acceptance criteria

- [ ] Core loop playable in greybox: Explore → Strike Post → Power Ring → Strike → chain resolves → Solved / Backlash.
- [ ] Player goal, rules, feedback and consequence are readable without external explanation for `LVL-01-01` and `LVL-01-02`.
- [ ] Win, Backlash, retry, undo, reset, pause and exit paths work; Tutorial and Relax never Backlash.
- [ ] The one thing that must be fun (predicted chain landing) is tested first in `LVL-01-02..01-05` and the fragile fixture.
- [ ] Every mechanic has explicit rules, edge cases and a Psych Rationale with evidence strength.
- [ ] No unsupported feature is included: no combat, crafting, currency, star rating, timer score, backend, ads or purchases.
- [ ] Prototype Gate 4 outcome is recorded from real evidence; until then it remains `HOLD — awaiting prototype test results` (OQ-004).
