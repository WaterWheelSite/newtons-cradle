# Accessibility and Localization — Measurable Rules

Owner of measurable accessibility and localization requirements for **Newton's Cradle: The Last Echo**. WCAG 2.2 AA is the UI/web benchmark; Windows desktop accessibility guidance and platform conventions apply where relevant. UI layout follows this file; audio/animation substitutes are in `animation-audio.md`; ethics rule 13 in `references/ethics.md` requires accessibility as part of the audit (`EQ-19`).

## 1. Accessibility requirements and measurements

| Area | Requirement | Measurement / acceptance |
|---|---|---|
| Colour and contrast | Normal text **≥4.5:1**; large text (≥28 px bold / ≥36 px regular) and essential UI/gameplay indicators **≥3:1**; colour never the only signal. | Contrast audit on every token pair below passes; in-engine sampler confirms rendered UI at 100% and 150% text. |
| Colourblind modes | Colourblind-safe pattern/icon backup for every colour-coded gameplay element; `Colourblind Patterns` toggle strengthens patterns and outlines. | Review in protanopia, deuteranopia and tritanopia simulation: all sphere mass, gate, resonator, living, fragile, Echo, active and goal states distinguishable by icon + pattern + text; no gameplay state relies on hue alone. |
| Sound-off play | Whole game (tutorial, 24 puzzles, story, choice, epilogues, settings) completable with audio muted. | Full sound-off playthrough `TC-A11Y-003`; every critical audio cue has a visual/text/icon substitute in `animation-audio.md`; no puzzle solution depends on sound. |
| Reduced motion | `Reduced Motion` toggle removes screen shake, camera zoom/bounce, slow-motion, parallax/ambient drift, particles, button bounce/translate, card rise and environment sweeps; replaces with instant swaps or 80–120 ms cross-fades plus colour, outline, icon, text and sound. | Compare every `ANM-*` row with mode on; no disallowed motion; complete a level and restoration in reduced motion (`TC-A11Y-006`). |
| Text size | `Text Scale` setting at **100% / 125% / 150%** of body size (24 px → 30 px → 36 px at 1080p); UI reflows without clipping or losing actions. | Layout test at all three scales on 6-resolution matrix; no clipped labels/hidden buttons/overlap (`TC-A11Y-002`). |
| Screen reader and semantics | Every interactive element has label, role and state; focus changes and pulse/charge/goal changes are announced. | Windows OS speech bridge (platform text-to-speech behind an interface) reads focused labels/live announcements; on-screen high-contrast narrator readout mirrors announcements; pass on menu, gameplay, settings and consent (`TC-A11Y-005`; bridge validation OQ-011). |
| Keyboard and navigation | Complete game and all menus/overlays playable keyboard-only and gamepad-only; visible focus; logical tab order; no focus trap; focus restored when popups close. | Full menu, tutorial, a level, settings, consent and choice completed with each device (`TC-A11Y-005`, `TC-PLAT-001`). |
| Touch targets and pointing | Minimum **48×48 px** interactive target at 1920×1080 for mouse/gamepad focus, ≥16 px gap; no action requires pixel-precise dragging (all nodes/posts have keyboard/gamepad selection and Power Ring wedges are 72 px). | Measure every interactive bound; gamepad/keyboard-only pass. Touch/phone one-hand play is `N/A — no touch/mobile launch platform (ASM-002)`. |
| Haptics toggle | Independent `Haptics` toggle, default **Off**; haptics never sole feedback. | Toggle test: haptics on/off changes only haptic output; visual/audio feedback unchanged. |
| High contrast | `High Contrast Outlines` adds 6 px `#F3EAD8` silhouette outline with 2 px `#121A27` outer ring to gameplay objects, characters, creatures, lanes, nodes and interactive UI, and raises dim UI text to `#F3EAD8`. | Visual check in bright and low-light rooms; all gameplay objects readable in high contrast; no essential information lost. |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; glow confined to affected element; no strobing. | Frame-by-frame review of all `ANM-VFX-*`, `ANM-UI-015-solved-in`, world restorations and screen transitions; luminance pulses ≤2 per event; `TC-A11Y-006`. |
| Captions and text alternatives | All story/dialogue is on-screen text; every meaningful non-story audio cue has a visual/text/icon equivalent; no meaning carried only by sound. | Story beats are captions themselves; SFX table lists a sound-off substitute for every base SFX; audio cue review pass. |
| Accessible tutorial | Tutorial uses short prompts, one idea at a time, no timer, skippable/replayable, verified in standard, sound-off, reduced-motion, 150% text and keyboard/gamepad modes. | `TC-GP-014`, `TC-GP-015`, `TC-A11Y-004`; prompts have visual/icons and text, never audio-only. |
| Pause and exit | Player can pause or leave at any time without losing major progress; focus loss auto-pauses; leaving mid-puzzle confirms and preserves Echo Archive/story. | `TC-UI-002`, `TC-GP-018`; pause/popup focus tests; no forced timer. |
| Control remapping | Keyboard and gamepad share intent layer; input preset selection available; full remapping pending OQ-009. | At minimum both devices work without remapping; if OQ-009 resolves to full remap, add UI and test before UI lock. |
| Motion comfort / camera | Pulse View zoom overlay ≤300 ms; no head-bob, no FOV motion, no rotational camera; reduced motion disables zoom/parallax. | Visual review and `TC-A11Y-006`. |

## 2. Verified colour tokens and contrast

Tokens are owned by `screens-and-ui.md` §4. Ratios computed with WCAG relative-luminance formula on 2026-12-24; final in-engine sampler re-verifies rendered text at 100% and 150%.

| Foreground token (hex) | Background token (hex) | Ratio | Required | Result |
|---|---|---|---|---|
| `COL-TEXT` `#F3EAD8` | `COL-SURFACE` `#223247` | **10.88:1** | ≥4.5 normal text | PASS |
| `COL-TEXT-2` `#C9D2DA` | `COL-SURFACE` `#223247` | **8.49:1** | ≥4.5 normal text | PASS |
| `COL-TEXT-3` `#A6B4C2` | `COL-SURFACE` `#223247` | **6.15:1** | ≥4.5 normal text | PASS |
| `COL-TEXT` `#F3EAD8` | `COL-SURFACE-HI` `#2E455C` | **8.28:1** | ≥4.5 normal text | PASS |
| `COL-TEXT` `#F3EAD8` | `COL-BG-DEEP` `#121A27` | **14.61:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-COPPER` `#C97B4A` (primary button label) | **5.33:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-AMBER` `#F2B65A` | **9.66:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-JADE` `#4F9D9A` (secondary button label) | **5.51:1** | ≥4.5 normal text | PASS |
| `#FFFFFF` | pressed jade `#3D7F7C` | **4.64:1** | ≥4.5 normal text | PASS |
| `COL-CREAM` `#F3EAD8` | `COL-SURFACE` `#223247` | **10.88:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-CREAM` `#F3EAD8` (Echo Card text) | **14.61:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-SUCCESS` `#6FCB8F` | **8.83:1** | ≥3 essential UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-WARNING` `#E7B65C` | **9.35:1** | ≥3 essential UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-DANGER` `#D46A5E` | **5.01:1** | ≥4.5 normal text / ≥3 essential UI | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-FOCUS` `#8EC5FF` | **9.63:1** | ≥3 non-text UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-SELECTED` `#FFD36A` | **12.29:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-LIGHT` `#8FD3E8` | **10.52:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-MEDIUM` `#F2B65A` | **9.66:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-HEAVY` `#B56B8A` | **4.52:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-RESONANCE` `#6FC2BD` | **8.42:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-LIVING` `#F0A58F` | **8.72:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-FRAGILE` `#D46A5E` | **5.01:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-ECHO` `#FFD36A` | **12.29:1** | ≥4.5 text | PASS |
| `COL-BG-DEEP` `#121A27` | `COL-DISABLED` `#667586` | **3.70:1** | non-essential disabled, paired with lock/text | PASS with non-colour cues |

Colourblind pattern backup table (also in `screens-and-ui.md` §4):

| Gameplay meaning | Colour token | Pattern / band | Icon / shape | Text label |
|---|---|---|---|---|
| Light sphere (mass 1) | `#8FD3E8` sky | Single band / single ring | `AST-UI-030` | "Light · m1" |
| Medium sphere (mass 2) | `#F2B65A` amber | Two bands / double ring | `AST-UI-031` | "Medium · m2" |
| Heavy sphere (mass 3) | `#B56B8A` plum | Three bands / triple ring | `AST-UI-032` | "Heavy · m3" |
| Resonator | `#6FC2BD` jade | Concentric rings | `AST-UI-033` | "Charge n/cap" |
| Living mechanism | `#F0A58F` coral | Scalloped edge | `AST-UI-034` | "Stored n/threshold" |
| Fragile seal | `#D46A5E` rust | Zigzag band + crack | `AST-UI-036` | "Fragile ≤ n" |
| Optional Echo | `#FFD36A` gold | Dashed halo | `AST-UI-035` | "Optional Echo" |
| Active / goal met | `#6FCB8F` green | Solid outline + check | `AST-UI-029` | "Active" / "Goal met" |
| Locked | neutral copper | Closed lock | `AST-UI-028` | "Locked — solve LVL-xx-xx" |

## 3. Keyboard, gamepad, focus and pointer rules

- **Default focus:** when a screen opens, focus lands on primary safe action (`Continue`/`Start`/`Resume`) or first node on the map; when a popup opens, focus is trapped inside and returns to invoking control when closed.
- **Focus order:** top-to-bottom, left-to-right within screen; modals precede parent; no hidden/offscreen controls receive focus. Focus ring: 4 px `#8EC5FF` outer + 2 px `#F3EAD8` inner, plus 2 px lift/outline change (not colour-only).
- **Keyboard gameplay:** arrows/WASD move/select; `E` interacts; Power Ring select with `1/2/3` or arrows + `Space`; `Tab` toggles Pulse View; `I` inspects; `Z` undo; hold `X` 0.5 s reset; `H` hint; `Esc` pause/back.
- **Gamepad:** left stick/D-pad move/select; South interact/confirm; East cancel/back; North Pulse View; shoulders switch power option in Ring; Start pause; View undo; D-pad Up hint.
- **Back/escape:** closes top popup first, then parent; gameplay Back opens Pause and never discards progress; `SCR-SYSTEM-01` maps Back to safe default (`Stay`/Cancel) except Save Recovery where Continue is only action.
- **Debounce:** navigation/confirm controls 300 ms; placement/strike confirm 300 ms; hold-to-reset 0.5 s with radial ring; undo repeat after 400 ms.
- **Pointer precision:** all nodes/posts/wedges are large targets (≥48 px); no pixel-perfect dragging; Power Ring click/selection is discrete 1/2/3; keyboard/gamepad equivalents for every action (`CTRL-01..CTRL-12`).
- **Screen-reader bridge:** `IAnnouncementService` sends label/role/state and live state changes to Windows OS speech bridge and mirrors them in an on-screen `Narrator readout` overlay; pulse results are announced as concise sentences at most once per 0.5 s. Bridge choice is OQ-011; on-screen readout + full text UI always available.

## 4. Reduced motion and photosensitivity

- **Reduced Motion removes:** screen shake; Pulse View zoom; slow-motion on Solved; parallax/ambient drift; drifting motes/petals/sparks; card rise/lift/scale; button hover/press translation/spring bounce; world restoration sweeps; modal scale; focus ring pulse; tutorial hand bounce; loading spinner rotation (static gear + text); pulse ribbon travel (replaced with 160 ms node highlight sequence or immediate state swap + text log).
- **Reduced Motion keeps/replaces with:** instant state swap or 80–120 ms cross-fade; static outlines/pattern/icon/text changes; numeric values final; audio cues unchanged; static before/after art swap + caption for restorations; static badge for rewards.
- **Photosensitivity:** all reward VFX are element-local (not full-screen); at most 2 luminance pulses per event; events spaced per `reward-map.md`; no strobing; no full-screen white flash; world restoration glow is slow 3–6 s gradient. Frame-by-frame review of every `ANM-VFX-*`, `ANM-UI-015-solved-in`, `ANM-WORLD-*`, `ANM-UI-016-backlash-in` required before release (`TC-A11Y-006`).
- **Motion comfort:** Pulse View zoom 6% max, 300 ms; no rotational/FOV motion, no head-bob, no motion-only cues.

## 5. Captions and audio accessibility

- **Story captions:** every `STB-*` beat is text; characters use wordless vocalisations so no meaning is locked in speech. Text shown at 100/125/150% with speaker names.
- **Critical audio cues and visual substitutes:** SFX table in `animation-audio.md` lists a substitute for every base SFX; key examples: relay pass → pulse ribbon + node chip update; gate active → open gate + check; Backlash creak → modal text + cracked-bell icon + rust accent; resonator charge → number + jar glow; living wake → creature animation + "Awake"; restoration → art swap + caption.
- **Non-speech captions:** HUD/toast system announces state changes as text ("Charge 4/6", "Tik is awake", "G1 opened", "Fragile limit 6", "Progress saved") and can be exposed to screen readers via narrator readout.
- **Sound-off completeness:** all puzzles including fragile levels and finale solvable without audio; final verification `TC-A11Y-003` in build.

## 6. Settings and accessibility controls

`SCR-SETTINGS-01` exposes, with immediate apply and persistence: Music toggle + volume 0–100%; SFX toggle + volume 0–100%; Haptics toggle (default Off); Text Scale 100/125/150%; Reduced Motion; Colourblind Patterns; High Contrast Outlines; Input Preset (Keyboard/Mouse or Gamepad prompts); Replay Tutorial; Consent; Reset to Defaults. All labels readable by screen reader and have non-colour state text ("On"/"Off"). Settings survive restart and are not reset by story/level progress.

## 7. Localization

- **Launch languages:** **English (en)** only at v1.0 (ASM-008; DEC-010). String system is localization-ready; no other language is claimed or shipped. Future language requires locale, font coverage, qualified translation, in-context QA and store metadata.
- **String keys:** every player-facing string is in a keyed table (`ui.*`, `screen.*`, `level.<ID>.title`, `story.STB-xxx.line1/line2`, `epilogue.EPI-xxx.*`, `choice.*`, `hint.*`, `error.*`); no text baked into images except `AST-LOGO-001` wordmark and `AST-UI-040` glyph symbols. Build scan `TC-LOC-001` fails on hard-coded English in scenes/prefabs.
- **Fonts:** `AST-FONT-001` Space Grotesk (display; SIL OFL 1.1, proof pending in licence register) and `AST-FONT-002` Atkinson Hyperlegible (body; SIL OFL 1.1, proof pending). Fallbacks: Segoe UI/Arial/sans. Latin Extended coverage required for English punctuation and names (Vesper, Resonance, Tribute); missing glyph check passes on all English source strings.
- **Text expansion/wrapping:** allow **35%** expansion for body/button/story strings; pseudo-locale wraps strings in `[!! ... !!]` plus 35% filler. Story panel wraps up to 3 visual rows at 150% without adding a third narrative line; buttons grow vertically; no clipping.
- **Number/date/formatting:** pulses/thresholds/charges use ASCII integers with labels (`P=6`, `th 4`, `frag 6`, `charge 4/6`); dates in credits/save metadata use locale formatting; no currency; Echo counts use `n/12` invariant form.
- **RTL:** `N/A — Arabic/Hebrew are not launch languages`; layouts use logical anchors, but RTL mirroring/fonts require a new plan before adding an RTL locale.
- **Workflow:** author English keys → automated key/unused-key scan → pseudo-localization → translation (future) → in-context screenshot QA at 100% and 150% → store metadata localization if a locale ships. Content check ensures age-appropriate language.

## 8. Accessibility and localization test plan and acceptance criteria

| Test ID | Scope | Expected result |
|---|---|---|
| `TC-A11Y-001` | Contrast audit of rendered UI/gameplay indicators | All pairs in §2 meet thresholds; no text below 4.5:1; essential indicators ≥3:1. |
| `TC-A11Y-002` | Layout at Text Scale 100/125/150% × 6-resolution matrix | No clipped text, hidden actions or overlap; story card wraps cleanly; Power Ring fits. |
| `TC-A11Y-003` | Full sound-off playthrough (all 24 levels, tutorial, story, choice) | Every level solvable and story/choice completable muted; all critical cues have visual/text substitutes. |
| `TC-A11Y-004` | Tutorial in sound-off, reduced motion, 150% text, keyboard-only, gamepad-only | All prompts readable, skippable/replayable, no audio-only/precision-only step. |
| `TC-A11Y-005` | Keyboard-only + gamepad-only full flow; screen-reader labels/announcements | All screens/actions reachable; focus visible/restored; labels/roles/states announced; no focus trap. |
| `TC-A11Y-006` | Reduced-motion and photosensitivity review of all animations/VFX | Disallowed motion removed/replaced; ≤3 flashes/s; no full-screen white flash; mode complete playthrough. |
| `TC-LOC-001` | Build scan for hard-coded strings and missing keys | Zero unlocalized player-facing strings; zero missing keys; all keys resolve. |
| `TC-LOC-002` | Pseudo-localization 35% expansion, glyph coverage, 150% text, font fallback | No clipping/overflow; English/pseudo glyphs present; fallbacks render if primary missing. |

- [x] Every accessibility item has a measurable acceptance criterion and linked test.
- [x] Sound-off, reduced-motion, keyboard-only and gamepad-only flows are in the test plan.
- [x] Colourblind modes, high contrast, photosensitivity limits, contrast ratios and focus rules specified.
- [x] Launch language (English), fonts, 35% expansion, string-key workflow, number rules and RTL N/A specified.
- [x] No text baked into images except approved logo/glyphs; all other text uses keys.
- [x] Settings contain independent sound, music, haptics, reduced-motion, text-scale, patterns, high-contrast and input-preset controls.
- [x] Touch targets 48×48 px at 1080p; touch/mobile platform explicitly N/A.
- [x] Screen-reader bridge flagged in OQ-011; build tests `HOLD` pending execution.
