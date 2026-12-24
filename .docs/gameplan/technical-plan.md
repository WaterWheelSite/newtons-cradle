# Technical Plan — Unity 6 LTS, Deterministic Pulse Network, Save and Build

Owner of the game-specific Unity baseline, assemblies, system contracts, save/migration, performance budgets, platform adaptation, build pipeline, debug strip list and coding standards. General Unity architecture principles live in `references/unity-production-standards.md`; the domain model and determinism rules live in `simulation.md`; dimension/camera rules live in `references/dimension-and-camera-guide.md`; test design lives in `test-notes.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity editor | **Unity 6 LTS** | Install newest verified **6000.3.x LTS** patch at bootstrap and record exact patch in `BUILD.md` and `Packages/manifest.json`; verify current LTS before download (`POL-012`). This document does not fabricate a patch number. | Stability; URP 2D support; long-term LTS. | Technical lead |
| Render pipeline | **URP 2D Renderer** | `com.unity.render-pipelines.universal`, version pinned by chosen Unity LTS in `Packages/manifest.json`; 2D Renderer asset with sorting layers and 2D Lights; no 3D renderer features. | Matches 2.5D layered sprites and 2D lights; performance. | Technical lead |
| Scripting backend | **IL2CPP** | Windows x64 standalone; API Compatibility Level .NET Standard 2.1; Managed Stripping Level Medium with link.xml for reflection-free code. | Performance and stripping safety. | Technical lead |
| Minimum OS | **Windows 10 22H2 / Windows 11, 64-bit** | No 32-bit build; verify current storefront/OS support at submission (`POL-011`). | Target platform (ASM-002). | Technical lead |
| Input | **Unity Input System** | `com.unity.inputsystem`, version pinned in manifest; one action map per device with shared intents `WalkLeft`, `WalkRight`, `Interact`, `CyclePower`, `ConfirmStrike`, `ReleaseResonance`, `TogglePulseView`, `Inspect`, `Undo`, `Reset`, `Hint`, `Pause`, `Back`, `AdvanceStory`, `SkipStory`, `ChoiceNext`, `ChoicePrev`, `ChoiceConfirm`. | Keyboard/mouse + gamepad parity. | Technical lead |
| UI text | **uGUI + TextMeshPro** | `com.unity.ugui` package version pinned by LTS; TMP font assets for Space Grotesk and Atkinson Hyperlegible; CanvasScaler 1920x1080, match 0.5. | Crisp text, scaling, accessibility. | UI developer |
| Localization | **Unity Localization** | `com.unity.localization`, version pinned in manifest; English launch string table plus pseudo-locale table; all strings keyed. | Keyed text, no baked text; future languages. | UI developer |
| Content data | **JSON authoring + ScriptableObject runtime** | Levels authored as `cradle-level/1` JSON in `Assets/Data/Levels`; validated and imported to immutable ScriptableObject definitions at build; story/strings in Unity Localization tables. | Schema validation and designer workflow. | Technical lead |
| Testing | **Unity Test Framework** | `com.unity.test-framework`, version pinned in manifest; EditMode tests for domain/solver/save/validator, PlayMode for flow/HUD/chain presentation. | Automated regression. | QA / Technical lead |
| Asset loading | **Addressables** | `com.unity.addressables`, version pinned in manifest; chapter bundles (`bg_c1..c4`, audio, level group); boot-critical UI in Resources. | Load/unload chapter memory cleanly. | Technical lead |
| Version control | **Git + Git LFS** | LFS patterns `*.png`, `*.psd`, `*.wav`, `*.ogg`, `*.blend`, `*.fbx`; ignore `Library/`, `Temp/`, `Logs/`, `Obj/`, `UserSettings/`, `Builds/`, `ArtSource/Exports/`. | Reproducible team workflow. | Producer |

**Package versions rule:** exact package versions are recorded in `Packages/manifest.json` and `BUILD.md` on first project bootstrap; no version is claimed here without an actual Unity project. All packages are Unity Companion License unless listed in the licence register (`release-legal.md` §5).

## 2. Architecture and assembly boundaries

| Assembly | Direction | Responsibilities | Owns | Must not reference |
|---|---|---|---|---|
| `NewtonCradle.Domain` | Pure C# | Integer strike pulse, mass quantization, directional routing, FIFO chain queue, gate/living/resonance/fragile rules, Echo activation, goals, snapshots, state hash, solver core. | `CMP-002`, `CMP-003`, `CMP-005` core logic. | Presentation, UI, audio, file I/O, platform services. |
| `NewtonCradle.Application` | References Domain | Session/state machine, level loading use cases, hint tier selection, story/Archive/choice orchestration, tutorial gating, analytics event intents. | `CMP-006`, `CMP-013` orchestration, `SYS-005`. | Unity UI, platform SDKs, filesystem details. |
| `NewtonCradle.Infrastructure` | References Application/Domain | Save/backup/migration, settings persistence, consent storage, local analytics queue, platform adapters behind interfaces, logging. | `CMP-007`, `CMP-011`, `CMP-012`. | Gameplay rules. |
| `NewtonCradle.Presentation` | References Application/Domain | MonoBehaviour presenters, input intent adapter, UI screen stack, Power Ring/Pulse HUD, camera/parallax, animation/VFX, audio/haptic manager, story overlay, pulse-ribbon playback. | `CMP-001`, `CMP-008`, `CMP-009`, `CMP-010`. | Direct platform calls; must not compute pulse rules itself. |
| `NewtonCradle.Content` | References Domain/Application | Level ScriptableObjects/JSON import, localization tables, content validator, story beat tables, Echo Archive definitions. | `CMP-004`, `CMP-014` data. | Scene-specific code. |
| `NewtonCradle.Editor` | Editor only | Level Editor window, solver/validator runner, build validator, debug menu host, asset import checks. | `CMP-005`, `SYS-017`. | Runtime assembly (except reading public definitions). |
| `NewtonCradle.Tests.EditMode` | Editor test | Domain rule tests, solver replay, content validation, save migration, analytics queue. | TC-GP, TC-LVL, TC-SAVE, TC-ANL automated tests. | Scene objects. |
| `NewtonCradle.Tests.PlayMode` | PlayMode test | Explore/Strike Post flow, Power Ring, Pulse View, Backlash/Solved, settings, audio/haptic event smoke, pulse presentation sync. | TC-UI, TC-INP, TC-ANM, TC-AUD smoke. | External network. |

**Dependency rule:** input device events → `CMP-001` intents → Application commands → Domain rules → ordered event log (`strike`, `release`, `sphere_pass`, `stall`, `deflect`, `activate`, `accumulate`, `charge`, `backlash`, `solved`) → presenters (UI, camera, animation, audio). Platform services (analytics, save, speech/readability) sit behind interfaces and can be replaced by test doubles. Core gameplay never depends on analytics, network or optional services.

### Key systems

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| `SYS-001` Boot & app lifecycle | Boot splash, load settings/save, restore reduced-motion/audio/consent, scene routing, focus-loss pause, clean shutdown. | `AppStateChanged`, `SceneLoadRequested`; `IBootService.Initialize()` | Works fully offline; save failure shows recovery modal; focus loss pauses/mutes audio. | Boot tests, offline test `TC-PLAT-003`. |
| `SYS-002` Input intent | Poll Input System, map keyboard/mouse/gamepad to intents, deadzones, debounce, device prompt glyph switching, input preset storage. | `IInputSource` intents; `DeviceSchemeChanged` | Device disconnect falls back to keyboard; no input if modal blocks; never throws. | Input harness `TC-INP-001..002`, `TC-PLAT-001`. |
| `SYS-003` Pulse-network simulation & chain resolver | Validate strike/release actions, compute integer pulses, process FIFO queue, resolve spheres/gates/living/resonances, trigger Backlash/snapshots, evaluate goals, produce state hash. | `IPulseSimulation.Apply(action)`, `GetStateHash()`; events `ChainResolved`, `Backlash`, `Solved` | Deterministic with no randomness; invalid actions return result code and no mutation; queue overflow is a content defect guarded by validator and runtime error modal. | EditMode rule/boundary/repeatability tests `TC-GP-002..013`, `VAL-SIM-*`. |
| `SYS-004` Node rule engine | Apply gate threshold/fragile/direction checks, living accumulation/stored motion, resonator capacity/release, optional Echo activation and outputs. | `INodeRules.ResolvePulse(nodeId, dir, momentum)`, `Release(nodeId)` | Direction mismatch/active node/insufficient charge handled as no-op with event reason; no exceptions for player input. | `TC-GP-004..008`, decision-table tests. |
| `SYS-005` Session & goal FSM | Modes (`Explore`, `StrikePost`, `PulseView`, `Paused`, `StoryBeat`, `Backlash`, `Solved`, `Choice`, `Epilogue`), tutorial gating, Backlash enable flag, autosave hand-off, chain presentation lock/skip. | `ISessionController` commands; `ModeChanged`, `BacklashTriggered`, `LevelSolved` | Invalid transition rejected with sanitized key; app kill mid-level returns to previous completed level; no mid-puzzle save. | PlayMode flow tests `TC-GP-001`, `TC-GP-009..013`, `TC-GP-018..020`. |
| `SYS-006` Content loader & validator | Load JSON/ScriptableObject by level ID, validate fields/enums/ranges/IDs/references/backlash flags/goals/canonical solution/Echo reachability, fail build on invalid content. | `IContentRepository.GetLevel(id)`, `ValidateAll()` → `ValidationReport` | Invalid level blocks development build; release skips invalid node with friendly error and logs defect. | `TC-LVL-001..005`, corrupted fixture suite. |
| `SYS-007` Solver & hint tool | Editor-only BFS over canonical actions (strikes directions/powers and releases), solvability/minimum actions, Echo reachability, three hint tiers, validation report export. | `ISolver.Solve(level)`, `Hint(level,state,tier)`, `Replay(solution)` | Not in player build; CI fails on unsolved/trivial/hint mismatch; hint panel shows "Hint unavailable" only if solver data missing (should never occur in release). | `TC-GP-016..017`, `TC-LVL-003..005`. |
| `SYS-008` Save & migration | Atomic save + backup + checksum, schema version, migrations, corruption recovery, save debounce, autosave triggers, Echo Archive persistence. | `ISaveService.SaveAsync(snapshot)`, `Load()`, `Recover()` | Write failure keeps previous save and shows Retry; corrupted main loads backup or fresh profile with notice; never deletes recoverable file. | `TC-SAVE-001..004`. |
| `SYS-009` UI stack, Power Ring & Pulse HUD | Screen/popup stack, back handling, focus navigation, 300 ms debounce, Power Ring selection/preview, node inspector, status chips, Echo Card, result overlays. | `IUiRouter.Show/Push/Pop`, `IHudPresenter.Bind(session)` | Missing asset shows labeled placeholder in dev and blocks release; modal traps focus; back always pops top; no stuck focus. | `TC-UI-001..007`, `TC-A11Y-*`. |
| `SYS-010` Camera, parallax & Pulse View | Side-view framing, four-layer parallax, Pulse View overlay zoom, reduced-motion static framing, presentation pause/freeze, no shake in reduced motion. | `ICameraPresenter.SetMode`, `EnterPulseView(targetId)`, `ExitPulseView()` | Missing layer falls back to solid colour and logs defect; camera never moves lane/post world markers. | `TC-UI-003`, `TC-A11Y-006`, visual review `TC-ART-001`. |
| `SYS-011` Audio & haptics | Map events to SFX/MUS/HAP, variant rotation/pitch, music layers/ducking/quiet dip, voice limit, mixer groups, focus-loss mute, sound-off safe. | `IAudioService.PlaySfx`, `SetMusicState`, `PlayHaptic` | Missing clip logs warning and continues silently; no gameplay depends on audio; haptics skipped when unsupported/off. | `TC-AUD-001..003`, `TC-ANM-001`. |
| `SYS-012` Story, Echo Archive & choice | Beat queue, seen/skipped state, two-line card display, restoration milestones, Echo Archive, Resonant tracking, ending eligibility (11/12 vs 12/12), choice commit, epilogue state. | `IStoryService.Trigger(beatId)`, `MarkSeen`, `RegisterEcho`, `CanChoose(ending)`, `CommitChoice` | Missing beat key falls back to key name in dev and blocks release; choice commit idempotent; save failure pauses before epilogue. | `TC-NAR-001..005`, `TC-GP-020`. |
| `SYS-013` Analytics consent wrapper | Consent default off, schema-checked snake_case events, 100-event offline queue, dedupe key, no-op adapter, withdrawal clears queue. | `IAnalytics.Track(eventId, payload)`, `SetConsent(bool)`, `Withdraw()`, `Flush()` | No events before consent; offline queue drops oldest at 100; disabled adapter means zero effect on gameplay. | `TC-ANL-001..003`. |
| `SYS-014` Settings & accessibility | Persist/apply music, SFX, haptics, text scale, reduced motion, colourblind patterns, high contrast, input preset, tutorial replay, consent. | `ISettingsService.Get/Set/Apply`, `SettingsChanged` | Values clamped/validated; failed save keeps in-memory values and warns; defaults restored safely. | `TC-UI-007`, `TC-A11Y-001..006`, `TC-LOC-001..002`. |
| `SYS-015` Localization | String table lookup, fallback to English, pseudo-locale for QA, TMP font asset switching, story key formatting. | `ILocalization.Get(key)`, `FormatNumber`, `SetLocale` | Missing key is a build-blocking validator error; runtime fallback logs sanitized key. | `TC-LOC-001..002`. |
| `SYS-016` Diagnostics & performance | Quality tier detection, frame-time/memory sampling, sanitized error log, performance HUD in dev builds, 30-minute soak hooks. | `IDiagnostics.SamplePerf`, `LogError(errorKey, context)` | No PII/full paths in logs; local log capped 1 MB and rotated; diagnostics disabled in release except sanitized error keys. | `TC-PERF-001..003`, `TC-REL-003`. |
| `SYS-017` Build & release pipeline | Compile, tests, content validation, asset validation, Windows x64 build, artifact naming, size check, debug strip scan, optional org pipeline wrapper. | CI scripts/CLI; `SYS-017` gates | Any gate failure blocks release; previous artifact retained for rollback; Windows lane uses documented fallback if org desktop provider lacks Windows (OQ-010). | `TC-REL-002..003`, `TC-AS-001`, `TC-REL-001`. |
| `SYS-018` Error handling & recovery | Map exceptions to sanitized error keys, show `SCR-SYSTEM-01` friendly modal, retry/continue offline, protect save, log without PII. | `IErrorReporter.Report(errorKey, safeContext)` | Never crashes to desktop on handled failure; never shows stack traces/raw paths; gameplay save untouched on recoverable error; chain queue overflow aborts action and restores snapshot. | Negative tests, `TC-SAVE-002`, `TC-UI-001`, `VAL-SIM-04`. |

## 3. Save, versioning and migration

### Save data (`save_v1.json`)

| Field | Type | Rule |
|---|---|---|
| `saveVersion` | int | `1` for launch; migrations run sequentially on load. |
| `profileCreatedAtUtc` | string ISO-8601 | Local timestamp only; no personal data; not used for game logic. |
| `completedLevelIds` | string[] | Unique `LVL-*` IDs; order irrelevant; unlock by chapter/index rule. |
| `resonantLevelIds` | string[] | Subset of completed levels with `optionalEchoCount > 0`, all optional Echo nodes active at Solved, and zero Backlashes in the attempt. |
| `tutorial` | object | `{completed: bool, skipped: bool}`; drives prompt suppression and replay. |
| `story` | object | `{seenBeats: string[], skippedBeats: string[], chapterReached: int 1..4, restorationMilestones: string[], echoArchive: string[], optionalEchoesFound: int 0..12, choiceAvailable: bool, endingChosen: "none"|"ENDING-01"|"ENDING-02"|"ENDING-03", epiloguesSeen: string[], postGameUnlocked: bool}`. |
| `settings` | object | `{musicVolume: int 0..100, sfxVolume: int 0..100, musicOn: bool, sfxOn: bool, hapticsOn: bool, textScale: "100"|"125"|"150", reducedMotion: bool, colourblindPatterns: bool, highContrast: bool, inputPreset: "keyboard"|"gamepad"}`. |
| `analyticsConsent` | bool | Default `false`; saved before any remote event. |
| `stats` | object | `{totalPlayMs: int, levelsSolved: int, backlashesTotal: int}`; informational only. |
| `lastSavedAtUtc` | string ISO-8601 | Local timestamp; no gameplay timer. |

- **Location:** `%USERPROFILE%\AppData\LocalLow\WaterWheelSite\NewtonCradle\save_v1.json` with same-folder backup `save_v1.bak.json` and temp `save_v1.tmp.json`; no cloud/account dependency at launch (ASM-020).
- **When saved:** after level `Solved` (before result overlay accepts Continue), story beat seen/skipped (debounced 500 ms), Echo activation (immediately, debounced), ending choice confirm, settings change (debounced 500 ms), tutorial flag change, and app pause/quit. Mid-puzzle state is not saved by design.
- **Atomic write:** serialize to JSON with canonical payload and outer `checksum` (SHA-256 of canonical payload) → write `.tmp` with `FileOptions.WriteThrough`, flush, validate by reading/checksum, copy current valid main to `.bak`, replace main with `.tmp` (`File.Replace` or delete+move fallback with backup intact). If any step fails, keep previous main and backup.
- **Corruption recovery:** load main, parse/verify; if invalid, parse/verify `.bak`; if backup valid, load it and show non-blocking `SCR-SYSTEM-01` notice "We restored your last good save"; copy corrupt file to `save_corrupt_<timestamp>.json` for diagnosis (no personal data). If both invalid, start fresh profile with notice and preserve both files; never silently delete.
- **Size/caps:** save ≤64 KB typical, hard cap 256 KB; `echoArchive` ≤12 unique IDs; arrays validated/no duplicates.
- **Migration chain:** `SaveMigrator` holds ordered migrations `1→2`, `2→3`; runs after backup, before validation. Example v1→v2: add `story.optionalEchoTotal: 12` and `story.choiceDismissedCount: 0`; v2→v3: convert `settings.textScale` from int to enum string `{100:"100",125:"125",150:"150"}`. Every migration ships with fixture tests (`TC-SAVE-003`).
- **Clock manipulation:** no daily rewards, streaks, timers or offline earnings exist, so clock changes only affect displayed `lastSavedAtUtc`; saves remain valid.
- **Offline/no-cloud:** all content and saves are local; reinstall restores nothing unless the player copies `save_v1.json`; platform cloud save is post-launch optional and not claimed.
- **Save tests:** kill mid-write, storage full/failure, corrupted main, corrupted backup, both corrupt, rapid saves, v1→v2→v3 migration, offline launch, app background during save.

## 4. Determinism and repeatability

Implementation follows `simulation.md`: pure integer event-queue resolver, stable data order, no Unity Rigidbody/physics for pulse outcomes, no random numbers in gameplay, snapshots and history in session memory. Presentation replays an immutable event log (120–260 ms per hop, 1.8 s cap) and never feeds back into Domain; its final visual state always equals `ChainResult.newState`. Tests run canonical solutions for all 24 levels **100 times across two Windows hardware classes and two process launches**, comparing event logs, final state hashes and pulse results (`TC-GP-003`, `VAL-SIM-05`); BFS minimum-solution checks run on all 24 in CI (`TC-LVL-004`).

## 5. Performance budgets

All values are `ASM` starting targets; target is **60 FPS with no sustained drop below 30 FPS**.

| Metric | Min-spec PC | Recommended PC | High/4K PC | Notes |
|---|---|---|---|---|
| Reference hardware (ASM) | Windows 10 22H2 x64, Intel Core i3-8100 / Ryzen 3 2200G, 8 GB RAM, Intel UHD 630 or 2 GB DX11 GPU, 1080p SSD | Windows 11 x64, i5-10400 / Ryzen 5 3600, 16 GB RAM, GTX 1650 4 GB, 1440p SSD | Windows 11 x64, i7-12700 / Ryzen 7 5800X, 32 GB RAM, RTX 3060 8 GB, 4K SSD | Verify equivalents at test start. |
| Target FPS / floor | 60 / never below 30 | 60 / 30 | 60 / 30 | Frame-time p95 ≤22 ms for 60 FPS target. |
| Draw calls | ≤180 gameplay, ≤260 modal-heavy | ≤250 / ≤340 | ≤320 / ≤420 | Atlases + sorting layers; measure with Frame Debugger. |
| Working memory | ≤4.0 GB | ≤6.0 GB | ≤8.0 GB | 30-minute soak stable within 5%. |
| Initial download / installed build | ≤1.5 GB download / ≤2.5 GB installed | same | same | Verify storefront limits at submission (`POL-001`). |
| Cold start to Main Menu | ≤8 s | ≤6 s | ≤5 s | Log first-run and warm-run separately. |
| Level load (Map → Intro → playable) | ≤2.0 s | ≤1.5 s | ≤1.0 s | Chapter bundle preload during Intro. |
| Restart / Try Again to playable | ≤1.0 s | ≤1.0 s | ≤1.0 s | Mandatory restart target from `mechanics.md`. |
| GC allocation in gameplay tick | 0 B/frame domain; ≤1 KB/frame UI | same | same | No per-frame allocations in hot paths; reuse lists/events. |
| Texture memory | ≤1.0 GB | ≤1.5 GB | ≤2.0 GB | One chapter's 4 background layers + atlases. |
| Audio memory | ≤128 MB SFX + ≤24 MB streaming music | same | same | Load chapter audio during Intro; unload previous. |
| 30-minute soak | No leaks; stable FPS/memory | same | same | Required before release; compare first vs last 5 minutes. |

Memory-warning handling: if OS reports low memory, unload far/foreground ambient overlays, reduce particle cap from 200 to 80 and pause offscreen audio. WebGL context loss is `N/A — not a target platform`.

## 6. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Windows PC (Steam) — v1.0 target | 64-bit standalone IL2CPP; installed ≤2.5 GB; zip/installer built by pipeline | 20–35 min sessions, 2.5–4 h total game | None; single-player offline; no ads, IAP, live ops, cloud save at launch | Keyboard + mouse; gamepad; focus reticle on gamepad; prompt glyphs switch automatically | N/A — no ads | Local save in AppData LocalLow; focus loss pauses/mutes; resolution 16:9–21:9 windowed/fullscreen; verify storefront policies `POL-001..005, POL-011`. |
| Windows 11 via backward compatibility | Same x64 build | Same | Same | Same | N/A | Verify on Windows 11 test machine; no separate package. |
| Post-launch (not v1.0) mobile/console/cloud | `N/A — out of v1.0 scope (ASM-002; DEC-006, OQ-010)` | — | — | — | — | Would require a new plan and modules. |

**Lifecycle rules:** window focus loss always enters Pause and mutes audio; focus gain does not auto-resume; fullscreen toggle uses Alt+Enter and Settings; resolution changes reflow UI per `screens-and-ui.md` §6; controller hot-plug switches prompts; all gameplay and saves work offline from first launch.

## 7. Build, CI, release and rollback

- **Versioning:** semantic `MAJOR.MINOR.PATCH` + build number in `Application.version`; artifact name `NewtonsCradle_win64_v<semver>_b<build>.zip`; source tag `v<semver>`; build manifest JSON with Unity patch, package versions, git SHA, test results and content hash.
- **Branches:** `main` protected; feature branches `feat/*`; release branches `release/<semver>`; fixes via PR with CI green and one review (small-team exception documented in Decision Log).
- **CI pipeline (order, fail-fast):**
  1. Checkout + LFS pull; verify Unity editor patch and package lock.
  2. Compile all assemblies (`-batchmode -quit`).
  3. EditMode tests (domain rules, solver, content validator, save migrations, analytics queue, asset/ID validator).
  4. PlayMode smoke tests (boot → menu → level 01-01 strike → solved → save → map; pause/back; Backlash/retry; settings; pulse presentation).
  5. Content validation: all 24 levels pass schema, solver/BFS min, hint match, canonical replay, Backlash rule, 12 optional Echoes reachable.
  6. Asset validation: every `AST`/`ANM`/`SFX`/`MUS`/`STORE` ID has asset/prompt, no missing references, no `TEMP-ASSET-*` in release config, no unlocalized strings.
  7. Windows x64 IL2CPP build (`BuildProfile_Win64`); size check ≤2.5 GB; debug strip scan.
  8. Smoke launch artifact: automated launch to Main Menu and log exit; manual smoke 12/12.
  9. Upload artifact + test report; tag/record build manifest.
- **Reuse:** `WaterWheelSite/unity-publishing-pipeline` reused for plan/audit/validate/compliance and release gating; configure Windows desktop premium lane during bootstrap (README proves Linux desktop and other targets, not Windows; OQ-010). Fallback: same CI steps with Unity batch build script; Decision Log entry.
- **Reproducible build steps:** record exact Unity patch, package-lock hash, `git rev-parse HEAD`, build profile, scripting defines (`RELEASE`, no `DEVELOPMENT_BUILD`), deterministic content hash; build from fresh clone on CI; compare content hash and file list; keep artifact 90 days.
- **Rollback:** keep previous release artifact/build number in store backend; if launch regression found, roll back and publish hotfix from branch; no live-ops content server exists. For a broken level data file, patch JSON and rebuild; save IDs are stable so progress is preserved.
- **Release checklist:** zero open P0/P1; accessibility/locales pass; ethics audit all PASS; policy register reviewed; store assets ready; build manifest signed; debug strip verified; smoke 12/12; performance and 30-minute soak pass.

## 8. Debug / cheat menu and release strip list

Development/QA builds only (`#if DEVELOPMENT_BUILD || UNITY_EDITOR` guarded; not referenced from release scenes):

| Cheat / debug action | Access | Purpose |
|---|---|---|
| Unlock all chapters/levels | F1 menu → Progress | Test later content quickly. |
| Complete/Resonant selected level | F1 → Progress | Test unlock/ending gates. |
| Set optional Echo Archive count 0..12 | F1 → Story | Test Living Cradle gate at 11/12 and 12/12. |
| Force ending choice / reset ending | F1 → Story | Test `ENDING-01..03` and epilogue. |
| Trigger story beat by ID | F1 → Story | Validate text/layout. |
| Set resonator charge 0..12 | F1 → Gameplay | Test charge/release states. |
| Force Backlash at selected fragile node | F1 → Gameplay | Test `SCR-BACKLASH-01` and Steady Hand. |
| Show solver solution / next hint step | F1 → Gameplay | Compare hint tier 3 and solver. |
| Toggle Pulse View debug overlay (all thresholds/pulses) | F1 → Gameplay | Faster content QA. |
| Teleport Nomi to selected post/lever | F1 → Gameplay | Faster content QA. |
| Show FPS/frame-time/memory/perf overlay | F2 | Performance pass. |
| Delete/reset save (with confirm) | F1 → Save | Fresh-profile tests. |
| Skip tutorial flag | F1 → Progress | Tutorial skip/replay tests. |

**Strip list and proof:** release build removes debug assembly and F1/F2 handlers via asmdef `includePlatforms`/define constraints; `SYS-017` runs a release artifact scan (strings/metadata/menu presence) and `TC-REL-003` verifies no debug menu opens and no debug commands exist. Debug menu is never enabled by a settings key, save flag or downloadable config in release.

## 9. Coding standards and hygiene

- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor,Tests}`, `Assets/Prefabs/{UI,Gameplay,VFX}`, `Assets/Scenes`, `Assets/Art/{UI,Characters,Creatures,Objects,Backgrounds,Restoration,VFX,Store}`, `Assets/Audio/{Music,SFX,UI,Resonators,Characters,World}`, `Assets/Data/{Levels,Story,Localization,Config}`, `Assets/Resources/` boot-only, `Assets/Addressables/` chapter groups, `ArtSource/` working files, `tools/` repo scripts, `.docs/gameplan/` this package.
- **Naming:** C# `PascalCase` types/methods, `_camelCase` private fields, `I` prefix interfaces; ScriptableObject assets `SO_<Type>_<Name>`; scenes `SN_<Name>`; prefabs `PF_<Name>`; no magic numbers in MonoBehaviours — constants from `PulseTuning` ScriptableObject mirroring `simulation.md` (`PARAM-01..12`); content IDs as strings.
- **Style:** file-scoped namespaces, nullable reference types enabled in Domain/Application, explicit access modifiers, no `async void` except Unity event handlers with guarded try/catch, no LINQ in resolver hot path, no per-frame allocations, no `Camera.main` lookups in update, no `FindObjectOfType` in release paths.
- **Error handling:** domain returns result codes, never throws for player input; infrastructure wraps I/O with typed results; presentation shows friendly error keys; exceptions sanitized in logs with event key + build version only, no file paths, usernames, tokens or personal data.
- **Logging:** `LogLevel` Info/Warn/Error; release builds log only warnings/errors to rotating local file ≤1 MB; no PII; analytics separate and consent-gated.
- **Git:** commit messages describe player-facing reason; PR checklist includes tests, content validation, asset IDs, accessibility impact and Decision Log update if a rule/number changes; large binaries through Git LFS; no secrets, keystores or store credentials in repo.
- **Architecture decisions:** any change to pulse constants, node rule, save schema, control map, content schema or platform baseline requires a `DEC` entry and re-run of affected tests/docs.

## 10. Technical acceptance criteria

- [x] Unity version policy, render pipeline, packages, scripting backend, data format, localization, testing and build steps recorded; actual patch/package versions pinned at bootstrap, not fabricated.
- [x] Every key system has responsibility, interface/events, failure/offline behaviour and test hook (`SYS-001..SYS-018`).
- [x] Analytics, save, settings and diagnostics sit behind interfaces and work offline; core gameplay never depends on optional services.
- [x] Save is atomic with backup/checksum, version and migration chain; clock manipulation has no gameplay effect because no timed systems exist.
- [x] Determinism approach is explicit (pure integer event-queue resolver, 100-run tests, BFS solver on all 24 levels, no physics-engine outcomes).
- [x] Performance budgets cover 60 FPS target / 30 FPS floor, memory, load, build size and 30-minute soak; all labelled `ASM` until measured.
- [x] Platform adaptation covers Windows 10/11 and notes all post-launch platforms out of scope; policy entries `POL-001..POL-012` exist.
- [x] Debug/cheat menu listed and proved stripped by CI scan and `TC-REL-003`.
- [x] Reproducible CI, build manifest, rollback and org pipeline reuse/fallback documented (OQ-010).
- [x] Multiplayer/network is not requested and is not designed; no networking subsystem exists.
