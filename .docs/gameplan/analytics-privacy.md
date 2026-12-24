# Analytics and Privacy — Opt-in, Minimal, PII-free

Owner of event schema, consent gating, KPI definitions, warning-sign decision rules, technical health and experiment safeguards. Legal disclosure/data inventory live in `release-legal.md` §5; platform services sit behind interfaces per `technical-plan.md`; ethics rules live in `references/ethics.md` (rules 13–14). Analytics is active only for optional tuning and playtest evidence; there are no ads, purchases, user accounts, cloud services or live operations.

## 1. Principles and privacy

- **Opt-in only.** `analyticsConsent` defaults to **false**. No event is sent, persisted or queued before explicit acceptance on `SCR-CONSENT-01`. Declining is visually identical in weight to accepting and leaves the whole game playable. Withdrawal in Settings clears pending queue.
- **Minimal schema.** Exactly 22 events answer stated design questions. No personal data, precise location, contacts, account identifiers, IP-based profiling, advertising IDs, free text, device fingerprints, file paths or tokens are collected.
- **No ads, no purchases, no cross-app tracking.** No ad personalisation SDK, no purchase events, no third-party trackers. Event wrapper is vendor-neutral and routes through abstract `IAnalytics` (`SYS-013`).
- **Offline-first queue.** Events carry a random per-session `session_id` (not persisted across restarts) and per-event dedupe key. Queue cap **100** events; when full, drop oldest; queue persists only if consent is true; withdrawal or consent false clears it immediately. Sending is best-effort and never affects play.
- **PII-free logs.** Errors logged as sanitized `error_key` + `screen_id` + build version only; no stack paths, usernames or save contents. Diagnostics log rotates at 1 MB.
- **Healthy engagement, not pressure.** Retention metrics are observed for learning, never converted into streaks, notifications, ads or pressure. If warning signs appear, fix the design; never add pressure, ads or grind.
- **Child safety.** No behavioural advertising, accounts, social features, purchase prompts or unnecessary data. Same minimal opt-in schema for all players; if age-rating review changes child-directed status, analytics may be disabled entirely and only local playtests used.

## 2. Event schema

Names are `snake_case`, version `1`, documented below. Wrapper validates event name/version/parameter types before queuing; unknown fields dropped. Consent categories `Analytics` and `Technical` are both gated by the single optional analytics consent; `Consent` denotes the local consent transition event only sent after consent is granted.

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App launch to Main Menu when consent already true; first launch after accepting consent queues one `app_open`. | `build_version: string, required`; `locale: string, required`; `save_present: bool, required`; `first_run: bool, required` | Analytics | Yes | `app_open:<session_id>:<launch_index>` | Technical health and onboarding start. |
| `ANL-002` | `session_start` | 1 | Entering Main Menu from splash/reload; not re-fired for overlay returns. | `session_id: string, required`; `entry_screen: string, required`; `consent_state: bool, required` | Analytics | Yes | `session_start:<session_id>` | Session length and flow. |
| `ANL-003` | `session_end` | 1 | App closes/returns to desktop, or focus loss ends session after 60 s pause. | `session_id: string, required`; `duration_ms: int, required`; `end_reason: string, required` (`level_complete`, `user_quit`, `app_backgrounded`, `error`); `levels_completed: int, required`; `screen_id: string, required` | Analytics | Yes | `session_end:<session_id>` | Session health; detect unusually long sessions with fatigue. |
| `ANL-004` | `consent_changed` | 1 | User accepts consent (sent); decline stored locally only and not sent. | `granted: bool, required`; `source: string, required` (`first_launch`, `settings`, `withdrawal`) | Consent | Yes | `consent_changed:<session_id>:<sequence>` | Audit consent changes; opt-in rate without pressure. |
| `ANL-005` | `tutorial_step` | 1 | Tutorial prompt shown/completed/wrong_input in `LVL-01-01..03`. | `tutorial_id: string, required`; `step_id: string, required`; `step_state: string, required` (`shown`, `completed`, `wrong_input`) | Analytics | Yes | `tutorial_step:<session_id>:<tutorial_id>:<step_id>:<step_state>` | Locate tutorial confusion points. |
| `ANL-006` | `tutorial_complete` | 1 | Tutorial flag set (completed or skipped) after `LVL-01-03` or Skip Tutorial. | `completed: bool, required`; `skipped: bool, required`; `duration_ms: int, required` | Analytics | Yes | `tutorial_complete:<session_id>` | Onboarding funnel; target completion ≥85%. |
| `ANL-007` | `level_start` | 1 | `SCR-GAME-01` becomes playable (`Explore` entered). | `level_id: string, required`; `tier: string, required`; `type: string, required`; `attempt_index: int, required`; `from_retry: bool, required` | Analytics | Yes | `level_start:<session_id>:<level_id>:<attempt_index>` | Level funnel, first-attempt rate, quit points. |
| `ANL-008` | `level_solved` | 1 | `Solved` fires and save succeeds. | `level_id: string, required`; `duration_ms: int, required`; `backlashes: int, required`; `hints_used: int, required`; `resets: int, required`; `optional_found: int, required`; `optional_total: int, required`; `resonant: bool, required`; `assist_used: bool, required` | Analytics | Yes | `level_solved:<session_id>:<level_id>:<attempt_index>` | Difficulty, hint dependency, Echo engagement. |
| `ANL-009` | `level_quit` | 1 | `Leave to Map` confirmed or app closes while level in progress and not Solved. | `level_id: string, required`; `duration_ms: int, required`; `resets: int, required`; `undo_count: int, required`; `solved: bool (false), required` | Analytics | Yes | `level_quit:<session_id>:<level_id>:<entry_sequence>` | Identify high-abandonment levels; never used to pressure. |
| `ANL-010` | `pulse_strike` | 1 | A strike action resolves without error (including Backlash resolution). | `level_id: string, required`; `sphere_id: string, required`; `direction: string, required` (`L`/`R`); `power: int, required 1..3`; `emitted_pulse: int, required 1..9`; `outcome: string, required` (`solved`, `progress`, `no_effect`, `backlash`) | Analytics | Yes | `pulse_strike:<session_id>:<level_id>:<attempt_index>:<sequence>` | Check power/direction comprehension and outcome distribution. |
| `ANL-011` | `resonance_released` | 1 | Resonance release action resolves. | `level_id: string, required`; `node_id: string, required`; `charge: int, required 1..12`; `outcome: string, required` (`solved`, `progress`, `no_effect`, `backlash`) | Analytics | Yes | `resonance_released:<session_id>:<level_id>:<sequence>` | Check resonator planning and pain points. |
| `ANL-012` | `echo_activated` | 1 | Optional Echo node becomes active for the first time in the save. | `level_id: string, required`; `echo_id: string, required` (`ECHO-001..012`); `optional_total: int, required 0..12` | Analytics | Yes | `echo_activated:<session_id>:<echo_id>` | Echo Archive discovery; never used to pressure completion. |
| `ANL-013` | `hint_used` | 1 | Hint panel opens or Next Tier pressed. | `level_id: string, required`; `tier: int, required 1..3`; `context: string, required` (`explore`, `strike`, `pulse_view`, `pause`, `cycle`); `node_id: string, optional` | Analytics | Yes | `hint_used:<session_id>:<level_id>:<tier>:<entry_sequence>` | Clarity/fairness; target hint rate ≤40% of attempts. |
| `ANL-014` | `undo_used` | 1 | Undo applies a previous snapshot. | `level_id: string, required`; `history_depth_after: int, required`; `last_action_type: string, required` (`strike`, `release`) | Analytics | Yes | `undo_used:<session_id>:<level_id>:<sequence>` | Friction signal; high undo can indicate unclear feedback. |
| `ANL-015` | `reset_used` | 1 | Reset or Restart confirmed. | `level_id: string, required`; `moves_since_start: int, required`; `resets_in_attempt: int, required` | Analytics | Yes | `reset_used:<session_id>:<level_id>:<resets_in_attempt>` | Frustration/difficulty signal. |
| `ANL-016` | `backlash_occurred` | 1 | Fragile limit exceeded and `SCR-BACKLASH-01` opens. | `level_id: string, required`; `node_id: string, required`; `pulse: int, required`; `fragile_limit: int, required`; `attempt_backlash_index: int, required` | Analytics | Yes | `backlash_occurred:<session_id>:<level_id>:<attempt_backlash_index>` | Tune fragile limits/assist; target Backlash rate ≤30% of attempts. |
| `ANL-017` | `assist_offered` | 1 | Steady Hand card shown after 3 Backlashes on same level in session. | `level_id: string, required`; `backlash_count: int, required (3)` | Analytics | Yes | `assist_offered:<session_id>:<level_id>:<offer_index>` | Check assist reach and fairness. |
| `ANL-018` | `assist_used` | 1 | Player accepts or declines Steady Hand. | `level_id: string, required`; `accepted: bool, required`; `backlash_count: int, required` | Analytics | Yes | `assist_used:<session_id>:<level_id>:<offer_index>` | Understand whether assist helps or signals unfairness. |
| `ANL-019` | `story_beat` | 1 | Story beat advanced to last line, skipped, or replayed; epilogues included as `beat_id=EPI-*`. | `beat_id: string, required`; `skipped: bool, required`; `replay: bool, required`; `level_id: string, optional` | Analytics | Yes | `story_beat:<session_id>:<beat_id>:<replay>:<entry_sequence>` | Pacing/skip rate; high skip flags copy length/clarity. |
| `ANL-020` | `setting_changed` | 1 | Any Settings control changes (debounced 500 ms). | `setting_key: string, required`; `value_bucket: string, required`; `screen_id: string, required` | Analytics | Yes | `setting_changed:<session_id>:<setting_key>:<value_bucket>:<minute_bucket>` | Accessibility adoption (reduced motion, text scale, patterns, contrast, volumes) without sensitive values. |
| `ANL-021` | `ending_chosen` | 1 | Final ending confirmed on `SCR-CHOICE-01`. | `ending_id: string, required` (`ENDING-01`/`02`/`03`); `optional_found: int, required 0..12`; `attempts_finale: int, required` | Analytics | Yes | `ending_chosen:<session_id>:<ending_id>` | Ending distribution and Living Cradle gate clarity; no moral ranking. |
| `ANL-022` | `technical_health` | 1 | Handled error modal/save failure OR 60 s gameplay perf sample (QA/playtest builds; release sampling optional, consent-gated). | `event_type: string, required` (`error`/`perf`); `error_key: string, optional`; `screen_id: string, optional`; `level_id: string, optional`; `avg_fps_bucket: string, optional`; `p95_frame_ms_bucket: string, optional`; `memory_mb_bucket: string, optional`; `build_version: string, required` | Technical | Yes | `technical_health:<session_id>:<event_type>:<key_or_sample_index>` | Stability, save health and performance distribution; no PII/paths or device identifiers. |

**Funnel coverage:** onboarding `ANL-001/002/005/006/007/008`; level funnel `ANL-007/008/009/010/011/013..018`; engagement `ANL-003/012/019`; fairness/frustration `ANL-005/009/013..018`; finale `ANL-012/021`; technical health `ANL-022`; consent `ANL-004`. Ad and purchase funnels are `N/A — no ads, IAP, subscriptions or live ops (DEC-006)`.

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values; validate in prototype, vertical slice and soft launch. Small/convenience samples never prove statistical confidence; report sample size and limitations.

| KPI | Formula | Window / segment | Target (`ASM`) | Use |
|---|---|---|---|---|
| Tutorial completion | sessions with `tutorial_complete` where `completed=true` and `skipped=false`, divided by sessions with first `level_start` for `LVL-01-01` | First session | ≥85% | Onboarding clarity. |
| Tutorial skip rate | `tutorial_complete` with `skipped=true` / all `tutorial_complete` | First session | ≤20% | Detects long/confusing tutorial; skip allowed but high skip signals friction. |
| First-attempt solve rate (per level) | `level_solved` with `attempt_index=1` / `level_start` with `attempt_index=1` | Per level | Tutorial ≥85%; Easy ≥80%; Medium 60–75%; Hard 50–65%; Expert 45–55%; Relax ≥85% | Difficulty curve calibration. |
| Level abandon rate | `level_quit` / unique `level_start` attempts | Per level | ≤15% non-Relax; warning >25% | Find unfair/confusing levels; fix design, never pressure. |
| Backlash rate | attempts with ≥1 `backlash_occurred` / `level_start` attempts | Backlash-enabled levels | ≤30% (warning >40%) | Tune fragile limits/assist. |
| Hint usage rate | attempts with ≥1 `hint_used` / `level_start` attempts | Per level | ≤40% (warning >60%) | Check rule clarity and hint quality. |
| Assist acceptance | `assist_used.accepted=true` / `assist_offered` | Per level | 25–50% (warning offers >15% of attempts) | Verify assist helpful without becoming default path. |
| Strike prediction accuracy (playtest) | correct predicted pulse answers / prediction prompts | Prototype/vertical slice | ≥80% after tutorial (`ASM-023`) | Mental-model clarity; not in production telemetry. |
| Session length | median of `session_end.duration_ms` | First week | 20–35 min; warning >60 min with fatigue feedback | Pacing; no forced length target. |
| Chapter continuation | sessions with `level_start` chapter N+1 / sessions with `level_solved` last level of chapter N | First week | ≥70% soft-launch gate | Story pull and chapter-end clarity. |
| Echo discovery | median `optional_found` at `ending_chosen` / 12 | Finale | 35–70%; all-12 rate observed separately | Whether Echoes are inviting, not compulsory. |
| Ending distribution | count `ending_chosen` by `ending_id` | Finale | Observe; no target ranking | Confirm all choices feel available and Living Cradle gate is clear. |
| Crash-free sessions | sessions without abnormal exit or `technical_health` error / all sessions | Rolling 7 days | ≥99.5% | Release gate; P0 blocker if below. |
| Save failure rate | sessions with save-related `technical_health.error_key` / all sessions | Rolling 7 days | ≤0.1% (0 during QA gate) | Save reliability. |
| Performance health | `technical_health` perf samples with p95 frame-time bucket ≤22 ms on min-spec | Per build/device class | ≥90% of samples | Performance budget validation. |
| Consent opt-in rate | accepted consents / consent screens shown | First launch | Observe only; never optimise with pressure | Understand sample bias; no incentive/gate. |

## 4. Warning-sign decision rules

| KPI / signal | Warning threshold (`ASM`) | Likely cause | Design action | Owner | Review cadence |
|---|---|---|---|---|---|
| Tutorial completion | <70% or wrong-input `tutorial_step` >2 per session | Prompt timing, unclear post/strike, control confusion | Simplify prompt, strengthen highlight/arrow, add device glyph, re-test | Game designer + UI | Per playtest/build |
| Level abandon rate | >25% on non-Relax level | Unclear network, too many nodes, Backlash anxiety | Improve preview/inspector, simplify, adjust fragile limits, add relief variant | Level designer | Weekly during content/soft launch |
| Backlash rate | >40% on a level | Fragile limit too tight or warnings invisible | Raise fragile limit, surface selected-lane warning earlier, re-run solver/playtest | Game designer | Weekly |
| Hint usage | >60% on a level | Rule not readable or solution non-obvious | Improve HUD/number labels, add worked prompt, simplify level | Game designer + UI | Weekly |
| Assist offered | >15% of attempts on a level | Level unfair or difficulty spike | Redesign level/lower load; never sell help | Level designer | Weekly |
| Strike prediction accuracy | <70% in prototype | Preview math unclear or too many numbers | Simplify Power Ring preview, add worked example, test | Game designer | Prototype/vertical slice |
| Chapter continuation | <55% at chapter boundary | Story beat pacing or chapter closure unclear | Improve chapter closer, show truthful next preview, check save/transition | Narrative designer | Soft launch |
| Echo discovery | Median <2/12 at finale | Echo nodes too hidden or counterintuitive | Make Echo markers/ribbons clearer; no forced grind | Level designer | Soft launch |
| Session length + satisfaction | Median >60 min with fatigue | Sections too long/no stopping point | Strengthen closure/save messaging, split levels | Game designer | Playtest/soft launch |
| Crash-free sessions | <99.5% | Code/asset/save defect | Stop release, fix P0, hotfix, verify | Technical lead | Per build/daily launch |
| Save failures | Any reproducible failure or rate >0.1% | Disk write/corruption/migration bug | Block release; fix; test backups | Technical lead | Per build/daily |
| Performance p95 | >22 ms on min-spec >10% samples | Background/particles/audio over budget | Reduce effects/quality tier, pool, re-profile | Technical lead | Per build/weekly |
| Consent opt-in | <15% after 2 weeks | Consent copy unclear | Clarify purpose/value; never gate play or incentivise | Producer | Monthly |
| Reviews/feedback | Negative mentions of unfairness, ads, greed, bugs >5% of new reviews | Design/quality issue | Fix root cause; no added monetisation/pressure | Producer + designer | Weekly launch/monthly after |

Always fix the design first. Never respond with more pressure, ads, grind, notifications or manipulative copy.

## 5. Technical health, experimentation and safeguards

- **Technical events:** `ANL-022 technical_health` covers handled errors/save failures and perf samples (startup/level load buckets, FPS/frame-time/memory buckets). Logs sanitized; no full paths, usernames, tokens or save content.
- **Sampling:** QA/playtest builds sample perf every 60 s; release sampling optional and consent-gated. Queue drops counted locally and reported only as count bucket.
- **Feature flags / kill switches:** offline product, content versioned in build; runtime flags only for QA (debug menu, stripped from release). No remote config, ad switch, event switch or content server exists. If future updates add optional telemetry, local `analyticsEnabled` kill switch defaults false when config missing.
- **A/B tests:** only presentation, tutorial wording, hint wording or reward presentation within ethical guardrails. No tests of manipulative pressure, pay-to-win, hidden costs, fake urgency, consent dark patterns or variable paid rewards. Each test pre-registers sample size, primary metric, guardrail metrics and rollback rule; results go to Decision Log. No A/B tests planned before release.
- **Playtest measurement:** moderated prototype/vertical-slice sessions follow `test-notes.md` §5–§6; telemetry is supplementary, not substitute for observed comprehension and Thank You Test.
- **Retention/deletion:** collector retains event rows **90 days** (`ASM`; confirm in privacy policy) then deletes; no persistent user identifier so deletion-by-session is immediate via support if session ID supplied. Local queue/consent cleared on withdrawal; uninstall removes local files. Data inventory in `release-legal.md` §5.

## 6. Acceptance criteria

- [x] Event schema covers required tracking (sessions, tutorial, level start/win/quit, hints, strikes/releases, Backlash, settings, consent, technical health) with version, parameters, consent category, offline rule, dedupe key and purpose; 22 events `ANL-001..ANL-022`.
- [x] No event fires before required consent; reject as easy as accept and play unchanged; withdrawal clears queue and stops future events.
- [x] Event names are `snake_case`, versioned and routed through abstract wrapper; no vendor named.
- [x] Funnels/KPIs have formulas, `ASM` targets and decision rules.
- [x] Technical health events and log sanitization specified.
- [x] Experiments have guardrails/rollback; no manipulative tests permitted.
- [x] Warning-sign rule explicit: fix design, not pressure/ads.
- [ ] Build/consent execution evidence pending (`HOLD — verification pending`; `TC-ANL-001..003`).
