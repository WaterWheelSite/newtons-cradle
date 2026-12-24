# UI, Screens and Design System — Newton's Cradle: The Last Echo

Owner of screen map, navigation, screen specifications, UI tokens, typography, layout, components and UI asset inventory. 2.5D look rules and depth-token definitions live in `art-assets.md` §3; this file applies them to UI. Motion IDs live in `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`; feedback colour steps live in `reward-map.md`.

## 1. Screen map and flow

`SCR-GAME-01` contains three visual modes: **Explore**, **Strike Post (Power Ring)** and **Pulse View**. `SCR-LEVEL-INTRO-01`, `SCR-HINT-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-BACKLASH-01`, `SCR-SOLVED-01` and `SCR-SYSTEM-01` are overlays/popups layered above the current screen. There are no shop, ad, purchase, daily-reward, notification, parent-gate, rate-prompt or language-selector screens because the product is a premium offline PC game with one launch language (DEC-006, DEC-010).

| Screen ID | Purpose | Parent / entry | Back / close behaviour | REQ IDs |
|---|---|---|---|---|
| `SCR-SPLASH-01` | Boot, load settings/save metadata, studio/game mark, skippable fade to menu. | App launch | Back ignored during boot; any key skips after 0.8 s. | REQ-015, REQ-024 |
| `SCR-MENU-01` | Title + Continue / New Game / Chapter Select / Echo Theatre / Settings / Consent / Credits / Quit. | Splash or return from game | Back opens Quit confirm; Esc closes top popup first. | REQ-015, REQ-031 |
| `SCR-CONSENT-01` | Optional analytics explanation; Accept and Decline equal; reopen from Settings. | First launch after splash or Settings | Decline/Back returns to caller with analytics off; play unchanged. | REQ-019, REQ-018 |
| `SCR-MAP-01` | Chapter map with 4 chapters and 24 level nodes; shows next level, Resonant marks, Echo Archive n/12 and restoration state. | Continue/New Game/Chapter Select, Solved, Pause leave | Back → Main Menu; locked nodes show unlock condition; no purchase entry. | REQ-009, REQ-015, REQ-031 |
| `SCR-LEVEL-INTRO-01` | Pre-level goal card: title, tier/type, goal summary, optional Echo count, Backlash/Relax status. | Map node selected | Start/Continue enters `SCR-GAME-01`; Back returns to Map with no state loss. | REQ-006, REQ-015 |
| `SCR-GAME-01` | Explore, Strike Post Power Ring and Pulse View; Nomi, diorama, posts, levers, nodes, HUD, previews, Hint/Pause. | Level start or resume in-session | Back/Pause → `SCR-PAUSE-01`; Back closes Power Ring/Pulse View first; never instant quit. | REQ-001..REQ-008, REQ-015, REQ-029 |
| `SCR-STORY-01` | Skimmable two-line story beat with speakers and optional portrait/vignette change. | Level script, Map, Echo Theatre replay | Advance completes beat; Skip marks seen; Back closes only in replay mode. | REQ-011, REQ-031 |
| `SCR-PAUSE-01` | Pause menu: Resume, Restart, Settings, Story Log, Hint, Leave to Map, Quit to Desktop. | Pause input in gameplay | Resume → prior state; Leave/Quit confirm if dirty; Back resumes. | REQ-015, REQ-031 |
| `SCR-HINT-01` | Free three-tier hint panel from solver; shows tier, hint text, highlighted target, Close. | HUD Hint, Pause | Back/Close returns to gameplay; no state change. | REQ-007, REQ-015 |
| `SCR-BACKLASH-01` | Lossless Backlash overlay: explains node/pulse/limit; Try Again, Undo Last Action, Reset Level. | Automatic when fragile limit exceeded | Back = Try Again; no ad or purchase prompt. | REQ-005, REQ-015 |
| `SCR-SOLVED-01` | Level complete afterglow: Solved badge, optional Resonant badge, Backlashes, optional Echoes, story snippet, Continue. | Goals met after non-Backlash chain | Back/Continue proceeds to beat/next level/Map/Choice; one accept per 300 ms. | REQ-004, REQ-008, REQ-029 |
| `SCR-SETTINGS-01` | Audio, haptics, text scale, reduced motion, colourblind patterns, high contrast, input preset, tutorial replay, consent, restore defaults. | Menu or Pause | Back saves/applies and returns; no purchase/account screens. | REQ-016, REQ-019, REQ-030 |
| `SCR-ECHO-ARCHIVE-01` | Echo Archive (Echoes n/12), Story Log (28 beats), Echo Theatre (viewed epilogues). | Menu, Pause Story Log, Solved Echo link | Back returns to caller; replay opens `SCR-STORY-01` and returns to archive. | REQ-011, REQ-029, REQ-031 |
| `SCR-CHOICE-01` | Final choice with three dignified ending cards; The Living Cradle locked with exact missing Echo count until 12/12. | After `LVL-04-06` Solved + `STB-028` | Cancel/Back returns to `SCR-MAP-01` before Confirm; Confirm requires second press and saves. | REQ-012, REQ-015 |
| `SCR-EPILOGUE-01` | Chosen ending's two-line epilogue card + final illustration; Continue to Credits or Menu. | Confirming `SCR-CHOICE-01` | Advance closes; Back after reveal returns to credits/menu; epilogue saved as seen. | REQ-012, REQ-031 |
| `SCR-CREDITS-01` | Scrollable credits and licence attributions; return to caller. | Epilogue or Main Menu | Back scrolls to end or closes to caller; no external links auto-launched. | REQ-015, REQ-028 |
| `SCR-SYSTEM-01` | Generic modal for Confirm Leave/Quit, Reset Defaults, save-recovery notice, offline notice and friendly error; never exposes raw error codes. | Any destructive/unsaved action or system notice | Confirm/Cancel explicit; Back = Cancel/safe option; Save Recovery only Continue. | REQ-014, REQ-015 |

### Flow diagram

```mermaid
flowchart TD
  SPL[SCR-SPLASH-01] --> MENU[SCR-MENU-01]
  MENU --> CONS[SCR-CONSENT-01]
  CONS --> MENU
  MENU --> MAP[SCR-MAP-01]
  MENU --> ARCH[SCR-ECHO-ARCHIVE-01]
  MENU --> SET[SCR-SETTINGS-01]
  MENU --> CRED[SCR-CREDITS-01]
  MAP --> INTRO[SCR-LEVEL-INTRO-01] --> GAME[SCR-GAME-01]
  GAME --> STORY[SCR-STORY-01]
  GAME --> PAUSE[SCR-PAUSE-01] --> SET
  PAUSE --> ARCH
  PAUSE -->|Leave| MAP
  GAME --> HINT[SCR-HINT-01]
  GAME --> BACK[SCR-BACKLASH-01] --> GAME
  GAME --> SOLVED[SCR-SOLVED-01] --> STORY
  STORY --> MAP
  SOLVED -->|finale| CHOICE[SCR-CHOICE-01]
  CHOICE --> EPI[SCR-EPILOGUE-01] --> CRED
  CHOICE -->|cancel to find Echoes| MAP
  ARCH --> STORY
  GAME & PAUSE & MENU --> SYS[SCR-SYSTEM-01]
```

- **Focus loss (Windows):** gameplay automatically enters `SCR-PAUSE-01`; domain state is already settled for the last action; audio ducks/mutes; focus gain returns to Pause.
- **Resize/fullscreen:** layout recalculates within 16:9 to 21:9; popups remain inside the 64 px safe area.
- **Quit:** `Quit to Desktop` from Menu/Pause opens `SCR-SYSTEM-01`; if puzzle dirty, copy: "Leave this puzzle? Its mechanisms reset; memories and Echoes you discovered stay in your Archive." Buttons `Stay` (default focus) and `Leave`.
- **No deep links, notifications, ads, IAP or parent-gate paths exist.**

## 2. Screen specifications

### `SCR-SPLASH-01` — Splash and boot

| Field | Content |
|---|---|
| Screen ID | `SCR-SPLASH-01` |
| Purpose | Boot, load settings/save metadata, display studio/game mark, skippable fade to menu. |
| Requirement IDs | REQ-015, REQ-024 |
| Preconditions | App launch. |
| Layout | Full-screen 2.5D frozen workshop sky with centered `AST-LOGO-001` (520×180 px) above a 4 px progress bar; bottom-centre caption "Waking the workshop…". |
| Elements | `AST-LOGO-001`, progress bar `AST-UI-009`, spinner `ANM-UI-012-loading-spinner`. |
| States | Loading, ready, error (falls through to `SCR-SYSTEM-01` with Retry/Continue offline). |
| Actions | Any key/click after 0.8 s skips fade; auto-transition when ready or at 2.5 s max. |
| Animations in/out | `ANM-UI-012-title-logo-in` (400 ms), `ANM-UI-012-screen-fade-in`, `ANM-UI-012-screen-fade-out` (220 ms). |
| Sounds | `MUS-013` logo sting (1.2 s), `SFX-UI-013`. |
| Back behaviour | Ignored; boot cannot be cancelled to a broken state. |
| Edge cases | Missing save → new profile; corrupted save → backup recovery notice; no network needed. |
| Accessibility | Logo has screen-reader text "Newton's Cradle: The Last Echo"; loading caption announced; reduced motion static fade, no logo scale. |
| Analytics | `ANL-001 app_open` only when consent already true or just granted. |

### `SCR-MENU-01` — Main menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Entry hub; Continue primary; no store or purchase entry. |
| Requirement IDs | REQ-015, REQ-018, REQ-031 |
| Preconditions | Splash complete. |
| Layout | 1920×1080: left 42% has `AST-LOGO-001` and chapter progress line "Chapter 1 · 0/6 awake"; right 58% vertical button stack (max 420 px, 24 px gaps) inside safe area; footer version + "Premium Edition · Offline". Background is `AST-BG-C1-FAR` + `AST-BG-C1-MID` with slow parallax. |
| Elements | Continue/New Game (primary), Chapter Select, Echo Theatre, Settings, Consent, Credits, Quit; `AST-UI-001/002` and `AST-UI-020..026` icons. |
| States | First run (New Game primary); returning (Continue primary with chapter/level); save-recovery notice; button default/hover/focus/pressed/disabled. |
| Actions | Continue → `SCR-MAP-01`; New Game → confirm if save exists then `STB-001` + Map; Chapter Select → Map; Echo Theatre → `SCR-ECHO-ARCHIVE-01` Story/Echoes tab; Settings → `SCR-SETTINGS-01`; Consent → `SCR-CONSENT-01`; Credits → `SCR-CREDITS-01`; Quit → `SCR-SYSTEM-01`. `SFX-UI-001/002`, `ANL-020`. |
| Animations in/out | `ANM-UI-012-screen-fade-in` 300 ms, `ANM-UI-001-*`, `ANM-UI-002-*`, `ANM-BG-C1-FAR-LOOP`; out fade 220 ms. |
| Sounds | `MUS-001` menu theme loop; `SFX-UI-001` confirm, `SFX-UI-002` back. |
| Back behaviour | Esc opens Quit confirm; if popup open, closes popup first. |
| Edge cases | Rapid Enter debounced 300 ms; no save → Continue disabled with tooltip "No journey yet"; corrupt save → Continue uses backup with non-blocking toast. |
| Accessibility | Focus starts on Continue/New Game; 4 px focus ring + 2 px inner cream ring; full keyboard/gamepad; screen-reader labels; 150% text grows buttons vertically. |
| Analytics | `ANL-002 session_start`; `ANL-020 setting_changed` only on changes. |

### `SCR-CONSENT-01` — Optional analytics consent

| Field | Content |
|---|---|
| Screen ID | `SCR-CONSENT-01` |
| Purpose | Explain optional anonymous analytics; Accept and Decline equally prominent; play continues either way. |
| Requirement IDs | REQ-018, REQ-019 |
| Preconditions | First launch after splash, or opened from Menu/Settings. |
| Layout | Centered modal 920×620 px, `AST-UI-005` modal frame (L3), title "Help us tune the cadence?", body 3 short paragraphs (what: level timing, strikes, backlashes, hints, settings changes; why: improve fairness; never: no personal data, no ads, no cross-app tracking), two equal buttons bottom. |
| Elements | `AST-UI-001` Accept (equal weight), `AST-UI-002` Decline (equal weight), text keys `consent.title/body1/body2/body3`, `AST-UI-043` privacy icon. |
| States | Default (neither preselected), granted, declined, reopened showing current state. |
| Actions | Accept sets `analyticsConsent=true`, saves, queues `ANL-004 consent_changed {granted:true}` and closes; Decline sets false, saves, closes with no remote event; Back/Close = Decline. `SFX-UI-016`. |
| Animations in/out | `ANM-UI-009-popup-in` 220 ms / `-popup-out` 160 ms; reduced motion cross-fade. |
| Sounds | `SFX-UI-016` soft two-note neutral confirmation; `MUS-001` ducked −6 dB. |
| Back behaviour | Esc/Decline returns to caller with analytics off. |
| Edge cases | Consent withdrawal in Settings clears queue and stops future events; works offline and saves locally. |
| Accessibility | Equal buttons, focus order Accept → Decline → text; body 26 px; granted/declined differ by icon + text, not colour only. |
| Analytics | `ANL-004 consent_changed` sent only on accept; decline stored locally only. |

### `SCR-MAP-01` — Chapter map

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Choose unlocked level; see chapter restoration, Resonant marks and Echo Archive progress. |
| Requirement IDs | REQ-009, REQ-013, REQ-029, REQ-031 |
| Preconditions | Profile exists; reached from Menu/Continue/Solved. |
| Layout | Full-screen illustrated map with four chapter regions along a brass pulse rail; 24 level nodes as round medallions; top bar: back, chapter title, Echo count `n/12`, Echo Archive button; right detail card for focused node; bottom help strip with device glyphs. |
| Elements | `AST-UI-015` node states (locked, available, completed, resonant, current), `AST-UI-004` detail card, `AST-UI-037` Resonant badge, `AST-UI-035` optional-echo icon; chapter backdrops `AST-MAP-001..004`. |
| States | Chapter locked/current/completed; node locked/available/completed/resonant; path undrawn/drawn; restoration overlay active; detail empty. |
| Actions | Move focus arrows/stick; Confirm → `SCR-LEVEL-INTRO-01`; Story Log/Archive button → `SCR-ECHO-ARCHIVE-01`; Back → `SCR-MENU-01`; locked node shows "Solve LVL-xx-xx first" and no purchase path. `SFX-UI-001/012`, `ANL-007` when level starts. |
| Animations in/out | `ANM-UI-011-node-idle/locked/unlock/path-draw/avatar-move`; `ANM-UI-012-screen-fade-in/out`; `ANM-BG-C1-FAR-LOOP`; reduced motion static nodes. |
| Sounds | `MUS-002` map theme with chapter layer; `SFX-UI-012` chapter switch. |
| Back behaviour | Esc returns to Main Menu; if Archive open, closes it first. |
| Edge cases | All nodes complete: Continue focuses highest completed chapter; 12/12 Echoes shows small `AST-UI-037` note on Archive button only; no pressure banner. |
| Accessibility | Node focus ring 4 px + 2 px inner cream and raised medallion + text; lock icon and text; labels "Level 1-1, completed, Resonant"; no colour-only path. |
| Analytics | `ANL-007 level_start` on entering level; archive view is local; `ANL-012 echo_activated` fires only when an Echo is activated. |

### `SCR-LEVEL-INTRO-01` — Pre-level goal card

| Field | Content |
|---|---|
| Screen ID | `SCR-LEVEL-INTRO-01` |
| Purpose | Set expectations: goal, spheres/nodes, optional Echo count, Backlash/Relax status, story trigger. |
| Requirement IDs | REQ-006, REQ-009, REQ-015 |
| Preconditions | Level node selected on Map. |
| Layout | Centered modal 1080×720 px (`AST-UI-005`, L3) over dimmed level backdrop; left thumbnail 420×320 px; right title, tier/type badges, one-line goal, three stat rows (Spheres, Goal nodes, Optional Echoes), Start button; bottom-left "No Backlash here" only for Tutorial/Relax. |
| Elements | Text keys, `AST-UI-001` Start, `AST-UI-002` Back, `AST-UI-030..032` sphere mass icons, `AST-UI-035` optional Echo icon, `AST-UI-036` fragile warning icon when level has fragile nodes. |
| States | Tutorial, Standard, Relax (leaf ring), Story-Boss (story icon), Bonus-Spectacle (spark icon); data invalid → `SCR-SYSTEM-01`. |
| Actions | Start → `SCR-GAME-01` (after `storyBefore` beat if any); Back → Map. `SFX-UI-001`, `ANL-007`. |
| Animations in/out | `ANM-UI-009-popup-in` 240 ms / out 160 ms; `ANM-UI-004-card-in`; reduced motion fade. |
| Sounds | `MUS-*` chapter cue at −6 dB; `SFX-UI-001`. |
| Back behaviour | Esc returns to Map. |
| Edge cases | First play shows extra "How to play" link to replay tutorial; no difficulty selection (none exists). |
| Accessibility | Focus on Start; stat rows readable without icons; no timer; 150% text pushes card height, scrollable if needed. |
| Analytics | `ANL-007 level_start {level_id, tier, type}`. |

### `SCR-GAME-01` — Gameplay (Explore, Strike Post, Pulse View)

| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | Core play: explore, read nodes, strike spheres with direction/power, release resonance, wake living mechanisms, inspect network. |
| Requirement IDs | REQ-001..REQ-010, REQ-013, REQ-015, REQ-016, REQ-020, REQ-021, REQ-029 |
| Preconditions | Level intro complete; data valid. |
| Layout | 1920×1080 side-view diorama. Top-left: level ID/title, tier/type, goal checklist; top-centre: optional Echo tracker `n/m`; top-right: Pulse View, Hint, Echo Archive quick view, Pause. Bottom-centre: contextual prompt ribbon. Strike Post mode: centred Power Ring selector (three wedge buttons) with predicted pulse preview and target summary; Nomi at post. Pulse View: network overlay takes centre 80%, node labels show mass/threshold/fragile/capacity, side detail card shows selected node detail and exact next-hop preview. |
| Elements | World: Nomi `AST-CHAR-001`, spheres, nodes, posts, levers, fragile seals, Echo ribbons; HUD: `AST-UI-009` pulse/progress bar, `AST-UI-010` Power Ring, `AST-UI-011` node status chips, `AST-UI-012` Echo Memory Card, `AST-UI-020..046` icons, `AST-UI-045` direction arrows, `AST-UI-041/042` tutorial hand/ring. |
| States | Explore; StrikePost (Power Ring power 1/2/3); PulseView; sphere selected/hover; predicted pulse; charging/charged resonance; node inactive/active/accumulating/charged; fragile safe/limit; goal met/unmet; chain resolving (input locked ≤1.8 s); tutorial prompt; overlays. |
| Actions | `CTRL-01..CTRL-12`; walk, interact, select power, confirm/cancel, release, inspect; events `ANL-010..ANL-018` per event schema. |
| Animations in/out | `ANM-CAM-001-pulse-in` 240 ms / `-pulse-out` 200 ms; `ANM-GP-001..013`; `ANM-VFX-001..009`; `ANM-UI-004-card-in`, `ANM-UI-008-fragile-warning`, `ANM-UI-005-hint-in`; reduced-motion alternatives in `animation-audio.md`. |
| Sounds | `MUS-003/004/005/007` chapter cue (base/restored layers), `MUS-008` strain layer near fragile nodes; `SFX-MOVE-001`, `SFX-GP-001..014`, `SFX-RES-001..003`, `SFX-ECHO-001`, `SFX-CHAR-001..006`; haptics `HAP-001..003`. |
| Back behaviour | Esc/Start opens `SCR-PAUSE-01`; B/East closes Power Ring then Pulse View before Pause; never instant quit. |
| Edge cases | Rapid input debounce per `mechanics.md` §3; invalid release below minRelease shows text; chain presentation blocks new strikes up to 1.8 s with skip option; focus loss pauses; gamepad disconnect switches prompts; 150% text moves secondary labels into detail card without hiding controls. |
| Accessibility | Every state has icon + pattern + text, never colour-only; Power Ring shows exact predicted pulse; live region announces activations/Backlash at most once per 0.5 s; sound-off substitutes listed in `animation-audio.md`; reduced motion snaps pulse chains to state or 160 ms highlight sequence; photosensitivity-safe VFX. |
| Analytics | `ANL-010..ANL-018` per event schema. |

### `SCR-STORY-01` — Story beat overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver a 1–2 line skippable beat tied to a level/screen with portrait/vignette. |
| Requirement IDs | REQ-011, REQ-031 |
| Preconditions | Story trigger from level script, map or Echo Theatre replay. |
| Layout | Letterbox bars top/bottom (80 px each, 70% `#121A27`); speaker portrait left 300×360 px with idle animation; text panel bottom-centre 1200×180 px (`AST-UI-006` story frame) with speaker names in amber, two lines max, right-aligned Advance/Skip controls; Skip always visible top-right. |
| Elements | `AST-CHAR-001..004` portrait sprites, `AST-UI-006`, text keys `story.STB-xxx.*`, `AST-UI-041` advance icon and `AST-UI-029` skip/check icon. |
| States | Line 1 fade-in; line 2 visible; skipped; replay mode (Close). |
| Actions | Advance (Space/Enter/South), Skip (S/East/B), click Advance; no auto-advance. `SFX-UI-006`, `SFX-MEM-007`, `ANL-019`. |
| Animations in/out | `ANM-UI-006-story-in` 280 ms, `ANM-UI-006-story-out` 180 ms; portraits `ANM-CH-*-idle`; reduced motion fade. |
| Sounds | `SFX-UI-006`, character vocalisation `SFX-CHAR-*`, chapter `MUS-*` ducked −6 dB. |
| Back behaviour | Normal play: Back disabled (use Advance/Skip); replay: Back closes to `SCR-ECHO-ARCHIVE-01`. |
| Edge cases | Long lines wrap inside 3 visual rows; beat skippable during fade; double Advance debounced 150 ms. |
| Accessibility | Speaker names + text screen-reader readable; no reliance on portrait colour; Skip single key; 150% text expands panel upward and keeps Skip visible. |
| Analytics | `ANL-019 story_beat {beat_id, skipped, replay}`. |

### `SCR-PAUSE-01` — Pause

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Safe pause and exit hub for gameplay. |
| Requirement IDs | REQ-008, REQ-015, REQ-030, REQ-031 |
| Preconditions | Pause input from Explore/StrikePost/PulseView or automatic focus loss. |
| Layout | Dimmed diorama behind; left vertical panel 520 px (`AST-UI-005`, L3) with title "Paused", current level, buttons Resume (primary), Restart Level, Hint, Story Log, Settings, Leave to Map, Quit to Desktop; right side shows current goal checklist and optional Echo tracker. |
| Elements | `AST-UI-001/002`, `AST-UI-026` story log, `AST-UI-024` settings, `AST-UI-021` hint, `AST-UI-023` resume, `AST-UI-038` Pulse View. |
| States | Default; dirty (moves since start → Leave/Quit confirm); focus-loss automatic; Story Log open. |
| Actions | Resume → prior state; Restart → `SCR-LEVEL-INTRO-01`; Hint → `SCR-HINT-01`; Story Log → `SCR-ECHO-ARCHIVE-01`; Settings → `SCR-SETTINGS-01`; Leave → confirm if dirty then Map; Quit → confirm then desktop. `SFX-UI-019/001/002`. |
| Animations in/out | `ANM-UI-020-pause-in` 200 ms / out 160 ms; reduced motion fade. |
| Sounds | Chapter `MUS-*` ducked −8 dB and paused; `SFX-UI-019`. |
| Back behaviour | Esc/B resumes; closes nested popup first. |
| Edge cases | Auto-pause on focus loss shows "Paused when window lost focus"; presentation pauses; rapid Esc toggled debounce 300 ms. |
| Accessibility | Focus on Resume; all controls keyboard/gamepad reachable; 48 px targets; no timer pressure. |
| Analytics | `ANL-009 level_quit` only when Leave confirmed; `ANL-020` on settings changes. |

### `SCR-HINT-01` — Hint panel

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Show truthful free hint tiers and highlight target in world. |
| Requirement IDs | REQ-007, REQ-015 |
| Preconditions | Gameplay (Explore/StrikePost/PulseView) or Pause; level loaded. |
| Layout | Right-side panel 560×600 px (`AST-UI-005`, L2) over gameplay, not covering the selected node/Power Ring; header "Hint · Free · Tier 1 of 3"; body 2–3 short lines; preview line; buttons "Next Tier" (primary), "Highlight Again", "Close". |
| Elements | `AST-UI-013` hint frame, `AST-UI-021` hint icon, `AST-UI-042` highlight ring. |
| States | Tier 1 mechanism; Tier 2 next action; Tier 3 exact action + predicted chain; no-hint-needed state; solver-error fallback "Hint unavailable; try Undo or Reset." |
| Actions | Next Tier cycles 1→2→3→1; Highlight Again re-pulses target; Close returns to prior state. `SFX-UI-005`, `ANL-013`. |
| Animations in/out | `ANM-UI-005-hint-in` 180 ms / `-hint-out` 140 ms; target ring `ANM-VFX-001-select`; reduced motion static outline + text. |
| Sounds | `SFX-UI-005`; music ducked −3 dB. |
| Back behaviour | Esc/Close closes panel and restores focus. |
| Edge cases | Repeated Next Tier at tier 3 wraps with toast "Back to Tier 1"; hint never auto-applies; recomputes after state changes. |
| Accessibility | Panel readable at 150%; target described in words ("Strike S1 to the right with power 2"); no colour-only highlight. |
| Analytics | `ANL-013 hint_used {level_id, tier, context}`. |

### `SCR-BACKLASH-01` — Lossless Backlash recovery

| Field | Content |
|---|---|
| Screen ID | `SCR-BACKLASH-01` |
| Purpose | Explain the ring-out, restore stable snapshot, offer fair recovery. |
| Requirement IDs | REQ-005, REQ-015 |
| Preconditions | A resolving action exceeds a fragile limit on a backlash-enabled level. |
| Layout | Centered modal 960×600 px (`AST-UI-005`, L3 with warm rust accent border), icon of a cracked bell with a pulse wave, title "The chain rang out — nothing is lost.", one line naming node, incoming pulse and limit, one line "Your Echoes and story are safe."; buttons Try Again (primary), Undo Last Action (if history), Reset Level. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-036` warning icon; optional `AST-UI-030..032` sphere icons. |
| States | Default; no-history (Undo hidden); Steady Hand offer appears as separate quiet card after retry, not inside this modal. |
| Actions | Try Again → restored snapshot `Explore`; Undo → previous history snapshot; Reset → level start; `SFX-GP-014`, `ANL-016`. |
| Animations in/out | `ANM-UI-016-backlash-in` 260 ms / `-backlash-out` 180 ms; reduced motion fade, no camera shake. |
| Sounds | `SFX-GP-013` ring-out creak before modal; `SFX-GP-014` soft settling thud; music ducks −6 dB then resumes. |
| Back behaviour | Esc/B = Try Again (primary), never a trap. |
| Edge cases | Cannot fire inside Pulse View; rapid confirm debounce 300 ms; no ad/purchase prompt. |
| Accessibility | Title and reason text; icon + text; no red flash; primary focus Try Again; 150% text expands modal height. |
| Analytics | `ANL-016 backlash_occurred {level_id, node_id, pulse, fragile_limit}`; `ANL-017/018` for assist when offered/used. |

### `SCR-SOLVED-01` — Level complete / afterglow

| Field | Content |
|---|---|
| Screen ID | `SCR-SOLVED-01` |
| Purpose | Clean closure: celebrate the chain, show truthful results, save progress, offer Continue. |
| Requirement IDs | REQ-004, REQ-008, REQ-013, REQ-029 |
| Preconditions | Goals met after non-Backlash chain. |
| Layout | Full-screen dimmed diorama with warm pulse-ring glow behind a centered 1080×700 px card (`AST-UI-005`, L3): top medallion `AST-UI-029` check or `AST-UI-037` Resonant; title "The chain holds"; row of three stat tiles: Backlashes (0/1/2+), Optional Echoes (n/m), Story saved (beat title / "New memory logged"); optional memory snippet; primary Continue; secondary "View Echo Archive"; small "Progress saved" with check icon. |
| Elements | `AST-UI-015`/`AST-UI-037`, `AST-UI-005`, `AST-UI-001/002`, `AST-UI-025` archive icon, `AST-UI-009` thin progress. |
| States | Standard Solved; Resonant earned (badge + label "Resonant — every Echo in this level heard, no Backlashes"); Relax Solved (no Backlash row); chapter-end; finale (Continue → `STB-028` then `SCR-CHOICE-01`). |
| Actions | Continue → next beat/level/Map; View Echo Archive → `SCR-ECHO-ARCHIVE-01`; Back/Continue accept after 300 ms debounce once. `SFX-UI-001/015`, `ANL-008`. |
| Animations in/out | `ANM-UI-015-solved-in` 420 ms; `ANM-VFX-014/015` colour steps 5–6; reduced motion static card + badge. |
| Sounds | `SFX-WIN-001` warm chord after 200 ms quiet dip; `DM-009`; haptic `HAP-003` if enabled. |
| Back behaviour | Continue default; Esc/Back does nothing until 300 ms then acts as Continue. |
| Edge cases | Double Continue advances once; save failure keeps card with Retry in `SCR-SYSTEM-01`; no purchase/ad exists. |
| Accessibility | Stats text not colour; Resonant icon + label; no flashing >3/s; reduced motion static; focus Continue; 150% text scrolls card. |
| Analytics | `ANL-008 level_solved {level_id, backlashes, hints_used, assists_used, optional_found, optional_total, resonant, duration_ms}`. |

### `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | One place for audio, haptics, accessibility, input preset, tutorial replay, consent. |
| Requirement IDs | REQ-016, REQ-018, REQ-019, REQ-030 |
| Preconditions | Menu or Pause. |
| Layout | Full-screen panel with left vertical tabs: Audio, Accessibility, Controls, Privacy, General; right content area 1200 px; bottom Reset to Defaults (secondary) and Back. |
| Elements | `AST-UI-007` toggles, `AST-UI-008` sliders, `AST-UI-006` tabs, `AST-UI-002` buttons, `AST-UI-001` Back, `AST-UI-020..026` icons, `AST-UI-043` privacy icon. |
| States | Each control default/hover/focus/pressed/changed; slider dragging; toggles on/off; consent state; reset confirm. |
| Actions | Music/SFX volume 0–100%; Music/SFX/Haptics toggles; Text Scale 100/125/150%; Reduced Motion; Colourblind-safe Patterns; High Contrast Outlines; Input Preset (Keyboard/Mouse or Gamepad prompts); Replay Tutorial; Consent; Reset Defaults. Apply immediately and save; `SFX-UI-010/011`, `ANL-020`, `ANL-004` on consent change. |
| Animations in/out | `ANM-UI-009-panel-in` 200 ms; `ANM-UI-010-toggle-on/off`, `-slider-track`, `-tab-switch`; `ANM-UI-001/002-*`; reduced motion no slide. |
| Sounds | `SFX-UI-010/011/012`; music volume responds live with preview note. |
| Back behaviour | Esc/Back saves and returns; Reset Defaults opens `SCR-SYSTEM-01` confirm. |
| Edge cases | Text scale applies immediately; haptics toggle changes only haptic output; language row shows "English (launch)" disabled; no ads/purchase settings. |
| Accessibility | All controls focusable in visual order; sliders arrow/stick in 5% steps; toggle state text "On/Off"; labels ≥4.5:1. |
| Analytics | `ANL-020 setting_changed {setting_key, value_bucket}` (no personal data). |

### `SCR-ECHO-ARCHIVE-01` — Echo Archive / Story Log / Echo Theatre

| Field | Content |
|---|---|
| Screen ID | `SCR-ECHO-ARCHIVE-01` |
| Purpose | Reward curiosity: show discovered Echoes, optional Echo count n/12, replayable story beats and viewed epilogues. |
| Requirement IDs | REQ-011, REQ-029, REQ-031 |
| Preconditions | Menu, Pause or Solved Echo link. |
| Layout | Full-screen panel with three tabs: Echo Archive (default), Story Log, Echo Theatre; left list with icon + title + level; right detail with Echo snippet, source node, optional marker and Replay beat where applicable; top-right count "Echoes n/12"; progress bar. |
| Elements | `AST-UI-006` tabs, `AST-UI-004` list cards, `AST-UI-030..035` icons, `AST-UI-009` progress, `AST-UI-001` Replay, `AST-UI-002` Back, `AST-ECHO-001..012` vignettes. |
| States | Discovered vs undiscovered (undiscovered shows "???" and level/source only, no spoilers); zero found; 12/12 complete (Living Cradle note: "All twelve Echoes found — The Living Cradle is open at the finale."); story beat unseen/seen; epilogue locked/seen. |
| Actions | Select entry updates detail; Replay opens `SCR-STORY-01` in replay mode; Back returns to caller; `SFX-UI-012/015`. |
| Animations in/out | `ANM-UI-009-panel-in` 220 ms; `ANM-UI-014-echo-list-row`; `ANM-UI-010-tab-switch`; reduced motion cross-fade. |
| Sounds | `SFX-UI-012/015`, `MUS-002` low volume. |
| Back behaviour | Closes tab/panel to caller; Esc closes topmost. |
| Edge cases | Empty archive shows "Wake an optional Echo node to fill this page."; no spoilers for undiscovered Echoes. |
| Accessibility | Lists keyboard/gamepad navigable; icons plus labels; progress numeric; no colour-only distinction. |
| Analytics | Local view only; `ANL-019` fires for story beat replay; `ANL-012` fires when an Echo is newly activated in a level. |

### `SCR-CHOICE-01` — Final choice

| Field | Content |
|---|---|
| Screen ID | `SCR-CHOICE-01` |
| Purpose | Present three ending choices with dignity, context and exact Living Cradle requirement. |
| Requirement IDs | REQ-012, REQ-015 |
| Preconditions | `LVL-04-06` Solved and `STB-028` dismissed. |
| Layout | Full-screen dawn Cradle backdrop; title "What should the First Cradle do?"; three vertical cards 520×640 px side by side (`AST-UI-014`), each with icon, ending title, two-line description, honest cost/benefit line, Select button; bottom-left "Echoes found: n/12"; Confirm enabled only after selection; Cancel copy "Step back and look for Echoes" when unconfirmed. |
| Elements | `AST-UI-014` choice cards (default/selected/locked), `AST-UI-001` Confirm, `AST-UI-002` Cancel, icons `AST-UI-044` (Living Cradle balance), `AST-UI-028` (Let It Rest), `AST-UI-031` (First Light), `AST-UI-035` (Echo). |
| States | No selection; selected; `ENDING-03` locked if optionalEchoesFound<12 with label "Need X more Echoes — see Echo Archive"; confirm pending; post-game revisit. |
| Actions | Select card updates detail; Confirm opens `SCR-SYSTEM-01` "This choice will be remembered. Confirm?" then commits; Cancel returns to Map with no state change. `SFX-UI-007/017`, `ANL-021`. |
| Animations in/out | `ANM-UI-007-choice-in` 320 ms, `ANM-UI-007-choice-select`, `ANM-UI-007-choice-confirm`; `ANM-UI-019-epilogue-card-in`; reduced motion fade/no tilt. |
| Sounds | `MUS-010` finale theme with choice pad; `SFX-UI-007/017`; haptic `HAP-003` on confirm only. |
| Back behaviour | Esc/Cancel returns to `SCR-MAP-01` if unconfirmed; while confirm popup open, closes popup first. |
| Edge cases | Selecting locked card shows exact missing count and does not select; double Confirm debounced/idempotent; no moral score or "best ending" label. |
| Accessibility | Cards keyboard/gamepad navigable with focus ring; locked state lock icon + text; no colour-only selection; 150% text scrolls cards and keeps Confirm visible. |
| Analytics | `ANL-021 ending_chosen {ending_id, optional_found, attempts_finale}` only after confirm. |

### `SCR-EPILOGUE-01` — Epilogue

| Field | Content |
|---|---|
| Screen ID | `SCR-EPILOGUE-01` |
| Purpose | Deliver chosen ending's two-line resolution and final art, then return to credits or menu. |
| Requirement IDs | REQ-012, REQ-031 |
| Preconditions | Confirmed choice on `SCR-CHOICE-01`. |
| Layout | Full-screen variant illustration `AST-EPI-001..003` with dawn sky; bottom-third letterbox text panel with ending title, two lines, and buttons Continue to Credits (primary) / Return to Menu (secondary). |
| Elements | `AST-EPI-001..003`, `AST-UI-006` story frame, `AST-UI-001/002`. |
| States | Fade in; text visible; saved; replay mode (no overwrite of `endingChosen` unless confirmed from finale). |
| Actions | Advance reveals text; Continue → `SCR-CREDITS-01`; Return → `SCR-MENU-01`. `SFX-UI-017`, `ANL-019` epilogue beat. |
| Animations in/out | `ANM-UI-019-epilogue-card-in` 700 ms; ambient dawn `ANM-BG-C4-FAR-LOOP`; reduced motion static fade. |
| Sounds | `MUS-011` epilogue bed, soft chord; no jarring sound. |
| Back behaviour | Back/Return to Menu after text visible; does not undo choice. |
| Edge cases | Replay from Echo Theatre never changes `endingChosen`; save writes seen flag. |
| Accessibility | Ending text speaker-less large body; contrast ≥4.5:1; title + icon distinguish endings; reduced motion static. |
| Analytics | `ANL-019` epilogue beat. |

### `SCR-CREDITS-01` — Credits and licences

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Attribution and closure; scrollable credits, licence names and Thanks line. |
| Requirement IDs | REQ-015, REQ-028 |
| Preconditions | Epilogue or Menu. |
| Layout | Centered scroll column 1100 px; title "Newton's Cradle — The Last Echo"; sections Team, Cast voices (wordless), Music, Art, Fonts with licences, Tools, Thank You; Back button always visible. |
| Elements | Text keys, `AST-UI-002` Back, `AST-UI-005` panel. |
| States | Scrolling; end reached; licence load error (non-blocking text fallback). |
| Actions | Scroll mouse wheel/arrows/stick; Back returns to caller; no external URLs auto-launched. `SFX-UI-002`. |
| Animations in/out | `ANM-UI-019-credits-roll` 18 s loop; reduced motion static manual scroll only. |
| Sounds | `MUS-012` credits theme loop; `SFX-UI-002`. |
| Back behaviour | Esc closes to caller at any scroll position. |
| Edge cases | Missing licence entry is a content defect caught by validator; no external links/trackers. |
| Accessibility | Scrollable keyboard/gamepad; readable; no auto-scroll when reduced motion on; 150% text wraps. |
| Analytics | None. |

### `SCR-SYSTEM-01` — Confirmation, offline and error dialogs

| Field | Content |
|---|---|
| Screen ID | `SCR-SYSTEM-01` |
| Purpose | Standard modal for destructive confirmations, save-recovery notices and friendly errors. |
| Requirement IDs | REQ-014, REQ-015 |
| Preconditions | Unsaved leave/quit, reset defaults, final confirm, save recovery, invalid content, offline notice. |
| Layout | Centered modal 840×460 px (`AST-UI-005`, L3) with icon, title, 1–2 lines of plain language, primary/secondary buttons; error codes never shown. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-036` warning icon, `AST-UI-027` close. |
| States | Confirm Leave; Confirm Quit; Reset Defaults; Save Recovery (Continue with backup); Error Retry; Offline notice (Continue offline). |
| Actions | Confirm/Cancel per context; Retry; Continue offline. `SFX-UI-001/002/014`. |
| Animations in/out | `ANM-UI-009-popup-in/out` 180/140 ms; reduced motion fade. |
| Sounds | `SFX-UI-001/002`. |
| Back behaviour | Esc = Cancel/default safe option; Save Recovery Continue is only action. |
| Edge cases | Rapid confirm debounce 300 ms; focus trapped inside modal until dismissed; no raw exception text; sanitized error key logged locally. |
| Accessibility | Focus starts on safest action (Cancel/Stay); labels + icon; dialog role; 150% text expands modal. |
| Analytics | `ANL-022 technical_health {event_type:"error", error_key, screen_id, build_version}` no PII/paths. |

## 3. Visual identity and 2.5D look application

Five reference adjectives, six worded reference images, shape/material language and depth-token values are owned by `art-assets.md` §1 and §3. UI applies those tokens consistently: light top-left 45°, 4 px `#141B24` outline, top-left lit bevel and bottom-right shade, soft drop shadow offset 6 px right/8 px down, blur 12 px, 35% `#0B1118`, 2–4 visual layers. No final UI element is a flat unshaded rectangle.

| Elevation | Token | Use | Bevel / extrusion | Border | Shadow offset / blur / opacity | Layers |
|---|---|---|---|---|---|---|
| L0 | `ELEV-0` | World backdrop, parallax layers | 0 px | None | None | Per art contract (3 background layers + 1 foreground) |
| L1 | `ELEV-1` | Cards, list rows, HUD chips, level nodes | 6 px | 3 px `#141B24` | 4 px / 6 px, 8 px blur, 25% | 3: shadow, body gradient, top-left highlight |
| L2 | `ELEV-2` | HUD panels, hint panel, settings tabs, pause sidebar | 8 px | 4 px `#141B24` | 6 px / 8 px, 12 px blur, 35% | 4: + inner border highlight |
| L3 | `ELEV-3` | Modals, story card, choice cards, Backlash/Solved/Epilogue cards | 12 px | 5 px `#141B24` | 10 px / 14 px, 20 px blur, 45% | 4: + outer rim light and deeper bottom lip |

Interactive elements use raised-by-bevel depth: hover lifts 2 px and brightens highlight 8%; press moves down by bevel height within 70 ms, dims highlight 10% and halves shadow; release springs back 120–220 ms with ≤2 px overshoot. Focus adds a 4 px `#8EC5FF` outer ring plus 2 px `#F3EAD8` inner ring. Disabled desaturates 50% and shows a lock glyph.

## 4. Colour tokens

| Token | Hex | Use | Contrast check |
|---|---|---|---|
| `COL-BG-DEEP` | `#121A27` | Deep indigo background, letterbox, text on amber/jade chips | `#F3EAD8` = 14.61:1; `#121A27` on copper = 5.33:1, on amber = 9.66:1, on jade = 5.51:1 |
| `COL-BG-MID` | `#1B2A3A` | Mid background gradients, dim overlays | Decorative only; text not placed directly. |
| `COL-SURFACE` | `#223247` | Panel/card body | `#F3EAD8` = 10.88:1; `#C9D2DA` = 8.49:1; `#A6B4C2` = 6.15:1 |
| `COL-SURFACE-HI` | `#2E455C` | Elevated/selected panel body | `#F3EAD8` = 8.28:1 |
| `COL-COPPER` | `#C97B4A` | Primary buttons, gate fills | `#121A27` label = 5.33:1; hover `#E0935F`; pressed `#9C5B35` |
| `COL-AMBER` | `#F2B65A` | Highlights, selected tabs, reward accent | `#121A27` = 9.66:1; hi `#FFD98A` |
| `COL-JADE` | `#4F9D9A` | Secondary buttons, resonator fills | `#121A27` = 5.51:1; hover `#6FC2BD`; pressed `#3D7F7C` with `#FFFFFF` = 4.64:1 |
| `COL-CREAM` | `#F3EAD8` | Story/epilogue light card body | `#121A27` = 14.61:1 |
| `COL-TEXT` | `#F3EAD8` | Primary text on dark surfaces | See surfaces ≥8.28:1 |
| `COL-TEXT-2` | `#C9D2DA` | Secondary text | 8.49:1 on `#223247` |
| `COL-TEXT-3` | `#A6B4C2` | Tertiary/meta text | 6.15:1 on `#223247` |
| `COL-SUCCESS` | `#6FCB8F` | Active/goal met | `#121A27` = 8.83:1; paired with check icon |
| `COL-WARNING` | `#E7B65C` | Fragile warning, caution | `#121A27` = 9.35:1; paired with triangle icon |
| `COL-DANGER` | `#D46A5E` | Backlash, invalid, destructive confirm | `#121A27` = 5.01:1; paired with cross/warning icon |
| `COL-FOCUS` | `#8EC5FF` | Focus ring, interactive highlight | `#121A27` = 9.63:1; 4 px ring + 2 px cream ring |
| `COL-SELECTED` | `#FFD36A` | Selected slot/reward highlight | `#121A27` = 12.29:1; raised outline + check |
| `COL-DISABLED` | `#667586` | Disabled fill | `#121A27` = 3.70:1 (non-essential); paired with lock icon/text |
| `COL-LIGHT` | `#8FD3E8` | Light sphere badge/fill | `#121A27` = 10.52:1; paired with single-ring icon and circle |
| `COL-MEDIUM` | `#F2B65A` | Medium sphere badge/fill | `#121A27` = 9.66:1; paired with double-ring icon and two bands |
| `COL-HEAVY` | `#B56B8A` | Heavy sphere badge/fill | `#121A27` = 4.52:1; paired with triple-ring icon and three bands |
| `COL-RESONANCE` | `#6FC2BD` | Resonator fill | `#121A27` = 8.42:1; paired with hourglass/jar icon and concentric rings |
| `COL-LIVING` | `#F0A58F` | Living mechanism fill | `#121A27` = 8.72:1; paired with person/creature icon and scalloped edge |
| `COL-FRAGILE` | `#D46A5E` | Fragile seal | `#121A27` = 5.01:1; paired with cracked-bell icon and zigzag band |
| `COL-ECHO` | `#FFD36A` | Optional Echo fill | `#121A27` = 12.29:1; paired with open-circle/petal icon and dashed halo |

Colourblind-safe pattern backup (owned by `accessibility-localization.md`): Light = sky blue + single ring + one band; Medium = amber + double ring + two bands; Heavy = plum + triple ring + three bands; Resonator = jade + concentric rings + jar icon; Living = coral + scalloped edge + creature icon; Fragile = rust + cracked-bell icon + zigzag band; Active = green + check + solid outline; Echo = gold + dashed halo + open-circle icon. No gameplay state relies on hue alone.

## 5. Typography

| Role | Family (licence) | Fallback | Size / line height at 1080p | Weight / notes |
|---|---|---|---|---|
| Display / titles | **Space Grotesk** (SIL OFL 1.1; source-only, verify licence at download) | Segoe UI, Arial, sans-serif | 56 / 64 px; logo wordmark uses `AST-LOGO-001` art | 700; geometric warmth; no outline; 30% width allowance. |
| Heading | Space Grotesk | Segoe UI, Arial, sans-serif | 36 / 44 px | 700 |
| Subheading | Atkinson Hyperlegible (SIL OFL 1.1; verify) | Segoe UI, Arial, sans-serif | 28 / 36 px | 700 |
| Body | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 24 / 32 px; 150% mode 36 / 48 px | 400; max line length 70 characters; no text baked into images. |
| Caption / meta | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 20 / 28 px; never below 20 px at 1080p | 400 |
| Button label | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 26 / 34 px | 700; sentence case, not all-caps. |
| Number / pulse readout | Space Grotesk tabular figures | Segoe UI, Arial, sans-serif | 32 / 40 px | 700; always includes unit/label (`P = 6`, `th 4`, `frag 6`, `charge 4/6`). |

No text is baked into images except the approved `AST-LOGO-001` wordmark (with text alternative) and `AST-UI-040` input glyphs. Number formatting uses ASCII digits and fixed decimal-free pulse integers; story/stats use localized text keys. Text expansion allowance 35% for body/buttons; layouts tested with pseudo-localization.

## 6. Layout and resolution

- **Reference resolution:** 1920×1080 landscape, CanvasScaler Scale With Screen Size, match 0.5, reference pixels per unit 100.
- **Safe area:** 64 px outer margin all sides; popups max 1200 px wide; HUD elements anchored inside safe area; no critical element within 96 px bottom-centre where OS overlays/toasts can appear.
- **Supported aspect ratios:** 16:9 (1920×1080, 1280×720, 2560×1440, 3840×2160), 16:10 (1920×1200), 21:9 (2560×1080, 3440×1440). Anchored layout, not stretched; extra width extends background layers, HUD panel widths remain fixed.
- **Spacing scale:** 8 px base; tokens 8/16/24/32/48/64. Panel padding 32 px (L2), 48 px (L3); button padding 24 px horizontal, 18 px vertical; minimum gap between adjacent interactive elements 16 px.
- **Hit targets:** all interactive elements ≥48×48 px at 1080p (most 56–72 px tall); node medallions 96×96 px with 112 px spacing; Power Ring wedges 72 px each.
- **Safe layout matrix (tested in `TC-UI-003`):**

| Device/resolution | Aspect | Expected layout result |
|---|---|---|
| 1280×720 | 16:9 | All screens scale cleanly; body text ≥16 px effective; no overlap. |
| 1920×1080 | 16:9 | Reference; HUD and popup layouts pixel-matched. |
| 2560×1440 | 16:9 | Crisp 2×-scaled UI; margins not oversized. |
| 1920×1200 | 16:10 | Extra vertical space extends sky/background; bottom HUD stays inside safe area. |
| 2560×1080 | 21:9 | Extra width extends world/background; popups centered max width; HUD anchored to 64 px safe margins. |
| 3440×1440 | 21:9 | Same rule; UI scale unchanged; no stretched sprites. |

## 7. Components

All components use elevation tokens from `art-assets.md` §3 and animations/sounds from `animation-audio.md`. Sizes are at 1920×1080 reference.

| Component | ID / asset | Dimensions | States | Animation IDs | Sound IDs | Notes |
|---|---|---|---|---|---|---|
| Primary button | `AST-UI-001` | Min 280×72 px (icon variant 72×72), radius 16 px, bevel 8 px, L2 | Default, hover, focus, pressed, disabled, success | `ANM-UI-001-idle/hover/focus/pressed/disabled/success/released` | `SFX-UI-001` | Copper fill `#C97B4A` with deep label `#121A27` (5.33:1); press translates 8 px down. |
| Secondary button | `AST-UI-002` | Min 240×64 px, bevel 6 px, L1 | Default, hover, focus, pressed, disabled, success | `ANM-UI-002-idle/hover/focus/pressed/disabled/success` | `SFX-UI-002` | Jade fill `#4F9D9A` with deep label `#121A27` (5.51:1); pressed `#3D7F7C` with white label (4.64:1). |
| Icon button | `AST-UI-003` | 64×64 px (hit 72×72), bevel 6 px, L1 | Default, hover, focus, pressed, disabled | `ANM-UI-003-idle/hover/focus/pressed/disabled` | `SFX-UI-001/002` | 32 px icon inside; tooltip on hover/focus; accessibility label. |
| Toggle | `AST-UI-007` | 88×44 px track, 36 px knob, bevel 4 px | Off, on, hover, focus, disabled | `ANM-UI-010-toggle-on/off` | `SFX-UI-010` | Knob has check/cross + text "On/Off". |
| Slider | `AST-UI-008` | Track 360×16 px, thumb 40×40 px | Default, hover, focus, dragging, disabled | `ANM-UI-010-slider-track` | `SFX-UI-011` per 5% step | 5% steps; value read aloud. |
| Tab | `AST-UI-006` | 220×64 px tab, bevel 6 px | Default, hover, focus, selected, disabled | `ANM-UI-010-tab-switch` | `SFX-UI-012` | Selected tab raised 4 px with amber underline + icon. |
| Card / list row | `AST-UI-004` | 480×96 px min, bevel 6 px, L1 | Default, hover, focus, selected, disabled, completed | `ANM-UI-004-card-in/card-out/card-select`, `ANM-UI-014-echo-list-row` | `SFX-UI-004` | Level detail, Echo Archive rows, node list. |
| Modal / popup frame | `AST-UI-005` | 960 px default width, 9-slice border 64 px, bevel 12 px, L3 | Panel, modal, toast, backlash-accent, solved-accent | `ANM-UI-009-panel-in/panel-out/popup-in/popup-out` | `SFX-UI-002` | All modals share this frame; close icon 56×56. |
| Toast | `AST-UI-005` toast variant | 560×72 px, L3 | Info, success, warning | `ANM-UI-017-toast-in/out` | `SFX-UI-004` | Auto-dismiss 3–4 s; accessible announcement; never blocks input. |
| Progress bar / pulse meter | `AST-UI-009` | 360×20 px bar; 480×64 px pulse meter | Empty, partial, full; idle, sending, settled, warning | `ANM-UI-014-reward-count`, `ANM-UI-008-fragile-warning` | `SFX-UI-011` | Numeric values always present (`charge 4/6`, `Echoes 3/12`). |
| Power Ring | `AST-010` | 480×480 px ring, three 120° wedges (72 px min buttons) | Closed, open power 1/2/3 selected, safe, overshoot warning, disabled | `ANM-UI-007-choice-in/select/confirm`, `ANM-GP-001-strike` | `SFX-UI-007`, `SFX-GP-002` | Shows predicted `P` and target summary; fragile overshoot warning via triangle/zigzag + text before confirm. |
| Node status chip | `AST-UI-011` | 180×48 px chip | Light, Medium, Heavy, Resonator, Living, Fragile, Optional Echo, Active, Goal | `ANM-UI-014-reward-count` | `SFX-GP-007` when value changes | Icon + pattern + label/value; never colour-only. |
| Echo/Memory Card | `AST-UI-012` | 720×220 px, bevel 8 px, L2 | Revealed, optional, skipped | `ANM-UI-004-card-in/card-out` | `SFX-ECHO-001` | One-line Echo story, ID/level, optional marker; Skip/Close always available. |
| Hint panel | `AST-UI-013` | 560×600 px, L2 | Tier1, tier2, tier3, unavailable | `ANM-UI-005-hint-in/hint-out` | `SFX-UI-005` | See `SCR-HINT-01`. |
| Choice card | `AST-UI-014` | 520×640 px, L3, bevel 10 px | Default, hover, focus, selected, locked, confirming | `ANM-UI-007-choice-in/choice-select/choice-confirm` | `SFX-UI-007` | No "best" label; locked shows requirement. |
| Level node | `AST-UI-015` | 96×96 px medallion + 180 px label | Locked, available, current, completed, resonant | `ANM-UI-011-node-idle/node-locked/node-unlock/avatar-move` | `SFX-UI-014` locked, `SFX-UI-001` select | Lock icon + text; Resonant ring + badge. |
| Story frame | `AST-UI-006` story variant | 1200×180 px, L2 | Fade-in, line1, line2, closing | `ANM-UI-006-story-in/story-out/story-advance` | `SFX-UI-006` | Speaker names + two lines; Skip always visible. |
| Confirmation dialog | `SCR-SYSTEM-01` | 840×460 px, L3 | Default, destructive, recovery | `ANM-UI-009-popup-in/out` | `SFX-UI-001/002` | Default focus on safe option. |
| Consent panel | `AST-UI-007` + `SCR-CONSENT-01` | Equal 320×72 px buttons | Granted, declined, reopened | `ANM-UI-009-popup-in/out`, `ANM-UI-010-toggle-on/off` | `SFX-UI-016` | Accept/Decline equal size and weight. |
| Tutorial hand/ring | `AST-UI-041`, `AST-UI-042` | 96×96 px hand, 128 px ring | Idle pulse, tap, drag path, wrong-input nudge | `ANM-UI-018-focus-ring-loop/tutorial-nudge` | `SFX-UI-005` | Never obscures target; reduced motion static ring + text. |

## 8. UI, icon and asset inventory summary

Full asset contracts (`AST-*`), sizes, pivots, import settings, atlases, source/licence and acceptance checks live in `art-assets.md` and `data/asset-register.csv`; every output has a standalone prompt in `asset-engine.md`. UI-referenced base assets:

| Asset ID | Name | Type | Size / format | States / variants | Notes |
|---|---|---|---|---|---|
| `AST-UI-001` | Primary button | 9-slice sprite | 512×192 px PNG, 9-slice border 48 px, transparent | default, hover, focus, pressed, disabled, success | Copper, L2 bevel 8 px. |
| `AST-UI-002` | Secondary button | 9-slice sprite | 512×192 px PNG, border 48 px | default, hover, focus, pressed, disabled, success | Jade, L1 bevel 6 px. |
| `AST-UI-003` | Icon button | 9-slice sprite | 256×256 px PNG, border 40 px | default, hover, focus, pressed, disabled | 64 px base. |
| `AST-UI-004` | Card / list row | 9-slice sprite | 768×192 px PNG, border 40 px | default, hover, focus, selected, disabled, completed | L1 bevel 6 px. |
| `AST-UI-005` | Modal / panel frame | 9-slice sprite | 1024×1024 px PNG, border 64 px | panel, modal, toast, backlash-accent, solved-accent | L2/L3 variants. |
| `AST-UI-006` | Tab / story frame | 9-slice sprite | 512×192 px PNG, border 40 px | tab default/hover/focus/selected/disabled; story-frame | Shared metallic frame kit. |
| `AST-UI-007` | Toggle | 2-layer sprite | 176×88 px PNG | off, on, hover, focus, disabled | Knob included. |
| `AST-UI-008` | Slider | 2-layer sprite | 720×80 px PNG | track, thumb default/hover/focus/dragging/disabled | 5% steps. |
| `AST-UI-009` | Progress bar / pulse meter | 2D sprite | 480×64 px + 360×20 px PNG | progress empty/partial/full; pulse idle/sending/settled/warning | Numeric label separate. |
| `AST-UI-010` | Power Ring | 2D sprite + wedges | 480×480 px PNG | closed; power1; power2; power3; safe; overshoot; disabled | Three large wedges + centre readout. |
| `AST-UI-011` | Node status chip | 9-slice sprite | 240×80 px PNG | light, medium, heavy, resonator, living, fragile, optional-echo, active, goal | Pattern + icon. |
| `AST-UI-012` | Echo/Memory Card | 9-slice frame | 720×220 px PNG | revealed, optional, skipped | L2. |
| `AST-UI-013` | Hint panel | 9-slice frame | 560×600 px PNG | tier1, tier2, tier3, unavailable | L2. |
| `AST-UI-014` | Choice card | 9-slice frame | 520×640 px PNG | default, hover, focus, selected, locked, confirming | L3. |
| `AST-UI-015` | Level node medallion | 2D sprite | 192×192 px PNG | locked, available, current, completed, resonant | 96 px display. |
| `AST-UI-020..026` | Icon set A | 2D icons | 64×64 px PNG each, white/amber alpha | hint, undo, reset, pause, settings, echo-archive, story-log | Individual prompts in asset-engine. |
| `AST-UI-027..040` | Icon set B | 2D icons | 64×64 px PNG each | close, lock, check, light-sphere, medium-sphere, heavy-sphere, resonator, living, optional-echo, fragile, resonant, pulse-lens, strike-post, input-prompts | Pattern/icon backup. |
| `AST-UI-041..044` | Tutorial hand, highlight ring, privacy shield, Living Cradle icon | 2D icons/sprites | 192×192 / 64×64 px PNG | idle, tap, drag; ring, cross; shield; three-sphere balance | Reduced-motion static. |
| `AST-UI-045`, `AST-UI-046` | Direction arrow marker, focus reticle | 2D sprites | 128×128 px PNG | left/right arrow; default, valid, invalid | Pointer tip top-left. |

## 9. Unity scene and prefab plan

- **Scenes:** `Boot` (splash/loading + persistent services), `MainMenu` (menu, consent, settings, archive, credits), `Map` (chapter map), `Gameplay` (level diorama + HUD + overlays). Additive UI scene `UIRoot` loaded once at boot; levels load additively from Addressables/Resources keyed by level ID; unload on Map return.
- **Canvas structure:** `UIRoot` contains `Canvas_ScreenSpaceOverlay` for HUD/menus (sorting order 100), `Canvas_Modal` (200), `Canvas_System` (300), and a `SafeArea` RectTransform with 64 px anchors; world-space Canvas only for in-world mass/pulse labels (order 20). `CanvasScaler`: ScaleWithScreenSize 1920×1080, match 0.5.
- **Sorting layers (back to front):** `BG_FAR` (−300, parallax 0.15), `BG_MID` (−200, 0.35), `BG_NEAR` (−100, 0.70), `World_Back` (0), `World_Gameplay` (10), `World_FX` (30), `FG` (50, 1.15), `HUD_World` (60), `UI_Screen` (100), `UI_Modal` (200), `UI_System` (300). Every background/foreground layer has an ambient `ANM-BG-*` loop.
- **Prefabs:** `PF_HUD`, `PF_PowerRing`, `PF_PulseMeter`, `PF_NodeInspector`, `PF_EchoCard`, `PF_HintPanel`, `PF_PausePanel`, `PF_StoryOverlay`, `PF_BacklashModal`, `PF_SolvedCard`, `PF_SettingsPanel`, `PF_EchoArchivePanel`, `PF_ChoiceScreen`, `PF_SystemModal`, `PF_LevelNode`, `PF_Sphere`, `PF_NodeGate`, `PF_LivingCreature`, `PF_Resonator`, `PF_StrikePost`, `PF_ReleaseLever`, `PF_FragileSeal`, `PF_EchoNode`, `PF_PulseRibbon`, `PF_TutorialHand`, `PF_Toast`.
- **Navigation stack:** UI manager maintains modal stack; Back pops top modal before parent; HUD never holds focus while modal open; focus restores to invoking control; selectable controls use explicit navigation.
- **Pooling/unload:** pulse ribbon/particles/status chips pooled per level (32 actors); chapter backgrounds unloaded on scene change; audio clips unload per chapter with 2-clip pre-roll.
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor,Tests}`, `Assets/Prefabs/{UI,Gameplay,VFX}`, `Assets/Scenes`, `Assets/Art/{UI,Characters,Creatures,Objects,Backgrounds,Restoration,VFX,Store}`, `Assets/Audio/{Music,SFX,UI,Resonators,Characters,World}`, `Assets/Data/{Levels,Story,Localization,Config}`, `Assets/Resources/` boot-only, `Assets/Addressables/` chapter groups, `Assets/ThirdParty/`, `Assets/Tests/{EditMode,PlayMode}`.

## 10. UI acceptance criteria

- [x] Every screen, popup and overlay has an ID, layout, elements, states, actions, back behaviour and edge cases (17 screens).
- [x] Every interactive element references an asset ID or typography token; components have full state sets and focus states.
- [x] 2.5D look tokens applied through elevation levels; no final UI element specified as flat unshaded rectangle.
- [x] Every background/foreground/character/button state references real `ANM-*` IDs defined in `animation-audio.md`.
- [x] Reward colour-combo steps wired through `reward-map.md` and `ANM-VFX-010..015`.
- [x] Layout matrix covers 6 resolutions/aspects; keyboard/gamepad focus order and 150% text rules exist; execution `HOLD` until build.
- [x] No colour-only information; photosensitivity limits referenced; sound/animation/analytics IDs resolve in the package.
- [x] First-launch overlay is only optional consent; no ads, purchases, shop or IAP UI exists.
- [x] Back, 300 ms debounce, focus loss and pause rules specified and mapped to `TC-UI-*`.
