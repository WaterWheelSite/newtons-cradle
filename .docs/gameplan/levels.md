# Level and Content Design — 24 Handcrafted Momentum Puzzles

Owner of chapter structure, difficulty curve, `cradle-level/1` content format, the 24 launch puzzle definitions, 8 full sample specifications, content pipeline and validation rules. Rules and numbers are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; art/audio IDs by `art-assets.md` and `animation-audio.md`.

## 1. Structure

- **Chapters:** 4 — `CHAP-01` The First Impact (The Quiet Workshop), `CHAP-02` The Sleeping World (Mossbell Reach), `CHAP-03` The Endless Reaction (The Long Ring), `CHAP-04` The Final Motion (The First Cradle).
- **Content units:** 24 puzzles, 6 per chapter: `LVL-01-01` through `LVL-04-06`, plus the finale choice screen `SCR-CHOICE-01` and three epilogues `EPI-001..EPI-003` owned by `narrative.md`.
- **Content types and counts:** Tutorial **3** (`LVL-01-01..LVL-01-03`); Standard **13**; Relax **4** (`LVL-01-06`, `LVL-02-05`, `LVL-03-05`, `LVL-04-04`); Story-Boss **3** (`LVL-02-06`, `LVL-03-06`, `LVL-04-06`); Bonus-Spectacle **1** (`LVL-04-05`). Total 24.
- **Difficulty tiers:** Tutorial 3; Easy 5; Medium 6; Hard 8; Expert 2. The per-level table in §2 is authoritative.
- **Relax rule:** Relax levels have `backlashEnabled=false` and no fragile nodes; any 2 of 3 goals wins. Tutorial levels also disable Backlash. Story-Boss levels pair a story reveal after the puzzle; every level ends with a warm closure card and autosave.
- **Optional Echoes:** exactly **12 optional Echo nodes** exist across 12 levels, one each in `LVL-01-06`, `02-02`, `02-05`, `03-03`, `03-04`, `03-05`, `03-06`, `04-01`, `04-02`, `04-03`, `04-04`, `04-05`. A level's **Resonant** mark is awarded when it is Solved with all optional Echo nodes in that level active and zero Backlashes. The global Echo Archive 12/12 unlocks `ENDING-03` The Living Cradle (DEC-007, ASM-015, ASM-016).
- **New-idea cadence:** strike power (`01-01`) → heavy mass threshold (`01-02`) → chain spheres (`01-03`) → directional fork (`01-04`) → resonance store/release (`01-05`) → Relax + optional Echo (`01-06`) → living bird relay (`02-01`) → living accumulation (`02-02`) → living fan-out (`02-03`) → resonance + heart (`02-04`) → Relax (`02-05`) → living chain story (`02-06`) → fragile node/Backlash (`03-01`) → different safe powers per direction (`03-02`) → mass quantization + fragile + charge (`03-03`) → chained resonators + fragile exact hit (`03-04`) → Relax (`03-05`) → full Chapter 3 synthesis (`03-06`) → both-direction fragile gates (`04-01`) → linked resonators around a living relay (`04-02`) → three living contributors (`04-03`) → Relax (`04-04`) → Bonus spectacle (`04-05`) → finale (`04-06`).

## 2. Launch level map and difficulty curve

Legend: `P` = Nomi strike power 1–3; `P_k` in the goal summary uses the syntax `Strike <sphere> <L/R> P<power>` or `Release <resonator>`. `m` = sphere mass (1 Light, 2 Medium, 3 Heavy). `th` = threshold, `frag` = fragile limit, `res` = resonator. Action budgets are solver/authoring limits and are never shown as a player fail condition; players have unlimited actions. Target first-try and average minutes are `ASM` starting values.

| ID | Title | Tier / Type | New element | Circuit summary | Goal and canonical solution | Budget | Target first-try | Avg min | Psych target |
|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | The First Nudge | Tutorial / Tutorial | Strike Posts and the Power Ring | Spheres: S1 m1 [R] L:- R:G1. Nodes: G1 gate th1 R. | Activate G1. Solution: Strike S1 R P1. | 5 | 95% | 3 | First competence and cause/effect; safe no-backlash tutorial. |
| `LVL-01-02` | Heavier Than It Looks | Tutorial / Tutorial | Heavy spheres multiply power into momentum; choose enough motion | Spheres: S1 m3 [R] L:- R:G1. Nodes: G1 gate th6 R. | Activate G1. Solution: Strike S1 R P2. | 5 | 90% | 3 | Mass insight: same power on a heavy sphere carries more momentum, but power 1 is not enough. |
| `LVL-01-03` | The Long Shaft | Tutorial / Tutorial | Chain spheres: one pulse travels down a line | Spheres: S1 m1 [R] L:- R:S2; S2 m1 [relay] L:- R:S3; S3 m1 [relay] L:- R:G1. Nodes: G1 gate th2 R. | Activate G1. Solution: Strike S1 R P2. | 6 | 90% | 4 | Chain-reaction insight; nothing moves alone. |
| `LVL-01-04` | The Forked Path | Easy / Standard | Directional impact: left and right posts send the pulse different ways | Spheres: S1 m2 [L/R] L:G_L R:G_R. Nodes: G_L gate th2 L; G_R gate th2 R. | Activate G_L, G_R. Solution: Strike S1 L P1; Strike S1 R P1. | 7 | 85% | 4 | Directional agency and reading the two target lanes. |
| `LVL-01-05` | The Echo Jar | Medium / Standard | Resonance node: store movement, release it later | Spheres: S1 m1 [R] L:- R:R1. Nodes: R1 res cap4→G1(R); G1 gate th4 R. | Activate G1. Solution: Strike S1 R P2; Strike S1 R P2; Release R1. | 9 | 75% | 5 | Stored-motion insight and planning across multiple actions. |
| `LVL-01-06` | The Quiet Bench | Easy / Relax | Relax: any two of three bells; no Backlash | Spheres: S1 m1 [R] L:- R:G1; S2 m2 [L] L:G2 R:-; S3 m3 [R] L:- R:G3; S4 m1 [R] L:- R:E1. Nodes: G1 gate th2 R; G2 gate th4 L; G3 gate th6 R; E1 gate th1 R. | Activate any 2 of G1, G2, G3. Solution: Strike S1 R P2; Strike S2 L P2. | 9 | 90% | 5 | Calm and autonomy; optional Echo preview. |
| `LVL-02-01` | The Sleeping Bird | Medium / Standard | Living mechanism accumulates motion, wakes and fires outputs | Spheres: S1 m1 [R] L:- R:L1. Nodes: L1 living th2 R→G1(R P2); G1 gate th2 R. | Activate L1, G1. Solution: Strike S1 R P2. | 6 | 75% | 4 | Relatedness; living mechanism as partner, not switch. |
| `LVL-02-02` | The Slow Shell | Medium / Standard | Accumulating motion across two impacts; optional Echo | Spheres: S_A m1 [L] L:L1 R:-; S_B m1 [L] L:L1 R:-; S_C m1 [R] L:- R:E1. Nodes: L1 living th4 L→G1(L P2); G1 gate th2 L; E1 gate th1 R. | Activate L1, G1. Solution: Strike S_A L P2; Strike S_B L P2. | 8 | 70% | 5 | Accumulation and patience; gentle creature payoff. |
| `LVL-02-03` | The Giant's Hand | Medium / Standard | Fan-out: one living activation opens two paths | Spheres: S1 m3 [R] L:- R:L1. Nodes: L1 living th6 R→G1(R P3),G2(R P3); G1 gate th3 R; G2 gate th3 R. | Activate L1, G1, G2. Solution: Strike S1 R P2. | 6 | 70% | 4 | Scale and consequence; one decision wakes a giant and two paths. |
| `LVL-02-04` | The Heart's First Beat | Hard / Standard | Store motion across two light sources, then wake the mechanical heart | Spheres: S1 m1 [R] L:- R:R1; S2 m1 [R] L:- R:R1. Nodes: R1 res cap6→L1(R); L1 living th6 R→G1(R P4),G2(R P4); G1 gate th4 R; G2 gate th4 R. | Activate L1, G1, G2. Solution: Strike S1 R P3; Strike S2 R P3; Release R1. | 10 | 60% | 6 | Synthesis of resonance and living mechanisms; city-scale payoff. |
| `LVL-02-05` | The Hushed Orchard | Easy / Relax | Relax: any two of three orchard bells; no Backlash | Spheres: S1 m1 [R] L:- R:G1; S2 m2 [L] L:G2 R:-; S3 m3 [R] L:- R:G3; S4 m1 [R] L:- R:E1. Nodes: G1 gate th2 R; G2 gate th4 L; G3 gate th3 R; E1 gate th1 R. | Activate any 2 of G1, G2, G3. Solution: Strike S1 R P2; Strike S2 L P2. | 9 | 90% | 5 | Calm after Chapter 2 ramp; optional Echo. |
| `LVL-02-06` | The Waking Menagerie | Hard / Story-Boss | A single stored release wakes bird, turtle, giant and gate in sequence; outputs grow the chain | Spheres: S1 m1 [R] L:- R:R1. Nodes: R1 res cap6→L_bird(R); L_bird living th2 R→L_turtle(R P4); L_turtle living th4 R→L_giant(R P6); L_giant living th6 R→G1(R P4); G1 gate th4 R. | Activate L_bird, L_turtle, L_giant, G1. Solution: Strike S1 R P2; Release R1. | 10 | 55% | 7 | Chapter 2 climax; chain of living creatures and emotional payoff. |
| `LVL-03-01` | The First Fracture | Medium / Standard | Fragile nodes and Backlash: too much force rings out | Spheres: S1 m2 [R] L:- R:G1. Nodes: G1 gate th4 R/frag4. | Activate G1. Solution: Strike S1 R P2. | 6 | 70% | 4 | Careful force: 'enough is not the same as more'. |
| `LVL-03-02` | The Measured Blow | Medium / Standard | Different safe powers for two fragile gates on one heavy sphere | Spheres: S1 m3 [L/R] L:G_L R:G_R. Nodes: G_L gate th3 L/frag3; G_R gate th6 R/frag6. | Activate G_L, G_R. Solution: Strike S1 L P1; Strike S1 R P2. | 7 | 65% | 4 | Power calibration and direction; fragile limits readable before acting. |
| `LVL-03-03` | The Sifting Shaft | Hard / Standard | Mass quantization through a medium sphere; fragile limit 6; resonance charge 4 | Spheres: S1 m3 [R] L:- R:S2; S2 m2 [relay] L:- R:G1; S3 m1 [L] L:R1 R:-; S4 m1 [R] L:- R:E1. Nodes: G1 gate th6 R/frag6; R1 res cap4→G2(L); G2 gate th4 L/frag4; E1 gate th1 R. | Activate G1, G2. Solution: Strike S1 R P2; Strike S3 L P2; Strike S3 L P2; Release R1. | 10 | 60% | 7 | Mass quantization and careful charge; optional echo. |
| `LVL-03-04` | The Echo Chamber | Hard / Standard | Two chained resonators and a separate fragile exact-hit gate | Spheres: S1 m2 [L] L:R1 R:-; S4 m1 [R] L:- R:G3; S5 m1 [R] L:- R:E1. Nodes: R1 res cap6→G1(L); G1 gate th6 L/frag6→R2(L P4); R2 res cap4→G2(L); G2 gate th4 L/frag4; G3 gate th2 R/frag2; E1 gate th1 R. | Activate G1, G2, G3. Solution: Strike S1 L P3; Release R1; Release R2; Strike S4 R P2. | 10 | 55% | 7 | Multi-stage stored motion and exact fragile control. |
| `LVL-03-05` | The Quiet Between | Easy / Relax | Relax: any two of three vault bells; no Backlash | Spheres: S1 m1 [R] L:- R:G1; S2 m2 [L] L:G2 R:-; S3 m3 [R] L:- R:L_bird; S4 m1 [R] L:- R:E1. Nodes: G1 gate th2 R; G2 gate th4 L; L_bird living th3 R→G3(R P2); G3 gate th2 R; E1 gate th1 R. | Activate any 2 of G1, G2, G3. Solution: Strike S1 R P2; Strike S2 L P2. | 9 | 90% | 5 | Relief before the truth; optional Echo. |
| `LVL-03-06` | The Endless Reaction | Expert / Story-Boss | Full Chapter 3 synthesis: mass chain, fragile gates, giant, two resonators, direction split | Spheres: S1 m3 [R] L:- R:S2; S2 m2 [relay] L:- R:G1; S3 m1 [R] L:- R:R1; S6 m1 [L] L:R2 R:-; S7 m1 [R] L:- R:E1. Nodes: G1 gate th6 R/frag6→R1(R P4); R1 res cap6→L1(R); L1 living th6 R→G2(R P4),G3(R P4); G2 gate th4 R/frag4; G3 gate th4 R/frag4→R2(L P3); R2 res cap6→G5(L); G5 gate th6 L/frag6; E1 gate th1 R. | Activate G1, L1, G2, G3, G5. Solution: Strike S1 R P2; Strike S3 R P2; Release R1; Strike S6 L P3; Release R2. | 12 | 50% | 9 | Midpoint mastery: a five-action cascade across every Chapter 3 system. |
| `LVL-04-01` | The Open Gate | Hard / Standard | Both directions of one medium sphere feed separate fragile gates and a resonator | Spheres: S1 m2 [L/R] L:G1 R:G2; S2 m1 [R] L:- R:R1; S3 m1 [L] L:E1 R:-. Nodes: G1 gate th4 L/frag4→R1(R P4); G2 gate th4 R/frag4; R1 res cap6→G3(R); G3 gate th6 R/frag6; E1 gate th1 L. | Activate G1, G2, G3. Solution: Strike S1 L P2; Strike S1 R P2; Strike S2 R P2; Release R1. | 9 | 55% | 6 | Choice of direction, exact fragile limits and delayed release. |
| `LVL-04-02` | The Double Cradle | Hard / Standard | Two linked resonators around a living relay; release timing matters | Spheres: S1 m3 [R] L:- R:S2; S2 m1 [relay] L:- R:G1; S4 m1 [R] L:- R:R2; S5 m1 [L] L:E1 R:-. Nodes: G1 gate th6 R/frag6→R1(R P4); R1 res cap6→L1(R); L1 living th3 R→R2(R P3); R2 res cap6→G2(R); G2 gate th6 R/frag6; E1 gate th1 L. | Activate G1, L1, G2. Solution: Strike S1 R P2; Strike S4 R P3; Release R1; Release R2. | 10 | 50% | 7 | Resonator-to-living-to-resonator cadence; careful power3 on light sphere only. |
| `LVL-04-03` | The Lifting Choir | Hard / Standard | Three living mechanisms each contribute 2 to a shared resonator | Spheres: S1 m1 [R] L:- R:L_bird; S2 m2 [L] L:L_turtle R:-; S3 m3 [R] L:- R:L_giant; S4 m1 [L] L:E1 R:-. Nodes: L_bird living th2 R/frag3→R1(R P2); L_turtle living th4 L/frag4→R1(R P2); L_giant living th6 R/frag6→R1(R P2); R1 res cap6→G1(R); G1 gate th6 R/frag6; E1 gate th1 L. | Activate L_bird, L_turtle, L_giant, G1. Solution: Strike S1 R P2; Strike S2 L P2; Strike S3 R P2; Release R1. | 10 | 50% | 7 | Community of creatures sharing a beat; fragile choices teach restraint. |
| `LVL-04-04` | The Still Orchard | Easy / Relax | Relax: any two of three orchard bells; no Backlash | Spheres: S1 m1 [R] L:- R:G1; S2 m2 [L] L:G2 R:-; S3 m3 [R] L:- R:L_bird; S4 m1 [R] L:- R:E1. Nodes: G1 gate th2 R; G2 gate th4 L; L_bird living th3 R→G3(R P2); G3 gate th2 R; E1 gate th1 R. | Activate any 2 of G1, G2, G3. Solution: Strike S1 R P2; Strike S2 L P2. | 9 | 90% | 5 | Calm before the final ascent; optional Echo. |
| `LVL-04-05` | The Cartographer's Cadence | Hard / Bonus-Spectacle | Bonus spectacle: mass chain, resonator, turtle fan-out, reversed-direction resonator | Spheres: S1 m3 [R] L:- R:S2; S2 m2 [relay] L:- R:G1; S3 m1 [R] L:- R:R1; S4 m1 [R] L:- R:R2; S5 m1 [L] L:E1 R:-. Nodes: G1 gate th6 R/frag6→R1(R P3); R1 res cap6→L1(R); L1 living th6 R/frag6→G2(R P4),R2(R P3); G2 gate th4 R/frag4; R2 res cap6→G3(L); G3 gate th6 L/frag6; E1 gate th1 L. | Activate G1, L1, G2, G3. Solution: Strike S1 R P2; Strike S3 R P3; Release R1; Strike S4 R P3; Release R2. | 10 | 50% | 7 | Spectacle of all systems with a backward final pulse; optional Echo-012. |
| `LVL-04-06` | The First Cradle | Expert / Story-Boss | Finale: directional mass chains, two resonators, giant, heart and the First Cradle gate | Spheres: S1 m1 [R] L:- R:G1; S2 m2 [L] L:S3 R:-; S3 m3 [relay] L:G2 R:-; S4 m3 [R] L:- R:S5; S5 m1 [relay] L:- R:R2; S6 m3 [L] L:S7 R:-; S7 m2 [relay] L:G5 R:-. Nodes: G1 gate th2 R/frag3→R1(R P4); G2 gate th3 L/frag3→R1(R P2); R1 res cap6→L_giant(R); L_giant living th6 R/frag6→G3(R P4),R2(R P3); G3 gate th4 R/frag4; R2 res cap6→L_heart(R); L_heart living th6 R/frag6→G4(R P6); G4 gate th6 R/frag6; G5 gate th6 L/frag6. | Activate G1, G2, G3, L_giant, L_heart, G4, G5. Solution: Strike S1 R P2; Strike S2 L P2; Release R1; Strike S4 R P1; Release R2; Strike S6 L P2. | 12 | 45% | 11 | Finale mastery and final choice; every system contributes. |

**Chapter totals:** Chapter 1 = 6 puzzles (~24 min), Chapter 2 = 6 (~31 min), Chapter 3 = 6 (~36 min), Chapter 4 = 6 (~44 min). With story, Echo reading and optional discovery, expected total is 2.5–4 hours (ASM-005). Optional Echo distribution is 1 / 4 / 4 / 3 across chapters.

## 3. Content unit specification and data format (`cradle-level/1`)

Every level is a JSON document under `data/levels/` with schema version `cradle-level/1` and the following fields. Files are validated by `CMP-004` and the solver `CMP-005` before build.

| Field | Rule |
|---|---|
| `schema` | Exactly `"cradle-level/1"`. |
| `id` | Unique `LVL-<WW>-<NN>` matching the launch map. |
| `chapter` | One of `CHAP-01..CHAP-04`. |
| `index` | Integer 1–6 matching ID suffix. |
| `titleKey`, `title` | Localization key `level.<id>.title` with English fallback text. |
| `tier` | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`. |
| `type` | `Tutorial`, `Standard`, `Relax`, `Story-Boss`, `Bonus-Spectacle`. |
| `backlashEnabled` | Boolean; must be `false` for Tutorial and Relax, `true` for Standard/Story-Boss/Bonus-Spectacle. |
| `winEnabled` | Boolean; `true` for launch levels. |
| `estimatedMinutes` | Positive number matching the launch map ±1 min. |
| `actionBudget` | Solver cap; ≥ canonical actions + 2; never a player limit. |
| `minSolutionActions` | Length of canonical solution; validator requires BFS shortest solution to equal this. |
| `music` | Existing `MUS-*` ID. |
| `storyBefore`, `storyAfter` | Arrays of existing `STB-*` IDs. |
| `restorationMilestone` | `RESTORE-01A`, `RESTORE-01B`, `RESTORE-02..08` or `null`. |
| `spheres[]` | `{id, mass:1..3, strikeDirections: subset of [L,R] (may be empty for relay-only spheres), outLeft: target id|null, outRight: target id|null}`; max 7 spheres; IDs unique; targets exist in spheres or nodes. |
| `nodes[]` | `{id, kind: gate|living|resonance, archetype, threshold, acceptDirection: L|R|Any, fragileLimit: int 1..12|null, outputs:[{to, direction, momentum 1..12}], optional: bool, echoId: ECHO-xxx|null, capacity, outTarget, outDirection, minRelease}`; max 12 nodes; gate/living use threshold+outputs; resonance uses capacity+outTarget+outDirection+minRelease; optional Echo node has `optional=true` and an `ECHO-NNN` ID. |
| `goals` | `{required: [node IDs], anyOf: {nodes:[node IDs], count:int}|null}`; at least one goal; all IDs exist; all goal nodes are gates/living (not resonance). |
| `hintSolution[]` | Ordered actions: `{action:"strike", sphere, direction:"L"|"R", power:1..3}` or `{action:"release", node}`; solves the level without Backlash and matches solver canonical solution. |
| `optionalEchoCount` | Integer equal to the number of optional Echo nodes in this level (0 or 1). |

**Validation rules (automated):** unique IDs; schema version present; allowed enums; masses 1–3; powers 1–3; node references resolve; sphere/node caps; no sphere-node ID collisions; `backlashEnabled` rule; optionalEchoCount matches; goal nodes exist; canonical solution replays without error or Backlash; all goals active; `minSolutionActions` equals BFS shortest solution; canonical length ≤ actionBudget; BFS solves level within actionBudget; every optional Echo is reachable in a non-Backlash sequence; no fragile node in Tutorial/Relax; chain queue never exceeds 64 events; all 12 `ECHO-001..ECHO-012` appear exactly once in the launch set; `STB`/`MUS`/`RESTORE` refs exist.

**Small JSON example (`LVL-01-05` excerpt):**

```json
{
  "schema": "cradle-level/1",
  "id": "LVL-01-05",
  "chapter": "CHAP-01",
  "index": 5,
  "titleKey": "level.LVL-01-05.title",
  "title": "The Echo Jar",
  "tier": "Medium",
  "type": "Standard",
  "backlashEnabled": true,
  "winEnabled": true,
  "estimatedMinutes": 5,
  "actionBudget": 9,
  "minSolutionActions": 3,
  "music": "MUS-003",
  "storyBefore": [],
  "storyAfter": [
    "STB-006"
  ],
  "restorationMilestone": "RESTORE-02",
  "spheres": [
    {
      "id": "S1",
      "mass": 1,
      "strikeDirections": [
        "R"
      ],
      "outLeft": null,
      "outRight": "R1"
    }
  ],
  "nodes": [
    {
      "id": "R1",
      "kind": "resonance",
      "archetype": "resonator",
      "acceptDirection": "R",
      "capacity": 4,
      "fragileLimit": null,
      "outTarget": "G1",
      "outDirection": "R",
      "minRelease": 1,
      "threshold": null,
      "outputs": [],
      "optional": false,
      "echoId": null
    },
    {
      "id": "G1",
      "kind": "gate",
      "archetype": "workshop_gate",
      "threshold": 4,
      "acceptDirection": "R",
      "fragileLimit": null,
      "outputs": [],
      "optional": false,
      "echoId": null
    }
  ],
  "goals": {
    "required": [
      "G1"
    ],
    "anyOf": null
  },
  "hintSolution": [
    {
      "action": "strike",
      "sphere": "S1",
      "direction": "R",
      "power": 2
    },
    {
      "action": "strike",
      "sphere": "S1",
      "direction": "R",
      "power": 2
    },
    {
      "action": "release",
      "node": "R1"
    }
  ],
  "optionalEchoCount": 0
}
```

Machine-readable files: [`data/levels/LVL-01-05.json`](data/levels/LVL-01-05.json) and [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json).

## 4. Full sample levels (8 samples, covering every type)

Each sample lists goal, limits, layout, canonical solution, optional Echo / Resonant condition, teaching purpose, expected time and Psych Rationale. Layout lines are generated from the same data the solver verifies.

### Sample 1 — `LVL-01-01` The First Nudge (Tutorial)

- **Goal:** G1 active. Strike S1 to the right with power 1 (light sphere P=1×1=1). **Limits:** `backlashEnabled=false`, `actionBudget=5`, `minSolutionActions=1`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `G1`.
- **Layout (nodes):** G1 Gate: threshold 1, accepts R; outputs: none.
- **Canonical solution:** Strike S1 R P1. Strike S1 R power 1 → P=1 reaches G1 (threshold 1) and opens the workshop gate.
- **Optional Echo:** none in this level; Resonant cannot be awarded here.
- **Teaching purpose / new idea:** Strike Posts and the Power Ring. Learn walking to Strike Posts, opening the Power Ring and sending a single pulse. The goal is one gate with threshold 1, so any correct strike succeeds; the lesson is that Nomi's chosen power becomes motion in the sphere.
- **Expected time:** 3 min (Tutorial). **Psych rationale:** First competence and cause/effect; safe no-backlash tutorial.

### Sample 2 — `LVL-01-04` The Forked Path (Easy / Standard)

- **Goal:** G_L and G_R active. S1 is medium (mass 2): power 1 gives P=2 in either chosen direction. **Limits:** `backlashEnabled=true`, `actionBudget=7`, `minSolutionActions=2`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 2 (Medium), strike dirs `L,R`; outLeft `G_L`, outRight `G_R`.
- **Layout (nodes):** G_L Gate: threshold 2, accepts L; outputs: none; G_R Gate: threshold 2, accepts R; outputs: none.
- **Canonical solution:** Strike S1 L P1; Strike S1 R P1. Strike S1 L power 1 → G_L active; strike S1 R power 1 → G_R active.
- **Optional Echo:** none in this level; Resonant cannot be awarded here.
- **Teaching purpose / new idea:** Directional impact: left and right posts send the pulse different ways. Teach directional impact: one medium sphere has both a left gate and a right gate. The player must use the left post for G_L and the right post for G_R; the sphere is a fork, not a one-way switch.
- **Expected time:** 4 min (Easy). **Psych rationale:** Directional agency and reading the two target lanes.

### Sample 3 — `LVL-01-06` The Quiet Bench (Relax / Easy)

- **Goal:** Any 2 of G1, G2, G3 active. Strike S1 R power 2 (P=2) and S2 L power 2 (P=4). **Limits:** `backlashEnabled=false`, `actionBudget=9`, `minSolutionActions=2`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `G1`; `S2` mass 2 (Medium), strike dirs `L`; outLeft `G2`, outRight `-`; `S3` mass 3 (Heavy), strike dirs `R`; outLeft `-`, outRight `G3`; `S4` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `E1`.
- **Layout (nodes):** G1 Gate: threshold 2, accepts R; outputs: none; G2 Gate: threshold 4, accepts L; outputs: none; G3 Gate: threshold 6, accepts R; outputs: none; E1 Gate [optional ECHO-001]: threshold 1, accepts R; outputs: none.
- **Canonical solution:** Strike S1 R P2; Strike S2 L P2. Strike S1 R power 2 → G1; strike S2 L power 2 → G2. Optional Echo-001: strike S4 R power 1.
- **Optional Echo:** `ECHO-001` — The Quiet Bench: One warm note still hangs in the workshop air. Activate optional node `E1` (threshold 1, accepts R) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.
- **Teaching purpose / new idea:** Relax: any two of three bells; no Backlash. Relax level with three independent bells, any two needed, and Backlash disabled. It previews an optional Echo node without pressure; reading three different threshold values lets the player choose which two to wake.
- **Expected time:** 5 min (Easy). **Psych rationale:** Calm and autonomy; optional Echo preview.

### Sample 4 — `LVL-02-02` The Slow Shell (Medium / Standard)

- **Goal:** L1 and G1 active. L1 (turtle) needs stored 4: strike S_A L power 2 (2) and S_B L power 2 (2) → wake → emits 2 to G1. **Limits:** `backlashEnabled=true`, `actionBudget=8`, `minSolutionActions=2`; no timer and no player action limit.
- **Layout (spheres):** `S_A` mass 1 (Light), strike dirs `L`; outLeft `L1`, outRight `-`; `S_B` mass 1 (Light), strike dirs `L`; outLeft `L1`, outRight `-`; `S_C` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `E1`.
- **Layout (nodes):** L1 Living (turtle): accumulates to 4, accepts L; outputs: G1 L P2; G1 Gate: threshold 2, accepts L; outputs: none; E1 Gate [optional ECHO-002]: threshold 1, accepts R; outputs: none.
- **Canonical solution:** Strike S_A L P2; Strike S_B L P2. Strike S_A L power 2; strike S_B L power 2 → L1 active → G1 active. Optional Echo-002: strike S_C R power 1.
- **Optional Echo:** `ECHO-002` — The Slow Shell: A small green leaf is tucked beneath the turtle's shell. Activate optional node `E1` (threshold 1, accepts R) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.
- **Teaching purpose / new idea:** Accumulating motion across two impacts; optional Echo. Introduce living accumulation across two strikes: neither light sphere alone supplies 4 momentum to the turtle. The player must notice that living mechanisms store motion between actions, then wake and relay an output pulse to the gate.
- **Expected time:** 5 min (Medium). **Psych rationale:** Accumulation and patience; gentle creature payoff.

### Sample 5 — `LVL-03-03` The Sifting Shaft (Hard / Standard)

- **Goal:** G1 and G2 active. S1 power 2 gives P=6; S2 (mass 2) keeps P_out=2×floor(6/2)=6 → G1 (limit 6). Charge R1 with two S3 L power 2 strikes (2+2=4), release → G2 (threshold/limit 4). **Limits:** `backlashEnabled=true`, `actionBudget=10`, `minSolutionActions=4`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 3 (Heavy), strike dirs `R`; outLeft `-`, outRight `S2`; `S2` mass 2 (Medium), strike dirs `none`; outLeft `-`, outRight `G1`; `S3` mass 1 (Light), strike dirs `L`; outLeft `R1`, outRight `-`; `S4` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `E1`.
- **Layout (nodes):** G1 Gate: threshold 6, accepts R, fragile limit 6; outputs: none; R1 Resonator: accepts L, capacity 4, min release 1, releases to G2 direction L; G2 Gate: threshold 4, accepts L, fragile limit 4; outputs: none; E1 Gate [optional ECHO-004]: threshold 1, accepts R; outputs: none.
- **Canonical solution:** Strike S1 R P2; Strike S3 L P2; Strike S3 L P2; Release R1. Strike S1 R power 2 → S2 → G1 (6); strike S3 L power 2 twice → R1 4; release R1 → G2 (4). Optional Echo-004: strike S4 R power 1.
- **Optional Echo:** `ECHO-004` — The Sifting Shaft: A brass bead rolls the same path every time. Activate optional node `E1` (threshold 1, accepts R) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.
- **Teaching purpose / new idea:** Mass quantization through a medium sphere; fragile limit 6; resonance charge 4. Combine mass quantization with fragile limits: heavy S1 at power 2 gives 6, medium S2 (mass 2) passes 2×floor(6/2)=6 to fragile G1 (limit 6); power 3 would produce 8 and Backlash. The second circuit requires two measured charges into R1 (capacity 4) before release.
- **Expected time:** 7 min (Hard). **Psych rationale:** Mass quantization and careful charge; optional echo.

### Sample 6 — `LVL-03-06` The Endless Reaction (Expert / Story-Boss)

- **Goal:** G1, L1, G2, G3, G5 active. S1 R power 2 → S2 → G1 (6, limit 6) → R1 +4; S3 R power 2 → R1 6; release R1 → giant wakes → G2 (4, limit 4) and G3 (4, limit 4) → R2 +3; S6 L power 3 → R2 6; release R2 → G5 (6, limit 6). **Limits:** `backlashEnabled=true`, `actionBudget=12`, `minSolutionActions=5`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 3 (Heavy), strike dirs `R`; outLeft `-`, outRight `S2`; `S2` mass 2 (Medium), strike dirs `none`; outLeft `-`, outRight `G1`; `S3` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `R1`; `S6` mass 1 (Light), strike dirs `L`; outLeft `R2`, outRight `-`; `S7` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `E1`.
- **Layout (nodes):** G1 Gate: threshold 6, accepts R, fragile limit 6; outputs: R1 R P4; R1 Resonator: accepts R, capacity 6, min release 1, releases to L1 direction R; L1 Living (giant): accumulates to 6, accepts R; outputs: G2 R P4, G3 R P4; G2 Gate: threshold 4, accepts R, fragile limit 4; outputs: none; G3 Gate: threshold 4, accepts R, fragile limit 4; outputs: R2 L P3; R2 Resonator: accepts L, capacity 6, min release 1, releases to G5 direction L; G5 Gate: threshold 6, accepts L, fragile limit 6; outputs: none; E1 Gate [optional ECHO-007]: threshold 1, accepts R; outputs: none.
- **Canonical solution:** Strike S1 R P2; Strike S3 R P2; Release R1; Strike S6 L P3; Release R2. Strike S1 R power 2; strike S3 R power 2; release R1; strike S6 L power 3; release R2. Optional Echo-007: strike S7 R power 1.
- **Optional Echo:** `ECHO-007` — The Endless Reaction: The first echo of Nomi's strike, circling home. Activate optional node `E1` (threshold 1, accepts R) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.
- **Teaching purpose / new idea:** Full Chapter 3 synthesis: mass chain, fragile gates, giant, two resonators, direction split. Chapter 3 climax: a heavy-to-medium mass chain opens a fragile gate, feeds resonator R1, wakes the giant, splits to fragile G2/G3, and sends a leftward output into R2; a light sphere tops R2 to 6 for the final fragile gate. Every rule is combined with visible numbers and safe backup steps.
- **Expected time:** 9 min (Expert). **Psych rationale:** Midpoint mastery: a five-action cascade across every Chapter 3 system.

### Sample 7 — `LVL-04-05` The Cartographer's Cadence (Hard / Bonus-Spectacle)

- **Goal:** G1, L1, G2, G3 active. S1 R power 2 → S2 → G1 (6, limit 6) → R1 +3; S3 R power 3 → R1 6; release R1 → turtle wakes (6, limit 6) → G2 (4, limit 4) and R2 +3; S4 R power 3 → R2 6; release R2 emits L 6 → G3 (6, limit 6). **Limits:** `backlashEnabled=true`, `actionBudget=10`, `minSolutionActions=5`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 3 (Heavy), strike dirs `R`; outLeft `-`, outRight `S2`; `S2` mass 2 (Medium), strike dirs `none`; outLeft `-`, outRight `G1`; `S3` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `R1`; `S4` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `R2`; `S5` mass 1 (Light), strike dirs `L`; outLeft `E1`, outRight `-`.
- **Layout (nodes):** G1 Gate: threshold 6, accepts R, fragile limit 6; outputs: R1 R P3; R1 Resonator: accepts R, capacity 6, min release 1, releases to L1 direction R; L1 Living (turtle): accumulates to 6, accepts R, fragile limit 6; outputs: G2 R P4, R2 R P3; G2 Gate: threshold 4, accepts R, fragile limit 4; outputs: none; R2 Resonator: accepts R, capacity 6, min release 1, releases to G3 direction L; G3 Gate: threshold 6, accepts L, fragile limit 6; outputs: none; E1 Gate [optional ECHO-012]: threshold 1, accepts L; outputs: none.
- **Canonical solution:** Strike S1 R P2; Strike S3 R P3; Release R1; Strike S4 R P3; Release R2. Strike S1 R power 2; strike S3 R power 3; release R1; strike S4 R power 3; release R2. Optional Echo-012: strike S5 L power 1.
- **Optional Echo:** `ECHO-012` — The Cartographer's Cadence: A map of every gentle motion in Resonance. Activate optional node `E1` (threshold 1, accepts L) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.
- **Teaching purpose / new idea:** Bonus spectacle: mass chain, resonator, turtle fan-out, reversed-direction resonator. Bonus/Spectacle synthesis: the mass chain feeds R1, the turtle wake fans out to G2 and R2, and R2 releases a pulse leftward into G3. It previews final-level cadence with generous action budget and an optional Echo.
- **Expected time:** 7 min (Hard). **Psych rationale:** Spectacle of all systems with a backward final pulse; optional Echo-012.

### Sample 8 — `LVL-04-06` The First Cradle (Expert / Story-Boss / Finale)

- **Goal:** G1, G2, G3, L_giant, L_heart, G4, G5 active. S1 R p2 → G1 (+4 to R1); S2 L p2 → S3 (mass 3) emits 3 → G2 (+2 to R1 = 6); release R1 → giant wakes → G3 and R2+3; S4 R p1 → S5 emits 3 → R2 6; release R2 → heart wakes → G4; S6 L p2 → S7 emits 6 → G5. **Limits:** `backlashEnabled=true`, `actionBudget=12`, `minSolutionActions=6`; no timer and no player action limit.
- **Layout (spheres):** `S1` mass 1 (Light), strike dirs `R`; outLeft `-`, outRight `G1`; `S2` mass 2 (Medium), strike dirs `L`; outLeft `S3`, outRight `-`; `S3` mass 3 (Heavy), strike dirs `none`; outLeft `G2`, outRight `-`; `S4` mass 3 (Heavy), strike dirs `R`; outLeft `-`, outRight `S5`; `S5` mass 1 (Light), strike dirs `none`; outLeft `-`, outRight `R2`; `S6` mass 3 (Heavy), strike dirs `L`; outLeft `S7`, outRight `-`; `S7` mass 2 (Medium), strike dirs `none`; outLeft `G5`, outRight `-`.
- **Layout (nodes):** G1 Gate: threshold 2, accepts R, fragile limit 3; outputs: R1 R P4; G2 Gate: threshold 3, accepts L, fragile limit 3; outputs: R1 R P2; R1 Resonator: accepts R, capacity 6, min release 1, releases to L_giant direction R; L_giant Living (giant): accumulates to 6, accepts R, fragile limit 6; outputs: G3 R P4, R2 R P3; G3 Gate: threshold 4, accepts R, fragile limit 4; outputs: none; R2 Resonator: accepts R, capacity 6, min release 1, releases to L_heart direction R; L_heart Living (heart): accumulates to 6, accepts R, fragile limit 6; outputs: G4 R P6; G4 Gate: threshold 6, accepts R, fragile limit 6; outputs: none; G5 Gate: threshold 6, accepts L, fragile limit 6; outputs: none.
- **Canonical solution:** Strike S1 R P2; Strike S2 L P2; Release R1; Strike S4 R P1; Release R2; Strike S6 L P2. Strike S1 R power 2; strike S2 L power 2; release R1; strike S4 R power 1; release R2; strike S6 L power 2.
- **Optional Echo:** none in this level; Resonant cannot be awarded here.
- **Teaching purpose / new idea:** Finale: directional mass chains, two resonators, giant, heart and the First Cradle gate. Finale: five input circuits feed two resonators, a giant and the mechanical heart, ending at the First Cradle gate G5. Each fragile limit matches an exact safe pulse; every system contributes before the player reaches the final three-way choice.
- **Expected time:** 11 min (Expert). **Psych rationale:** Finale mastery and final choice; every system contributes.

## 5. Content pipeline

- **Authoring:** levels are authored in a Unity editor window (`Level Editor`, companion to `CMP-005`) that edits a `cradle-level/1` JSON document; a template starts with one sphere, one gate and one post. Authors pick sphere masses/directions, node kinds/thresholds/fragile limits, outputs and goals from dropdowns; no raw IDs are typed.
- **Validation before acceptance:** (1) schema/field validator (`CMP-004`); (2) solver checks shortest solution, canonical solution, hint match, all optional Echo reachability, acyclic/no-overflow chains; (3) 100-run domain replay compares state hashes; (4) human playtest against time/success targets; (5) readability check at 1080p and 150% text.
- **Rejection criteria (any one rejects):** unsolvable; BFS solution shorter than `minSolutionActions`; canonical solution fails or triggers Backlash; hint mismatch; optional Echo unreachable; infinite/overflowing chain; fragile node in Tutorial/Relax; goal node unknown; duplicate or colliding IDs; more than 7 spheres or 12 nodes; estimated time outside target after two playtests; duplicate teaching idea with no twist; any `TEMP-ASSET` in a build candidate.
- **Production rate estimate:** 1–2 fully validated levels per designer-week once the editor and solver are stable (ASM-022; validate in vertical slice). With 1–2 designers and 24 levels, content production is 12–18 working weeks including playtests.
- **Versioning and rollback:** level JSON is versioned in Git; release builds read immutable content from the `Content/Levels` Addressables/Resources group keyed by ID. A broken level can be replaced by a patched JSON while save data (`completedLevelIds`, `resonantLevelIds`, `echoArchive`) remains keyed by stable IDs and is never deleted by rollback. No live server is required.
- **Quality bar for release:** all 24 levels pass validator and solver; 8 samples match full specs; each level has at least one human playtest log within ±1.5 min of target or a recorded adjustment; zero P0/P1 content defects; all story/music/restoration references resolve; all 12 optional Echoes are reachable and collectible in one save.

## 6. Post-launch content

`N/A — no live operations, events or post-launch content cadence in the premium v1.0 scope (DEC-006).` Post-launch maintenance covers bug fixes, localization patches and optional accessibility improvements; new levels would be a separate content-pack decision in the Decision Log, not live ops.

## 7. Level acceptance criteria

- [x] Every level has an ID, tier, type, goal, canonical solution and action budget; 24 levels across four chapters.
- [x] 8 full sample levels are specified, covering Tutorial, Easy, Medium, Hard, Expert, Relax, Story-Boss and Bonus-Spectacle; living mechanisms, resonators, fragile nodes and optional Echoes all appear.
- [x] Difficulty curve uses sawtooth ramps with four Relax relief levels; per-level table is authoritative.
- [x] No level requires a paid hint or purchase; hints are free and solver-derived.
- [x] Relax and Tutorial levels disable Backlash; 12 optional Echo nodes exist and all are solver-reachable.
- [x] `cradle-level/1` data format, validation rules and two machine-readable sample files exist; local verifier confirms all 24 canonical solutions, BFS minima and Echo reachability.
- [x] Every level's target duration is an `ASM` to be validated in prototype/vertical-slice playtests.
- [x] All content units are checked for solvability, hint mismatch, Backlash and broken references by the documented pipeline; no unfilled placeholder IDs exist.
