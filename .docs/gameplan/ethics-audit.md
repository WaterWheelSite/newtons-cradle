# Ethics Audit — Newton's Cradle: The Last Echo

Owner of the `ETH-<NNN>` audit. Hard rules, `EQ-01..EQ-21`, the Thank You Test and audit rules are owned by `references/ethics.md`; this file records results and concrete evidence, not a second copy of the rules.

Audit date: 2026-12-24 · Preset: **Standard** (full audit) · Auditor: design/QA review · Sign-off owner: Product owner.

**Scope:** every active mechanic (`MECH-001..MECH-012`), every screen/overlay (`SCR-*`), narrative and endings (`STB-*`, `CH-*`, `EPI-*`), analytics (`ANL-*`), accessibility, audio/animation/art, purchase/ad/notification/retention features (all absent), and overall product promise. Runtime/build verification is tracked in `test-notes.md`; no build test result is claimed here. At design stage all rows are **PASS (design)** with **0 open FIX**; final re-audit on release candidate is required at Gate 6.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Overall reward model | `EQ-01` | PASS | `reward-map.md` §1–3: all rewards come from reading, striking, releasing, waking creatures and discovering Echoes; no payment, chance or loot. `reuse-register.csv` and DEC-006 confirm no monetization features. | — | — |
| `ETH-002` | Visual/audio language | `EQ-02` | PASS | `art-assets.md` §1 avoid list forbids gambling/slot imagery; `animation-audio.md` audio direction forbids casino sounds; no multipliers, spins or coin-spend visuals. | — | — |
| `ETH-003` | Timers, countdowns, offers | `EQ-03` | PASS | No store, offers, daily rewards or countdowns exist (`screens-and-ui.md` §1 N/A list). Backlash is a lossless skill/fragile rule (`mechanics.md` §3), not a scarcity offer; previews match rewards. | — | — |
| `ETH-004` | Difficulty and help | `EQ-04` | PASS | No purchases exist. Hints are free unlimited (`mechanics.md` §7); Steady Hand assist is offered after 3 Backlashes at no cost; no difficulty spike built to sell help; four Relax levels and sawtooth curve. | — | — |
| `ETH-005` | Completion access | `EQ-05` | PASS | Premium one-time purchase (ASM-003; DEC-006); no IAP, DLC gate or paid hint. All 24 levels (`LVL-01-01..LVL-04-06`), three endings and Echo Archive included in base game; `release-legal.md` §2 confirms no paywalled content. | — | — |
| `ETH-006` | Copy and tone | `EQ-06` | PASS | `mechanics.md` §8 Backlash copy "The chain rang out — nothing is lost."; retry comfort `DM-013`; `narrative.md` §1 tone has no guilt, scolding, panic or begging; no notifications exist. | — | — |
| `ETH-007` | Streaks / time away | `EQ-07` | PASS | No daily loop, streak, event or offline timer exists (`module-activation.md` Retention N/A; `analytics-privacy.md` §1). Missing a day costs nothing. | — | — |
| `ETH-008` | Session stopping points | `EQ-08` | PASS | `mechanics.md` §1 natural stopping point after each level afterglow; `SCR-SOLVED-01` shows "Progress saved"; `SCR-PAUSE-01` confirms leaving; no forced continuation or trap. | — | — |
| `ETH-009` | Near-miss feedback | `EQ-09` | PASS | Power Ring and inspector show exact pulse/limit previews; any numeric "X from threshold/limit" copy comes from `SYS-003`; no fake percentage, chance or paid outcome; no near-miss prompts on Relax levels. | — | — |
| `ETH-010` | Purchase prompts in play/tutorial/failure | `EQ-10` | PASS | No shop or IAP UI exists; `screens-and-ui.md` §1 inventories 17 screens with no store/purchase screen; `SCR-GAME-01`, `SCR-STORY-01`, `SCR-BACKLASH-01`, `SCR-LEVEL-INTRO-01` contain no purchase path. | — | — |
| `ETH-011` | Ads | `EQ-11` | PASS | `monetization.md` is N/A — premium offline product, no ads of any kind (DEC-006); `screens-and-ui.md` §1 confirms no ad UI. | — | — |
| `ETH-012` | Tutorial ad-free | `EQ-12` | PASS | No ads exist anywhere; tutorial `LVL-01-01..LVL-01-03` has only prompts, hints and Skip (`mechanics.md` §6). | — | — |
| `ETH-013` | Failure/retry screen | `EQ-13` | PASS | `SCR-BACKLASH-01` primary action is Try Again; copy is lossless; Undo/Reset secondary; no ad, purchase prompt or interstitial; `DM-013` uses a gentle descending two-note cue. | — | — |
| `ETH-014` | Rewarded continue-after-fail | `EQ-14` | PASS | No rewarded ads or continue purchase exist; `SCR-BACKLASH-01` has free Try Again, Undo Last Action and Reset Level only. | — | — |
| `ETH-015` | Paid hints | `EQ-15` | PASS | Hints are free and unlimited (`mechanics.md` §7; `SCR-HINT-01` label "Free · Tier 1 of 3"); no hint purchase, no in-play/failure hint prompt; Steady Hand after 3 Backlashes is free. | — | — |
| `ETH-016` | Core mechanics satisfy needs | `EQ-16` | PASS | Every `MECH-001..MECH-012` carries need + principle + evidence strength in `mechanics.md` §9: competence, curiosity, relatedness and calm; needs not targeted listed in `profile.md`. | — | — |
| `ETH-017` | Notifications | `EQ-17` | PASS | No notification system or permissions exist (`module-activation.md` Retention N/A; `screens-and-ui.md` §1). | — | — |
| `ETH-018` | Children and pressure | `EQ-18` | PASS | No ads, IAP, accounts, social features, chat, leaderboards, purchases or external links; no data needed to play; age-appropriate non-violent art (`art-assets.md` §1); consent optional and minimal (`analytics-privacy.md` §1). | — | — |
| `ETH-019` | Accessibility completeness | `EQ-19` | PASS | `accessibility-localization.md` specifies contrast ratios, colourblind patterns, sound-off playthrough, reduced motion, 150% text, keyboard/gamepad, screen-reader bridge, high contrast and flash limits; `test-notes.md` includes `TC-A11Y-001..006` and `TC-LOC-001..002`. | — | — |
| `ETH-020` | Consent gating | `EQ-20` | PASS | `analytics-privacy.md` §1: analytics consent default false, no event before consent, reject as easy as accept, withdrawal in Settings clears queue; no ad consent exists because no ads exist. `SCR-CONSENT-01` equal buttons and Back = Decline. | — | — |
| `ETH-021` | Thank You Test | `EQ-21` | PASS | Player will be glad tomorrow: calm tactile puzzles, fair pulse aha, waking living companions, earned Echoes, clean stops, no spending beyond purchase, no ads/FOMO; to be verified with playtest question `TC-PT-001` (not yet run). | — | — |
| `ETH-022` | Explore & Strike Posts (`MECH-001`) | `EQ-16` | PASS | `mechanics.md` §9: tactile body, low-friction controls, visible posts/arrows; reduced motion and non-colour cues in `accessibility-localization.md`; no timers. | — | — |
| `ETH-023` | Power & momentum (`MECH-002`) | `EQ-16` | PASS | Power Ring previews `P=mass×power` before confirm; exact numbers shown without arithmetic occlusion (`mechanics.md` §3, §9); no punishment for cancelling. | — | — |
| `ETH-024` | Mass quantization (`MECH-003`) | `EQ-16` | PASS | Inspector shows incoming/outgoing pulse and remainder; tutorial teaches equal-mass chain first; quantization introduced with clear display in `03-03`; no hidden penalty. | — | — |
| `ETH-025` | Directional impact (`MECH-004`) | `EQ-16` | PASS | Left/right posts and acceptDirection gates make direction a real choice (`LVL-01-04`, `04-01`); arrows and inspector describe lanes; wrong-direction pulses are gentle `deflect`, not failure. | — | — |
| `ETH-026` | Resonators (`MECH-005`) | `EQ-16` | PASS | Store/release planning with visible charge/capacity and reset to 0; no cost or consumable; undo/backlash recover; no exploitation loop. | — | — |
| `ETH-027` | Living mechanisms (`MECH-006`) | `EQ-16` | PASS | Bird, turtle, giant and heart are invited/woken by motion, have unique animations and story beats, and volunteer their motion onward (`mechanics.md` §4–9; `narrative.md` CH-03); no harm or coercion. | — | — |
| `ETH-028` | Chain reactions and goals (`MECH-007`) | `EQ-16` | PASS | FIFO chains, fan-out and `anyOf` Relax goals give systems-thinking mastery (`mechanics.md` §9); pulse-ribbon timing and Pulse View make chains readable; no timer pressure. | — | — |
| `ETH-029` | Fragile seal / Backlash tone (`MECH-008`) | `EQ-06` | PASS | Copy "The chain rang out — nothing is lost."; no shame, no lost Echo/story, no harsh alarm (`mechanics.md` §8; `DM-013`); Tutorial/Relax never Backlash; Steady Hand offered quietly after 3 Backlashes. | — | — |
| `ETH-030` | Fragile fairness (`MECH-008`) | `EQ-04` | PASS | Fragile limits shown numerically before striking; Backlash only when `P > limit` on enabled levels; lossless snapshot; Steady Hand raises limits +2; no purchase path. Calibrated by `ANL-016`. | — | — |
| `ETH-031` | Hints/undo/reset/assist (`MECH-010`) | `EQ-15` | PASS | Free unlimited solver-derived tiers; unlimited undo; hold-to-reset; assist after 3 Backlashes at no cost; no hint purchase or prompt. | — | — |
| `ETH-032` | Completion, Resonant & Echo Archive (`MECH-009`) | `EQ-16` | PASS | Optional mastery/curiosity only; no currency/leaderboard/score pressure (DEC-008); Archive reveals no spoilers; Living Cradle shows exact missing count. | — | — |
| `ETH-033` | Pulse View & inspection (`MECH-011`) | `EQ-16` | PASS | Read-only overlay with exact numbers and previews reduces arithmetic load; never hides risks; keyboard/gamepad accessible; no cost. | — | — |
| `ETH-034` | Final Motion decision (`MECH-012`) | `EQ-16` | PASS | Three dignified endings; no moral score or "best" label; player can cancel to seek Echoes; Vesper's motive humanized (`narrative.md` §3, §8; `SCR-CHOICE-01`); autonomy-supportive. | — | — |
| `ETH-035` | Relax levels (`LVL-01-06`, `02-05`, `03-05`, `04-04`) | `EQ-04` | PASS | `backlashEnabled=false`, any 2-of-3 goals, no new mechanic, no timer (`levels.md` §1–2); calm/autonomy served; no hint purchase needed. | — | — |
| `ETH-036` | `SCR-SPLASH-01` | `EQ-10` | PASS | Boot splash with logo/loading only; no purchase prompt, ad or consent dark pattern; skip after 0.8 s; reduced-motion fade. | — | — |
| `ETH-037` | `SCR-MENU-01` | `EQ-05` | PASS | Menu actions Continue/New Game/Chapter Select/Echo Theatre/Settings/Consent/Credits/Quit; no store/IAP/paid content entry; entire game reachable. | — | — |
| `ETH-038` | `SCR-CONSENT-01` | `EQ-20` | PASS | Equal Accept/Decline, no preselection, Back = Decline, rejection fully playable, withdrawal in Settings; copy states no personal data/ads (`analytics-privacy.md` §1). | — | — |
| `ETH-039` | `SCR-MAP-01` | `EQ-08` | PASS | Shows next level, Resonant marks and Echo Archive count; no timers/FOMO/purchase entry; locked nodes show unlock condition. | — | — |
| `ETH-040` | `SCR-LEVEL-INTRO-01` | `EQ-03` | PASS | Goal card lists exact goal, spheres/nodes, optional Echo count and Backlash/Relax status; preview matches actual data; no countdown. | — | — |
| `ETH-041` | `SCR-GAME-01` | `EQ-19` | PASS | Non-colour cues for every state; exact numeric previews; sound-off substitutes; reduced-motion replacements; keyboard/gamepad parity; focus loss pauses. | — | — |
| `ETH-042` | `SCR-STORY-01` | `EQ-06` | PASS | Max two short lines, skippable/advanceable at own pace, warm tone, no guilt/shame/purchase prompt; captions are text itself. | — | — |
| `ETH-043` | `SCR-PAUSE-01` | `EQ-08` | PASS | Resume/Restart/Hint/Story Log/Settings/Leave/Quit; leaving confirms if dirty and preserves Echo Archive/story; clean stop. | — | — |
| `ETH-044` | `SCR-HINT-01` | `EQ-15` | PASS | Free unlimited 3-tier hints from solver; no cost/ad/purchase prompt; target described in words and highlight; close anytime. | — | — |
| `ETH-045` | `SCR-BACKLASH-01` | `EQ-13` | PASS | Lossless title/copy; primary Try Again, secondary Undo/Reset; no ad/interstitial/purchase; Back = Try Again; no red flash/shake (`DM-013`). | — | — |
| `ETH-046` | `SCR-SOLVED-01` | `EQ-09` | PASS | Stats exact from domain/save: Backlashes, optional n/m, Resonant condition; "Progress saved" only after successful write; no inflated reward claims (`DM-009`). | — | — |
| `ETH-047` | `SCR-SETTINGS-01` | `EQ-19` | PASS | Independent music/SFX/haptics, text scale 100/125/150, reduced motion, colourblind patterns, high contrast, input preset, tutorial replay, consent, reset; labels + non-colour states. | — | — |
| `ETH-048` | `SCR-ECHO-ARCHIVE-01` | `EQ-16` | PASS | Archive shows discovered vs undiscovered without spoilers; n/12 truthful; Echo Theatre replay never overwrites chosen ending; no currency/leaderboard. | — | — |
| `ETH-049` | `SCR-CHOICE-01` | `EQ-16` | PASS | Three dignified endings; no "best" label/moral score; The Living Cradle locked until exact 12/12 with missing count; Cancel allowed before confirm. | — | — |
| `ETH-050` | `SCR-EPILOGUE-01` | `EQ-06` | PASS | Two-line resolution per ending, each respectful and hopeful; no shaming of primary choices; replay doesn't alter chosen ending unless re-confirmed. | — | — |
| `ETH-051` | `SCR-CREDITS-01` | `EQ-06` | PASS | Credits/licences only; no external links auto-launched, no trackers, no guilt or upsell. | — | — |
| `ETH-052` | `SCR-SYSTEM-01` | `EQ-06` | PASS | Friendly plain-language confirm/error/recovery dialogs; raw error codes never shown; safe default focus on Stay/Cancel; no purchase prompts. | — | — |
| `ETH-053` | Story beats `STB-001..STB-028` | `EQ-06` | PASS | Every beat max two short lines, skippable, replayable, warm; no begging/scolding/guilt/urgency (`narrative.md` §4); high-skip beats reviewed via `ANL-019` without pressure. | — | — |
| `ETH-054` | Cast `CH-01..CH-04` | `EQ-18` | PASS | Nomi, Vesper, Tik and Warden are gentle, non-violent, age-appropriate; Vesper is a friendly protector; Tik is a voluntary companion; no scary/harmful content (`narrative.md` §2). | — | — |
| `ETH-055` | Endings `EPI-001..EPI-003` | `EQ-21` | PASS | Let It Rest, First Light and The Living Cradle are all dignified; third ending earned by optional curiosity, not obedience; no ending shames the player (`narrative.md` §3–4). Playtest checks emotional response. | — | — |
| `ETH-056` | Antagonist framing (Vesper) | `EQ-06` | PASS | Vesper's motive is humanized, no villain caricature/manipulation; story lets both sides speak (`STB-014`, `STB-017`, `STB-020`, `STB-021`, `STB-024`, `STB-026`). | — | — |
| `ETH-057` | Analytics consent and events (`ANL-001..ANL-022`) | `EQ-20` | PASS | All events opt-in, zero before consent, reject equal, withdrawal clears queue, no ad/purchase events; `analytics-privacy.md` §1–2; `TC-ANL-001..003`. | — | — |
| `ETH-058` | Analytics data minimisation | `EQ-18` | PASS | No personal data/location/contacts/device IDs/free text; 22 events only; no ads/behavioural targeting; queue capped and cleared on withdrawal. | — | — |
| `ETH-059` | Warning-sign response | `EQ-21` | PASS | `analytics-privacy.md` §4 explicitly says fix design, never add pressure/ads/grind; all warning thresholds trigger owner-assigned design actions. | — | — |
| `ETH-060` | Animation/audio accessibility (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`) | `EQ-19` | PASS | Every ANM row has reduced-motion alternative; every SFX base has sound-off substitute; haptics default off and never sole feedback; flash limits in `accessibility-localization.md` §4. | — | — |
| `ETH-061` | Reward VFX colour steps (`AST-VFX-001..006`, `ANM-VFX-010..015`) | `EQ-19` | PASS | `reward-map.md` §2: no full-screen white flash, ≤2 pulses/event, <3 flashes/s, non-colour shape/icon/text backups, reduced-motion static replacements, no paid/chance tie. | — | — |
| `ETH-062` | Art content and age-appropriateness (`AST-*`) | `EQ-18` | PASS | `art-assets.md` §1 avoid-list bans gore, horror, gambling, suggestive/real-world religious imagery and existing IP; characters/creatures gentle and non-threatening; Backlash is mechanical only. | — | — |

## Thank You Test statement

> **Would the player be glad tomorrow that they played and that they spent what they spent?** Yes, by design: they leave with a fair personal "aha" about how motion travels, warm memories of Nomi, Tik, Vesper and the Warden, optional Echoes they chose to find rather than were pushed into, and a clean stopping point with no ad, dark pattern, purchase prompt or guilt. Final confirmation requires real playtest evidence (`TC-PT-001`, `OQ-004`); no runtime result is claimed here.

## Audit summary

| Metric | Value |
|---|---|
| Rows audited | 62 (`ETH-001..ETH-062`) |
| Questions covered | `EQ-01..EQ-21`, all checked |
| Rows PASS | 62 |
| Rows FIX / open FIX | 0 |
| Ads / IAP / purchase placements | 0 (N/A) |
| Notification / retention features | 0 (N/A) |
| Build/runtime re-audit | `HOLD — verification pending` until Gate 6 on release candidate |

**Re-audit rule:** re-run this audit whenever a mechanic, screen, narrative beat, ending, consent flow, analytics event or asset change lands. Any future change introducing ads, IAP, notifications, streaks, timed events or purchases requires a new module package and a fresh full audit before implementation.
