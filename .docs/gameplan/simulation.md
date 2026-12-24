# Simulation and Systems — Deterministic Pulse Network

This file owns the system boundary, entities, units, chain update order, invariants, tuning parameters, validation scenarios and save-continuation rules for the puzzle model. Player-facing rules and controls are owned by `mechanics.md`; level data is owned by `levels.md`; implementation architecture is owned by `technical-plan.md`.

## 1. System boundary and intended fidelity

- **Player-facing question:** "If I strike this sphere with this power in this direction, what pulse reaches which node, will anything Backlash, and will my goals wake?"
- **In scope:** sphere mass and strike power, relay quantization, directional routing, FIFO chain events, gate thresholds, fragile limits and Backlash, living mechanism accumulation and outputs, resonator charge/release, optional Echo activation, goal evaluation, stable snapshots, undo history and solver replay.
- **Out of scope:** continuous rigid-body motion, gravity trajectories, friction, bouncing angles, wind/fluid simulation, combat, economy, weather and character stamina. Sphere swings, pulse ribbons, gear turns and creature wakes are presentation animations driven by the domain event log.
- **Fidelity target:** exact deterministic classification and ordering of every pulse, activation, Backlash and goal. Visual timing per hop is approximate presentation only.

## 2. Entities, state and units

| Entity | Fields | Units / domain | Invariants |
|---|---|---|---|
| `LevelDef` | `id`, `spheres[]`, `nodes[]`, `goals`, `backlashEnabled`, `actionBudget`, `minSolutionActions`, `hintSolution[]`, refs (`music`, `story`, `restorationMilestone`) | IDs, integers 1–12, booleans | Immutable definition; IDs unique across spheres+nodes; references resolve; validated before build. |
| `SphereDef` | `id`, `mass`, `strikeDirections` (subset of `L/R`, may be empty for relay-only), `outLeft`, `outRight` | mass 1–3 (Light/Medium/Heavy); power 1–3; pulse 1–12 | Targets exist in spheres or nodes; strike direction only if a post exists; no pure sphere cycles (validator). |
| `NodeDef` | `id`, `kind` (`gate`/`living`/`resonance`), `archetype`, `threshold` (gate/living), `acceptDirection` (`L`/`R`/`Any`), `fragileLimit` (nullable), `outputs[]`, `capacity`/`outTarget`/`outDirection`/`minRelease` (resonance), `optional`, `echoId` | threshold 1–12; fragile limit 1–12; outputs `{to, direction, momentum 1–12}`; capacity 1–12; minRelease ≥1 | Gate/living thresholds ≥1; outputs target valid IDs; optional Echo node carries `ECHO-NNN`; resonance has no auto-output. |
| `PersistentState` | `active: set<nodeId>`, `stored: map<livingId,int>`, `charge: map<resonanceId,int>` | active booleans; stored 0..threshold; charge 0..capacity | Stored/charge are bounded integers; active gates/living never deactivate during an attempt except Reset/Restart/Backlash restore; spheres are always ready at rest (no persistent position/motion). |
| `Snapshot` | deep copy of `PersistentState` before an action | same as PersistentState | One snapshot captured before every accepted action; initial snapshot is level start; Backlash restores it. |
| `Action` | `strike{sphere,direction,power}` or `release{node}` | power 1–3; direction `L/R` | Validated against current state before resolution; invalid action returns result code and does not mutate state. |
| `ChainEvent` | ordered event record `{event, ...fields}` | `strike`, `release`, `sphere_pass`, `stall`, `deflect`, `activate`, `accumulate`, `charge`, `insufficient`, `already_active`, `backlash` | Immutable log used by presentation, analytics, tests and Backlash reporting; event count capped at 64 before domain error/validator rejection. |
| `GoalDef` | `required[]`, `anyOf {nodes[], count}` or null | node IDs; count 1..nodes.length | At least one condition; goal nodes are gate/living; all resolve in LevelDef. |
| `StateHash` | SHA-256 prefix 16 hex of canonical sorted state key + level ID | deterministic string | Independent of hash-map iteration order, frame rate and device. |

### Pulse rules (authoritative)

```
Strike(sphere, dir, power):   P = sphere.mass × power        (1..9)
Relay sphere mass m receives P: v = floor(P / m)
    if v == 0: stall (pulse stops)
    else: P_out = m × v   -> out[dir] (same dir)
Gate (not active):  if dirAccepted and P >= threshold and (fragileLimit is null or P <= fragileLimit): activate; enqueue outputs
Living (not active): if dirAccepted and (fragileLimit is null or P <= fragileLimit):
    stored = min(threshold, stored + P)
    if stored == threshold: activate; enqueue outputs
Resonance: if dirAccepted and (fragileLimit is null or P <= fragileLimit):
    charge = min(capacity, charge + P)
Release(resonance): if charge >= minRelease: P = charge; charge = 0; enqueue (outTarget, outDirection, P)
```

Boundary examples:
- Medium sphere (`m=2`) struck power 2 emits `P=4`; receiving Medium sphere with `P=4` has `v=floor(4/2)=2` and passes `P_out=4`. A Medium sphere receiving `P=5` has `v=2`, passes `P_out=4` (remainder 1 lost). A Heavy sphere (`m=3`) receiving `P=2` stalls (`v=0`).
- Fragile gate with `fragileLimit=4`: P=4 is safe and activates if threshold ≤4; P=5 Backlashes. A right-moving pulse into a gate with `acceptDirection=L` deflects before fragile check, so it never Backlashes.
- Resonance capacity 4 that receives P=3 twice ends at charge 4 (second pulse adds only 1); release sends 4 and resets charge to 0. Living threshold 4 receiving P=2 twice stores 2 then 4, activates on the second pulse, and emits only its fixed outputs.

## 3. Inputs, outputs, constraints and invariants

| Type | Item | Rule |
|---|---|---|
| Input | `Strike(sphereId, direction, power)` | Valid when session is in `Explore` or `PulseView` with reachable post, sphere exists, direction in `strikeDirections`, power in `{1,2,3}`, no other chain resolving. Resolution atomic. |
| Input | `Release(resonanceId)` | Valid when node is resonance, release lever reachable, `charge >= minRelease`, no chain resolving. Sends full charge, resets charge to 0; resolution atomic. |
| Input | `Undo()` | Pops last history snapshot; restores pre-action persistent state; disabled after Solved. |
| Input | `Reset()` / `Restart()` | Restores level-start PersistentState, clears per-attempt Backlash/Resonant counters; Archive/story kept. |
| Output | `ChainResult {events[], newState, goalsMet, backlash, stateHash}` | Presentation consumes events to animate; analytics consumes action/Backlash/solve summaries; tests compare stateHash. |
| Output | `StateChanged` events | `NodeActivated`, `LivingWoke`, `ResonanceCharged`, `ResonanceReleased`, `EchoFound`, `Backlash`, `Solved`, `SpeakGoalProgress`. |
| Constraint | Entity caps | Max 7 spheres, 12 nodes per level; max 64 chain events; queue overflow/loop is a content defect and rejected by validator. |
| Constraint | Direction | Gate/living/resonance `acceptDirection` ∈ {L,R,Any}; output/release directions ∈ {L,R}; a pulse carries exactly one direction through relays. |
| Constraint | Value ranges | mass/power 1–3; thresholds/fragile limits 1–12; output momentum 1–12; capacity 1–12; stored 0..threshold; charge 0..capacity. |
| Invariant | Atomic action | A player action either resolves fully to a non-Backlash ChainResult or restores the pre-action snapshot on Backlash; no partial persistent state is observed by UI/save. |
| Invariant | Determinism | Same level + same action sequence → identical event log and state hash after every action, independent of frame rate, device or input device. |
| Invariant | Monotonic activation | Within an attempt, active gates/living stay active unless Reset/Restart; active nodes ignore later pulses (no repeated outputs/loops). |
| Invariant | Conservation of stored charge | Resonance charge only increases up to capacity via accepted pulses and resets to 0 on release/reset; living stored only increases to threshold; no negative values. |
| Invariant | No hidden fail | A Backlash occurs only on a visible fragile node when an accepted-direction pulse strictly exceeds its visible limit. |

## 4. Time model and update order

**Event-driven:** each player action resolves instantaneously in the domain using a deterministic FIFO queue; presentation then replays the returned event log over time at 120–260 ms per hop. There is no domain tick clock and no domain randomness. Pause/focus loss pauses presentation only; domain state is already settled.

### Action resolution sequence

1. **Validate session and action** against current persistent state; reject invalid actions with a result code (no mutation, no history, no events).
2. **Capture snapshot** = deep copy of current PersistentState and append previous snapshot/action to history only after success (implementation keeps pre-action snapshot for Backlash and Undo).
3. **Initialize working state** (`active`, `stored`, `charge`) and FIFO queue; emit initial `strike` or `release` event.
   - Strike: `P = sphere.mass × power`; enqueue `(sphere.out[dir], dir, P)` if target exists; else pulse dissipates but action is accepted.
   - Release: `P = charge[node]`; set `charge[node] = 0`; enqueue `(node.outTarget, node.outDirection, P)`.
4. **Process FIFO queue** until empty, Backlash, or step cap 64:
   - **Sphere target:** `v = floor(P / mass)`. If `v == 0` → append `stall`, continue. Else `P_out = mass × v`; append `sphere_pass`; enqueue `(out[dir], dir, P_out)` if non-null; continue.
   - **Node target direction check:** if `acceptDirection != Any` and `dir != acceptDirection` → append `deflect`, continue (no fragile check, no activation/charge).
   - **Fragile check:** if `fragileLimit != null` and `P > fragileLimit` → append `backlash`; set `backlash=true`; break loop immediately.
   - **Gate:** if already active → append `already_active`, continue. If `P < threshold` → append `insufficient`, continue. Else add to `active`, append `activate`, enqueue all outputs in listed order.
   - **Living:** if already active → append `already_active`, continue. `prior = stored.get(id,0)`; `stored[id] = min(threshold, prior + P)`; append `accumulate`. If `stored[id] < threshold` → continue. Else add to `active`, append `activate`, enqueue all outputs in listed order.
   - **Resonance:** `charge[id] = min(capacity, charge.get(id,0) + P)`; append `charge`; continue.
   - **Step cap:** if more than 64 queue events are processed, abort with domain result `QueueOverflow` (content defect, not a player fail); release builds log sanitized error and show `SCR-SYSTEM-01` Retry; validator must prevent this for all launch levels.
5. **If Backlash:** do **not** evaluate goals; restore PersistentState from snapshot; keep Backlash attempt flag true; return `{backlash:true, events, snapshotRestored}`. Presentation shows `SCR-BACKLASH-01`.
6. **If no Backlash:** compute goals (`required` all active AND `anyOf` count met if present). If goals met → `Solved=true`; append `solved`; session marks Solved once. Else return state.
7. **History:** on successful non-Backlash action push pre-action snapshot onto undo stack (unless Solved terminal). On Backlash, history remains so Undo can pop the earlier entry if present; Backlash itself does not add an undoable successful action.
8. **Emit** ChainResult to session/UI/presenters/analytics/solver; presentation replays event log with per-hop timing.

### Presentation replay timing

- Hop intervals: `sphere_pass` 140 ms, `charge` 160 ms, `activate`/`accumulate` 220 ms, `release` 180 ms, `backlash` 300 ms. Total presentation is capped at 1.8 s; a chain longer than 8 visual hops plays 8 hops and snaps remaining events to final state (domain still correct).
- Pause/focus loss pauses the replay; returning resumes from current hop unless the event was already settled in domain. Reduced Motion replaces pulse ribbons with a 160 ms node-highlight sequence or an immediate state swap plus text log; no timing rule changes.
- Presentation never sends rules back into domain; its final visual state always equals ChainResult.newState.

## 5. Resource flows, bottlenecks, feedback loops

- **Pulse flow:** Nomi power → sphere momentum (`mass × power`) → relay quantization → directional lane → gate/living/resonator → outputs/resonance release → next lane → next node → goal evaluation.
- **Stored motion:** resonators hold charge across actions; living nodes hold stored motion across actions until threshold. These are the only cross-action stores. Fixed gate/living outputs are authored constants representing the creature's own motion pattern; they can make a chain grow (e.g., bird output 4 > input 2) by design and are bounded by gate/living firing once per attempt and queue cap 64.
- **Reinforcing loop risk:** gates/living fire only on off→on transition and ignore later pulses, so loops through active nodes terminate; pure sphere loops are rejected by validator; outputs to inactive nodes are bounded by finite node count and queue cap.
- **Degenerate strategies:** high power on a light sphere is capped at P=3; fragile limits punish brute force; same-direction deflection prevents one-button solutions; solver BFS proves shortest solution length; levels are rejected if BFS length < declared minSolutionActions or if goal reachable through an unintended trivial path shorter than canonical. Optional Echoes require extra actions or circuit alignment; they never reduce main solution requirements except where explicitly part of the circuit.
- **Soft locks:** none; every state can be Reset; Undo restores exact prior state; Backlash restores snapshot; no consumable resources; Archive/story never lost. Living stored motion can only increase until active; resonance charge can be released/reset; no negative balances.

## 6. Agent decision rules and failure behaviour

`N/A — no autonomous agents or AI exist in the runtime.` Living mechanisms wake deterministically at threshold and emit fixed outputs; they do not choose targets. The authoring solver `CMP-005` uses deterministic breadth-first search over canonical actions (strikes in data order, directions L then R, powers 1→3, then releases sorted by node ID) with BFS shortest-path tie-breaking by action order; it is editor/CI only and not shipped in the player build.

## 7. Player observability and controls

- **Visible before acting:** sphere mass (L/M/H badge and size), available Strike Posts/direction arrows, selected power in Power Ring, predicted emitted pulse `P=m×v`, hovered/selected target's threshold/fragile limit/capacity, current living stored motion, resonance charge, and live preview of next hop path.
- **Visible during/after chain:** pulse ribbon travelling each lane, node activation/accumulation/charge counters, gate/creature wake animations, Backlash ring-out with node/pulse/limit text, goal checklist tick, "Progress saved".
- **Hidden state:** none that affects solvability. All thresholds, fragile limits, output values (shown in node detail/Pulse View) and directions are inspectable before any action. The order of gate/living outputs is listed in data order and previewed.
- **Controls:** all controls in `mechanics.md` §2 (`CTRL-01..CTRL-12`). Every spatial/node change is reversible via Undo/Reset; no consumable or paid action exists.

## 8. Tuning parameters and calibration method

All numbers are starting `ASM` values; the solver/editor reads them as constants (levels may set node thresholds/fragile/capacity/outputs inside validated ranges).

| Parameter | ID | Starting value | Calibration method |
|---|---|---|---|
| Mass set | `PARAM-01` | 1 Light, 2 Medium, 3 Heavy | Fixed rule; change only with DEC. |
| Strike power set | `PARAM-02` | 1, 2, 3 (Power Ring) | Fixed rule; validate comprehension in prototype. |
| Relay quantization | `PARAM-03` | `P_out = mass × floor(P / mass)` | Fixed rule; boundary tests `VAL-SIM-01`. |
| Chain event cap | `PARAM-04` | 64 events processed; 1.8 s presentation cap (8 visual hops) | Validator checks 24 levels; adjust only if new content needs more and all tests pass. |
| Fragile rule | `PARAM-05` | `P > fragileLimit` → Backlash; `P == fragileLimit` safe; only on backlash-enabled levels | Playtest slip/Backlash rate; tune per-level fragile limits, not the rule. |
| Living accumulation | `PARAM-06` | stored cap = threshold; activates when stored reaches threshold; outputs fixed in data | Solver validates levels; tune thresholds in data if playtest shows confusion. |
| Resonance capacity/release | `PARAM-07` | capacity 1–12; release full charge if `charge >= minRelease` (default 1); reset to 0 | Check solver state counts and player comprehension; tune capacity/minRelease in data. |
| Entity caps | `PARAM-08` | max 7 spheres, 12 nodes, 18 entities total; max 1 optional Echo node per level and 12 total across launch | Validator enforces; raise only after profiling/perf. |
| Hop presentation timing | `PARAM-09` | 140 ms sphere pass, 160 ms charge, 220 ms activate/accumulate, 180 ms release, 300 ms backlash; max 1.8 s | Playtest readability and pacing; adjust with animation-audio DEC. |
| Solved settle beat | `PARAM-10` | 500 ms visual settle before Solved card | Presentation only; no rule effect. |
| Backlash snapshot | `PARAM-11` | pre-action PersistentState; initial snapshot = level start | Fixed rule; tested `VAL-SIM-06`. |
| State hash fields | `PARAM-12` | sorted active IDs, sorted stored map, sorted charge map, level ID | Used in all determinism/replay tests; changing format requires DEC and test fixture update. |

## 9. Save/load and simulation continuation

- Mid-puzzle state is **not** persisted; only completed levels, Resonant marks, Echo Archive, story beats seen, settings, consent and ending choice save. Leaving/relaunching mid-puzzle restarts that puzzle at level definition; Archive/story discoveries remain.
- This removes corrupt mid-chain saves and keeps snapshots/history local to a session. `SCR-LEVEL-INTRO-01` states: "Puzzles start fresh when you return; Echoes and memories you discover stay in your Archive."
- If a save is loaded after a crash, last completed level and all discovered Archive/story entries remain; no partially written state exists because save writes are atomic outside the action resolver.
- Save version field `saveVersion: 1`; migration chain owned by `technical-plan.md`.

## 10. Validation scenarios and solver

The solver runs in EditMode/CI over all 24 launch levels and fixed fixtures. Economy/ad simulators are not required because no economy or ads exist.

| Scenario ID | Setup | Expected result | Failure signal | Test ID |
|---|---|---|---|---|
| `VAL-SIM-01` | Fixture with Light/Medium/Heavy spheres struck powers 1/2/3; relay Medium receives P=4, P=5, P=6; Heavy receives P=2, P=3, P=4; Light receives P=1..3. | Strike pulses 1–9 exactly as formula; Medium passes 4, 4, 6; Heavy passes 0 (stall), 3, 3; Light passes unchanged. | Any rounding/sign error or wrong stall. | TC-GP-002, TC-GP-003 |
| `VAL-SIM-02` | Fixture gates with thresholds/fragile limits: gate threshold 4 fragile 4 receives P=4; gate threshold 4 fragile 4 receives P=5; right-moving P=9 hits fragile gate accepting L; active gate receives P=9. | P=4 activates safely; P=5 Backlashes; wrong-direction P=9 deflects with no Backlash; active gate ignores P=9 with no Backlash. | Boundary misclassification, Backlash on wrong direction/active node, or missing Backlash. | TC-GP-004, TC-GP-005, TC-GP-006 |
| `VAL-SIM-03` | Resonance capacity 4 receives P=3 twice; release with charge 4; release with charge 0; living threshold 4 receives P=2 twice then P=6; living already active receives P=9. | Resonance charge 3 then 4; release sends 4 and resets 0; release at 0 rejected; living stored 2 then 4, activates and emits fixed outputs; active living ignores P=9. | Charge overflow/reset error, duplicate outputs, or release under minRelease allowed. | TC-GP-007, TC-GP-008 |
| `VAL-SIM-04` | Fixture with fan-out triple, multi-hop relay, and goal + Backlash in same chain; fixture crafted to exceed 64 queue events or contain sphere-only cycle. | FIFO order matches expected event log; triple fan-out activates all targets; any node Backlash makes whole action Backlash with goals not evaluated; overflow/loop fixture rejected by validator. | Non-FIFO ordering, goal awarded despite Backlash, overflow at runtime. | TC-GP-009, TC-GP-010, TC-LVL-004 |
| `VAL-SIM-05` | All 24 launch levels replayed through canonical solution 100 times in two process launches and two Windows hardware classes; BFS shortest solution and Echo reachability recomputed. | All 24 solve, canonical lengths = BFS minima, state hashes identical across 100 runs/launches, all 12 optional Echoes reachable, no Backlash in canonical solutions. | Any hash mismatch, unsolved level, shorter-than-declared solution, unreachable Echo. | TC-GP-003, TC-LVL-004, TC-LVL-005 |
| `VAL-SIM-06` | LVL-03-03 state: apply 20 valid/Backlash actions, undo 20, then trigger Backlash after partial progress, choose Try Again and Reset; verify Archive/story persistence. | Undo restores exact prior state hashes; Backlash restores pre-action state; Reset restores level start; Archive/story entries stay; Resonant eligibility resets after Backlash/Reset. | Residual state, wrong charge, lost Archive/story, Resonant awarded after Backlash. | TC-GP-011, TC-GP-012, TC-GP-018, TC-GP-019 |

## Acceptance criteria

- [x] System boundary, entities, state, units and invariants are defined.
- [x] Event-driven time model, FIFO resolution sequence and presentation timing are explicit; determinism is required and testable.
- [x] Every input, output, constraint and invariant is recorded.
- [x] Failure behaviour (fragile Backlash/snapshot, queue overflow rejection, invalid action codes) is specified; no autonomous agents exist.
- [x] Tuning parameters `PARAM-01..12` have starting values and calibration plans labelled `ASM`.
- [x] Save/load and continuation semantics are explicit (completed progress and discoveries persist; mid-puzzle restarts fresh).
- [x] Six validation scenarios exist with expected results and linked tests; economy/ad simulators are N/A.
