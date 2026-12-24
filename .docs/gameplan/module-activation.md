# Module Activation Report

- Preset: **Standard** (ASM-001; DEC-001)
- Classification summary: puzzle with narrative-adventure influence; level sessions; 4 chapters / 24 handcrafted levels; 2.5D side-view; 3D-rendered sprites on layered 2D sets; move + directional strike + release; character-led linear story with a final choice; layered complexity; Windows PC keyboard/mouse + gamepad; premium one-off; small team.
- Experience Hypothesis: see `profile.md` §Experience Hypothesis.
- Active modules: **19** · NOT APPLICABLE: **4** · BLOCKED: **0**.

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core; Gate 1 requires a complete, falsifiable profile. | User brief `FACT-USER`; classification reference. | `profile.md` | Gate 1 review; Experience Hypothesis testable. |
| Mechanics and interaction | ACTIVE | Core; walking, Strike Posts, power/direction, pulse chains, resonators, living mechanisms, Backlash, hints, tutorial. | `profile.md`; `simulation.md`; `references/game-feel-and-reward.md`. | `mechanics.md` | Mechanics acceptance checklist; linked `TC-*` cases. |
| UI and screens | ACTIVE | Standard/Full deliverable; 17 screens, Power Ring, Pulse View, node inspector, story, pause, settings, choice. | `mechanics.md`; art tokens; accessibility rules. | `screens-and-ui.md` | UI acceptance checklist; `TC-UI-*`. |
| Player experience | ACTIVE | Always-loaded lens; every mechanic needs a need + principle + evidence strength. | `references/player-experience-principles.md`; `profile.md`. | Rationale tables in `profile.md`, `mechanics.md`, `levels.md`, `narrative.md`, `reward-map.md` | Review against player promise and Thank You Test. |
| Prototype and validation | ACTIVE | Always-loaded gates; smallest prototype and pass/fail outcomes required. | `references/quality-gates-and-validation.md`; QA module. | `profile.md` §Smallest prototype; `test-notes.md` §5 | Gate 4 outcome recorded as `HOLD` until real tests exist. |
| Reuse audit | ACTIVE | Always-loaded; inspect portfolio and engine options before specifying new systems. | Workspace inspection; GitHub org repo inspection; Unity package baseline. | `reuse-register.csv` | Gate 2 review; every candidate has a decision and evidence. |
| Technical architecture | ACTIVE | Standard/Full deliverable; Unity baseline, systems, save, determinism, budgets, build plan. | `mechanics.md`; `simulation.md`; `references/unity-production-standards.md`; reuse register. | `technical-plan.md` | Technical acceptance checklist; build/perf tests `HOLD` on real hardware. |
| Art and asset pipeline | ACTIVE | Core; 2.5D look, four chapters, 3D-rendered sprites, living metal creatures, UI and store art need a full contract. | `profile.md`; `references/dimension-and-camera-guide.md`; `modules/art-and-asset-pipeline.md`. | `art-assets.md`; `data/asset-register.csv`; prompts in `asset-engine.md` | Art acceptance checklist; visual review pending production. |
| QA and playtesting | ACTIVE | Standard/Full deliverable; solver validation, test cases, playtest protocol, prototype and release gates. | Requirements; mechanics; levels; accessibility; analytics. | `test-notes.md` | Test cases exist; execution/evidence `HOLD` until build and playtests run. |
| Accessibility and localization | ACTIVE | Core; measurable a11y rules and launch-language plan required. | `screens-and-ui.md`; `animation-audio.md`; `profile.md`. | `accessibility-localization.md` | Accessibility checklist; tests `TC-A11Y-*`, `TC-LOC-*`; execution `HOLD`. |
| Ethics | ACTIVE | Always-loaded hard rules; Standard requires a full audit. | All mechanic, screen, narrative, analytics and release specs. | `ethics-audit.md` | Full `EQ-01..EQ-21` audit; zero open FIX at design stage. |
| Game feel and reward | ACTIVE | Always-loaded; feedback ladder, colour-combo steps, chain/discovery/payoff moments. | `references/game-feel-and-reward.md`; `animation-audio.md`; `mechanics.md`. | `reward-map.md`; colour combo in `screens-and-ui.md`/`animation-audio.md` | Reward-map checklist; every row has timing, level, need/evidence and reduced-motion variant. |
| Level and content design | ACTIVE | Core; 24 handcrafted puzzles across 4 chapters; Standard requires 5–10 full samples (8 delivered). | `mechanics.md`; `simulation.md`; narrative beats. | `levels.md`; `data/levels/LVL-01-05.json`; `data/levels/LVL-04-06.json` | Level acceptance checklist; solver/validator tests; execution `HOLD`. |
| Narrative and world | ACTIVE | Story, cast, living creatures and the truth of the Endless Reaction are the game's identity. | User brief; `levels.md`; `art-assets.md`; `animation-audio.md`. | `narrative.md` | Narrative acceptance checklist; beat IDs resolve to levels; all beats skippable. |
| Progression and economy | NOT APPLICABLE | No currency, upgrades, shop, resource decisions or economy. Linear chapter unlock and non-economic Resonant marks/Echo Archive live in `levels.md` and `narrative.md`. | — | — | — |
| Simulation and systems | ACTIVE | Core mechanics are a deterministic event-queue momentum system: sphere mass/quantization, directional pulses, gates, living accumulation, resonators, fragile Backlash and goal state. | `modules/simulation-and-systems.md`; `mechanics.md`. | `simulation.md` | Simulation acceptance checklist; validation scenarios and solver tests. |
| AI and procedural systems | NOT APPLICABLE | All 24 levels are handcrafted; no runtime AI, procedural generation, adaptive difficulty or opponent exists. The authoring solver is an editor/QA tool specified in `levels.md` and `technical-plan.md`. | — | — | — |
| Animation and audio | ACTIVE | Nomi, living creatures, pulse travel, bells/gears, UI states, ambient layers, music and haptics communicate every state and payoff. | `mechanics.md`; `art-assets.md`; `references/game-feel-and-reward.md`. | `animation-audio.md` | Animation/audio acceptance checklist; coverage audit in `asset-engine.md`. |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase (ASM-003; DEC-006). No ads, IAP, subscriptions, events or live ops. | — | — | — |
| Retention | NOT APPLICABLE | Single-player premium story adventure; no daily loop, streak, event or notification feature requested. Clean session endings are owned by `mechanics.md` and `screens-and-ui.md`. | — | — | — |
| Analytics and privacy | ACTIVE | Opt-in telemetry is used for prototype/playtest evidence and quality tuning; no personal data and no events before consent. | `profile.md`; `modules/analytics-and-privacy.md`; `screens-and-ui.md`. | `analytics-privacy.md` | Analytics acceptance checklist; `TC-ANL-*`; execution `HOLD`. |
| Release and legal | ACTIVE | Standard/Full deliverable; policy register, store checklist, privacy summary, licences, production plan and 90-day plan. | All sections; `profile.md`; org repository evidence. | `release-legal.md`; `registers/policy-register.md` | Release checklist; legal/trademark sign-off pending (OQ-001, OQ-005). |
| Asset prompts | ACTIVE | Mandatory for every preset; every generated asset and sourced font listed with zero missing prompts. | All `AST`, `ANM`, `SFX`, `MUS` and store IDs. | `asset-engine.md` | Coverage audit in `asset-engine.md` reports zero missing prompts; re-run `tools/validate_package.py`. |

## Notes

- Every conditional module has a status and reason; inactive modules are recorded as `N/A — reason` in `deliverable-manifest.md` and `GAME-DESIGN.md`.
- Multiplayer/network was not requested and has no module; no networking is designed.
- Combat, physics, puzzle rules and education are designed inside `mechanics.md`, `simulation.md`, `levels.md` and `narrative.md`, not as separate modules.
- Gate 2 reuse findings did not change activation: local portfolio has no runtime component/asset library to reuse; the org build pipeline and Unity engine packages are configured or reused as recorded in `reuse-register.csv`.
