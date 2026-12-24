# Narrative and World — Newton's Cradle: The Last Echo

Owner of premise, world rules, cast, story arc, 28 skippable beats, mystery boxes, restoration milestones, ending epilogues, narrative state and validation. Level mechanics and data are owned by `mechanics.md`, `simulation.md` and `levels.md`; visual/audio IDs by `art-assets.md` and `animation-audio.md`.

## 1. Premise, player role, tone and world rules

- **Premise:** Resonance is a world where every creature and object carries **Motion**, an energy that can pass between bodies without being destroyed. Long ago an ancient civilization built enormous interconnected mechanical structures to share movement across the world. One day, all movement stopped: machines froze, rivers stopped, creatures became motionless and the civilization became a silent museum.
- **Player role:** Nomi, a tiny mechanical creature with a single moving sphere inside his body. His accidental strike on an ancient metal sphere creates the first motion in centuries and travels through the machinery, awakening a forgotten world. Nomi discovers he can transfer motion between objects, creatures and machines.
- **Inciting incident:** Nomi wakes in the abandoned Quiet Workshop, bumps an old bearing sphere, and sees a pulse travel farther than he expected. He follows the pulse outward through Mossbell Reach toward the Long Ring and the First Cradle.
- **Midpoint reveal:** In the Long Ring, Nomi meets Vesper, the Last Hushkeeper, and learns that the civilization did not simply freeze by accident. The **Endless Reaction** — a cascade in which a single push became a thousand impacts — nearly tore the world apart. Vesper and the old Hushkeepers deliberately stopped the First Cradle to save everyone. Their silence was an act of care, not cruelty.
- **Final question:** At the First Cradle, Nomi must decide whether to let the world rest, restart all movement knowing the first impact could awaken something dangerous (the Warden and the old cascade), or — with all twelve optional Echoes — set a measured cadence that wakes the world without the Endless Reaction.
- **Tone:** warm, tactile, quietly wondrous, gently funny through Nomi's curiosity and Tik's enthusiasm; no villains, gore, horror, cruelty, humiliation or cynicism. Vesper is kind, tired and protective; all three endings treat the choice with dignity.
- **World rules (narrative):**
  1. **Motion is shared.** Every object and creature carries motion; striking a sphere passes momentum onward. Nothing in Resonance moves alone.
  2. **Mass shapes a pulse.** Light spheres carry little momentum easily; heavy spheres carry more but need more motion to move; every body changes the motion that passes through it.
  3. **Living things have their own rhythms.** A bird needs two beats, a turtle four, a giant six; waking them adds their own motion to the chain rather than merely opening a door.
  4. **Resonance remembers.** Resonators can hold motion and release it later; the Echo Archive holds twelve gentle echoes of the old world.
  5. **The First Cradle is one enormous Newton's cradle.** All regional mechanisms are part of a world-spanning transmission; stopping the Cradle froze every local line.
  6. **Care can be still or moving.** The story never says movement is always good or stillness always bad; it asks what rhythm lets life continue safely together.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Nomi** | Player character; tiny mechanical creature with one moving sphere inside | **Want:** wake the world and keep every bell ringing. **Flaw:** believes more force and more motion are always better; acts before weighing where an impact lands. **Change:** learns measured cadence, direction and care; that the smallest motion can be chosen well. | Curious, eager, brave, literal-minded, funny; asks "what happens if…" and then tries it. Uses he/him per user brief. | 0.75 m tall; rounded copper-and-glass body with a visible amber sphere floating in a circular chest window; single large lens eye; two short magnetic hands; spring-wound tail; little brass feet. | Core sphere spins faster when he is excited; taps his own chest to "listen" to a rhythm before a hard choice. | `SFX-CHAR-001-*` (wordless chirps, glass ticks, core hum); `MOTIF-NOMI` celesta/glockenspiel. |
| `CH-02` | **Vesper** | The Last Hushkeeper; clockwork engineer who stopped the First Cradle; friendly antagonist and truth-teller | **Want:** keep Resonance still and safe from another Endless Reaction. **Flaw:** equates silence with peace and believes the world cannot be trusted with motion. **Change:** learns that a bounded, shared cadence can be safer than total stillness. | Warm, wry, tired, patient, protective; speaks like a watchmaker explaining a delicate mechanism; never cruel. | Tall human-shaped clockwork engineer in a slate-blue long coat with brass epaulettes, silver-streaked hair, a tuning-fork staff and a large wind-up key hanging at her belt. | Turns the tuning-fork staff once before speaking; closes her eyes when listening to a distant bell. | `SFX-CHAR-002-*` (soft voice-like hum, tuning-fork chime); `MOTIF-VESPER` low strings/cello. |
| `CH-03` | **Tik** | Clockwork bird; living mechanism and companion; first creature Nomi wakes | **Want:** fly to the high perch and see the whole world move again. **Flaw:** rushes at full speed and overshoots his target. **Change:** learns rhythm and patience; that a smaller, timed wingbeat lands better than a frantic one. | Bright, chatty, dramatic, affectionate, easily amazed; narrates his own flights. Uses they/them. | Small brass songbird with a cracked glass wing, a tiny bell in his chest, teal enamel feather plates and a glowing amber eye. | Hops twice before each wingbeat; tilts head when listening to a resonator. | `SFX-CHAR-003-*` (three-note chirp, wing clicks, bell trill); `MOTIF-TIK` flute-like synth and glockenspiel. |
| `CH-04` | **The Warden of the First Cradle** | Ancient colossal guardian wrapped around the original Newton's cradle; final gate and keeper | **Want:** keep the First Cradle still so its first sphere never falls into another Endless Reaction. **Flaw:** fears its own heartbeat and mistakes stillness for safety. **Change:** trusts Nomi to set a gentle cadence and lets its heart beat in time with the world. | Slow, grave, gentle, sorrowful, concise; speaks in short measured lines; protective rather than menacing. Uses they/them. | 4 m seated brass-and-stone automaton with two sphere-pan eyes, a small Newton's cradle visible inside its ribcage, moss and tiny bell-chains on its shoulders, a crown of dormant gears. | Pauses one full second before answering; its chest cradle clicks softly when it listens. | `SFX-CHAR-004-*` (deep bell, slow gear sigh, stone resonance); `MOTIF-WARDEN` low strings and celesta. |

No other named speaking characters are required. The ancient civilization and Hushkeepers appear through inscriptions, recordings and the Long Ring environment, not as additional named cast. The frozen turtle, giant and heart are living mechanisms with expressive wordless vocalisations but no `CH` speaking IDs.

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001` | Hook: the silent world | New game opening / `CHAP-01` | Chapter 1 map loads in cool grey-teal; every bell hangs still; one tiny amber light (Nomi's core) flickers on. | Wonder + gentle unease; establish the frozen world and Nomi's small light. |
| `STB-002` | The first answer | After `LVL-01-01` | `RESTORE-01A` one workshop lamp warms; a single gear ticks behind the wall. | First competence; the world answers Nomi. |
| `STB-003` | Heavy thoughts | After `LVL-01-02` | `RESTORE-01B` workshop window opens, a row of gear teeth turns, dust floats in warm light. | Delight in a simple rule; mass as a felt idea. |
| `STB-004` | Nothing moves alone | After `LVL-01-03` | A pulse ribbon runs along the workshop shafts and lights three small bells in sequence. | Chain-reaction wonder; thesis of the game. |
| `STB-005` | A choice of direction | After `LVL-01-04` | The workshop's forked rail glows both ways; a small signpost turns toward the garden door. | Agency; every impact has a destination. |
| `STB-006` | The jar that waits | After `LVL-01-05` | `RESTORE-02` the workshop's observatory rail rises; wind-chimes swing; a pale sunrise stripe enters the sky. | Patience rewarded; motion can be saved for the right moment. |
| `STB-007` | A voice in the workshop | After `LVL-01-06` (chapter close) | A brass recording horn turns; Vesper's recorded warning plays; chapter card unlocks `CHAP-02`. | Closure plus foreshadowing; someone stopped this on purpose. |
| `STB-008` | Into the sleeping garden | Before `LVL-02-01` / `CHAP-02` | Chapter 2 map loads: grey-green Mossbell Reach, frozen birds mid-air, tilted bells, dew suspended on leaves. | Arrival wonder; the frozen world is full of paused life. |
| `STB-009` | Tik wakes | After `LVL-02-01` | Tik's glass wing catches light; a perch lamp warms; small feathers (brass leaves) drift. | Joy/relatedness; first living friend. |
| `STB-010` | The patient shell | After `LVL-02-02` | `RESTORE-03` moss blooms on the turtle shell, frozen garden stream begins to drip, first blossom opens. | Tenderness; living things can store and pass motion. |
| `STB-011` | A giant's hand | After `LVL-02-03` | Giant's stone fingers lift; two garden gates open; hanging lanterns along the path light one by one. | Scale/awe; a small push wakes a huge gentle being. |
| `STB-012` | The heart remembers | After `LVL-02-04` | `RESTORE-04` a tall heart-window glows amber; a dry fountain begins to flow; petals drift upward. | Emotional payoff; a whole village remembers how to move. |
| `STB-013` | The orchard listens | After `LVL-02-05` | Orchard chimes sway; a path of warm stepping stones appears toward the garden gate. | Calm before the reveal; the world feels alive again. |
| `STB-014` | The Hushkeeper shows herself | After `LVL-02-06` (chapter close) | Vesper appears on the garden wall with her tuning-fork staff; a violet-threaded path points to the Long Ring; chapter card unlocks `CHAP-03`. | Friendly confrontation; reframe "someone stopped it" as "someone is protecting us". |
| `STB-015` | The Long Ring | Before `LVL-03-01` / `CHAP-03` | Chapter 3 map loads: a vast amber-grey hall of giant suspended spheres and ringing rails, dust hanging still. | Mystery and scale; a place built for enormous motion. |
| `STB-016` | Enough is not more | After `LVL-03-01` | `RESTORE-05` Long Ring braziers glow warm; a cracked bell in the floor glows amber; dust shifts. | Caution; the first fracture teaches restraint. |
| `STB-017` | The Endless Reaction | After `LVL-03-02` | A wall mural lights up showing thousands of domino-like spheres piling into a wave; Vesper's silhouette at the switch. | Historical reframe; the freeze was a rescue, not a theft. |
| `STB-018` | Too much motion | After `LVL-03-03` | The hall's shafts show a slowed memory of pulses racing through every lane, then stopping at a sealed gate. | Understanding; force without measure is the danger. |
| `STB-019` | The echo chamber | After `LVL-03-04` | `RESTORE-06` lanterns in the Echo Chamber light; resonator rings turn slowly; a gold floor line leads onward. | Reflection; motion can be held and returned. |
| `STB-020` | The Hushkeeper's reason | After `LVL-03-05` | A quiet side gallery opens; Vesper stands beside a stopped fountain; a tiny bell on her staff rings once. | Breather; Vesper's care is fully human. |
| `STB-021` | The first impact comes home | After `LVL-03-06` (midpoint chapter close) | The giant's wake triggers a wave across the Long Ring; a single glowing thread arcs toward the First Cradle; chapter card unlocks `CHAP-04`. | Midpoint twist; Nomi's first small strike is now part of a world-sized consequence. |
| `STB-022` | The First Cradle | Before `LVL-04-01` / `CHAP-04` | Chapter 4 map loads: the original Cradle hangs above a dawn cloud sea, its giant first sphere held still by giant brass clamps. | Awe and quiet; arrival at the heart of the world. |
| `STB-023` | The open gate | After `LVL-04-01` | One clamp on the First Cradle eases open; a second ring turns; warm light spills onto the map table. | Choice and direction; movement is not only speed. |
| `STB-024` | The Warden's fear | After `LVL-04-02` | The Warden's sphere-pan eyes open a slit; its chest cradle clicks once; Vesper lays a hand on its stone shoulder. | Empathy for the guardian; fear of one's own heartbeat. |
| `STB-025` | The choir wakes | After `LVL-04-03` | The chamber lights warm, and Tik flies a loop around the three living mechanisms, who keep time together. | Hope; bird, turtle and giant move as a community. |
| `STB-026` | Stillness and cadence | After `LVL-04-04` | Orchard terrace above the clouds blooms in pale gold; Vesper and Nomi sit on the rail; petals fall in a slow measured rhythm. | Reconciliation and calm before the choice. |
| `STB-027` | Twelve echoes | After `LVL-04-05` | `RESTORE-07` the outer rings of the First Cradle glow gold; the cartographer's map table shows twelve Echo lights; the Warden opens both pan-eyes. | Reward curiosity; a better way is possible. |
| `STB-028` | The cradle waits | After `LVL-04-06` solved, before `SCR-CHOICE-01` | `RESTORE-08` all four regions connect by a gentle golden ribbon; dawn fills the cradle chamber; choice cards appear. | Agency; calm, solemn warmth before the final decision. |
| `EPI-001` | Epilogue — Let It Rest | After choosing `ENDING-01` | Shared epilogue set with variant final card: Nomi lets the Cradle settle into stillness; the workshop keeps one small sphere moving as a promise; the world rests, listening. | Dignity of caution; peace in stillness. |
| `EPI-002` | Epilogue — First Light | After choosing `ENDING-02` | Shared epilogue set with variant final card: Nomi strikes the first sphere at full force; motion races across Resonance; the world wakes in a bright, wild cascade and something vast opens its eyes. | Dignity of hope and risk; the world moves again, consequences unknown. |
| `EPI-003` | Epilogue — The Living Cradle | After choosing `ENDING-03` (requires 12/12 Echoes) | Shared epilogue set with variant final card: Nomi releases the twelve echoes as a measured cadence; the Warden breathes in time; every creature moves and no motion is alone. | Earned synthesis; community, rhythm and shared responsibility. |

There are 28 numbered story beats `STB-001..STB-028` plus three epilogue cards `EPI-001..EPI-003`; `EPI-*` are endings, not counted in the 28 skippable beats, and are replayable from Echo Theatre after first viewing. Note: `STB-025` warms the living-mechanism chamber lights; `RESTORE-07` is the First Cradle gold-ring restoration after `LVL-04-05` as mapped in §6.

## 4. Story delivery table (28 beats, exact text, max two short lines)

Every beat is **skippable** (CTRL-11) and replayable from Story Log / Echo Theatre (REQ-031); skipping marks the beat seen and never skips a mechanical node activation. Two lines maximum per beat, each English line ≤72 characters for 150% text safety. Text is stored under localization keys `story.<STB-ID>.line1` and `.line2`; the table shows English source values.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-MENU-01` → New Game intro / `SCR-MAP-01` | Nomi / Nomi | "In Resonance, motion once passed from hand to hand like breath." / "Then every bell went still, and the silence was called peace." | Yes | Hook; wonder + unease | Before Tutorial; no difficulty. |
| `STB-002` | After `LVL-01-01` | Nomi / Nomi | "I moved. Something inside me moved." / "And the old sphere answered." | Yes | First competence | After easiest tutorial; warm. |
| `STB-003` | After `LVL-01-02` | Nomi / Nomi | "The heavier the sphere, the louder the answer." / "Maybe every impact is a sentence." | Yes | Mass insight | After heavy-sphere tutorial. |
| `STB-004` | After `LVL-01-03` | Nomi / Nomi | "One strike, all the way down the line." / "Nothing in this world moves alone." | Yes | Chain wonder; thesis | After chain tutorial. |
| `STB-005` | After `LVL-01-04` | Nomi / Nomi | "Left or right changes where the story goes." / "I have to choose where my movement lands." | Yes | Direction and agency | After directional fork. |
| `STB-006` | After `LVL-01-05` | Nomi / Nomi | "The jar kept the echo for later." / "Motion can wait. It does not have to vanish." | Yes | Patience insight | After resonance tutorial. |
| `STB-007` | After `LVL-01-06` (chapter close) | Vesper (recording) / Nomi | "If you are hearing this, something has moved." / "Please, be careful what you wake." | Yes | Chapter closure + foreshadow | After Relax level; low pressure. |
| `STB-008` | Before `LVL-02-01` (`SCR-MAP-01` Chapter 2 state) | Nomi / Nomi | "The workshop is behind me. The garden is still." / "Somewhere ahead, something is listening." | Yes | Arrival; quiet anticipation | Before living-mechanism intro; gentle. |
| `STB-009` | After `LVL-02-01` | Tik / Nomi | "Oh! A beat! I had forgotten my wings." / "You were asleep, not broken." | Yes | Joy; relatedness | After bird wake; warm. |
| `STB-010` | After `LVL-02-02` | Nomi / Nomi | "The turtle carried my knock through its shell." / "Living things can pass motion on, too." | Yes | Patience and empathy | After living accumulation. |
| `STB-011` | After `LVL-02-03` | Nomi / Nomi | "One giant hand moved. Then two doors opened." / "He was only waiting for a reason." | Yes | Scale and gentleness | After giant fan-out. |
| `STB-012` | After `LVL-02-04` | Nomi / Nomi | "The heart heard six beats and remembered its work." / "A city is not a machine. It is a chorus." | Yes | Emotional payoff | After heart chain; city-scale. |
| `STB-013` | After `LVL-02-05` | Tik / Nomi | "The orchard sounds different when it is allowed to move." / "Even quiet feels alive now." | Yes | Calm; warmth | After Relax; soft beat. |
| `STB-014` | After `LVL-02-06` (chapter close) | Vesper / Nomi | "You woke the menagerie. You do not know what follows." / "Then show me." | Yes | Friendly confrontation; invitation | After living-chain boss; respectful. |
| `STB-015` | Before `LVL-03-01` (`SCR-MAP-01` Chapter 3 state) | Nomi / Nomi | "The Long Ring. Every sphere is pointed at the next." / "I can feel my first strike still travelling." | Yes | Mystery and scale | Before fragile mechanic; no tension spike. |
| `STB-016` | After `LVL-03-01` | Nomi / Nomi | "Too much force cracks the old metal." / "Enough is not the same as more." | Yes | Restraint lesson | After first fragile gate. |
| `STB-017` | After `LVL-03-02` | Vesper / Vesper | "We called it the Endless Reaction." / "One push became a thousand; one thousand became a flood." | Yes | Historical reframe | After power calibration puzzle. |
| `STB-018` | After `LVL-03-03` | Nomi / Nomi | "The ringing traveled through the whole hall in a blink." / "How did anyone ever sleep through this?" | Yes | Awe and caution | After mass/fragile puzzle. |
| `STB-019` | After `LVL-03-04` | Nomi / Nomi | "The Echo Chamber remembers every pulse it holds." / "So does a person." | Yes | Reflection | After chained resonators. |
| `STB-020` | After `LVL-03-05` | Vesper / Vesper | "I stopped the world to save it." / "I have been its caretaker ever since." | Yes | Breather; humanize Vesper | After Relax; warm. |
| `STB-021` | After `LVL-03-06` (midpoint chapter close) | Vesper / Nomi | "The First Cradle is waking. Your first strike is coming home." / "Then I will meet it." | Yes | Midpoint twist; consequence | After Expert chain; awe not fear. |
| `STB-022` | Before `LVL-04-01` (`SCR-MAP-01` Chapter 4 state) | The Warden / Nomi | "Who moves the cradle?" / "Someone small enough to listen." | Yes | Awe; final arrival | Before fragile open-gate puzzle; calm. |
| `STB-023` | After `LVL-04-01` | Nomi / Nomi | "The old gate opens both ways." / "Movement is not only speed. It is choice." | Yes | Nuance; choice theme | After dual-direction fragile gate. |
| `STB-024` | After `LVL-04-02` | Vesper / Nomi | "The Warden fears its own heartbeat." / "Then we will teach it a rhythm it can trust." | Yes | Empathy for Warden | After double resonator; gentle. |
| `STB-025` | After `LVL-04-03` | Tik / Nomi | "The choir is awake! Bird, turtle, giant, all keeping time." / "No one is carrying the beat alone." | Yes | Hope; community | After three living contributors; uplifting. |
| `STB-026` | After `LVL-04-04` | Vesper / Nomi | "I thought stillness was the only kindness." / "Stillness is one kind. Cadence is another." | Yes | Reconciliation | After Relax; calm. |
| `STB-027` | After `LVL-04-05` | The Warden / Nomi | "Your little echoes map every gentle motion." / "Twelve echoes. Enough to find a better way." | Yes | Reward curiosity | After Bonus spectacle; inviting. |
| `STB-028` | After `LVL-04-06` solved, before `SCR-CHOICE-01` | The Warden / Vesper | "The First Cradle waits for your answer." / "Whatever you choose, we will live with the motion." | Yes | Agency; respect all options | After finale; solemn but warm. |

## 5. Mystery boxes per chapter

| Chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| `CHAP-01` | What stopped the world, and why did a tiny strike wake it? | `STB-001` (every bell still), `STB-002` (first answer) | `STB-006` (motion can wait), `STB-007` (recorded warning) | `STB-017` (Endless Reaction) and `STB-021` (Vesper stopped the Cradle to save the world). |
| `CHAP-02` | Who is Vesper, and are the frozen creatures victims or something else? | `STB-007` (recording), `STB-008` (sleeping garden) | `STB-009` (Tik wakes), `STB-014` ("You do not know what follows.") | `STB-020` (Vesper stopped the world to save it) and `STB-024` (Warden's fear). |
| `CHAP-03` | What was the Endless Reaction, and can motion be made safe? | `STB-015` (Long Ring), `STB-016` (enough is not more) | `STB-017` (one push became a flood), `STB-018` (racing pulses memory) | `STB-021` (first strike coming home), `STB-026` (stillness vs cadence), `EPI-001..003`. |
| `CHAP-04` | Is restarting the world worth the risk of waking something dangerous? | `STB-022` (First Cradle), `STB-024` (Warden's fear) | `STB-025` (choir keeps time), `STB-026` (cadence), `STB-027` (twelve echoes) | `EPI-001`, `EPI-002`, `EPI-003` chosen by the player after `STB-028`. |

## 6. World visibly changes at milestones

Each milestone is a persistent visual/ambient state swap in the chapter scene, saved under `story.restorationMilestones[]`. Art/ambient IDs live in `art-assets.md` and `animation-audio.md`.

| Milestone ID | Trigger | Visible world change | Art / animation / audio hooks |
|---|---|---|---|
| `RESTORE-01A` | After `LVL-01-01` | One workshop lamp warms from grey to amber; a single gear behind the wall ticks once. | `AST-BG-C1-NEAR` overlay `lamp_a`; `ANM-WORLD-001A`; `SFX-WORLD-001`. |
| `RESTORE-01B` | After `LVL-01-02` | Workshop window opens; a row of gear teeth turns; dust floats in warm light; small bell glints. | `AST-BG-C1-MID` overlay `window_open`; `ANM-WORLD-001B`; `MUS-003` `restored` layer enters. |
| `RESTORE-02` | After `LVL-01-05` | Observatory rail rises from the workshop floor; wind-chimes swing; a pale sunrise stripe enters far sky. | `AST-BG-C1-FAR` overlay `sunrise_stripe`; `ANM-WORLD-002`; `SFX-WORLD-002`. |
| `RESTORE-03` | After `LVL-02-02` | Moss blooms on the turtle's shell; the garden stream begins to drip; one large night-bloom opens. | `AST-BG-C2-NEAR` overlay `garden_bloom`; `ANM-WORLD-003`; `SFX-WORLD-003`. |
| `RESTORE-04` | After `LVL-02-04` | A tall heart-window glows amber; a dry fountain flows again; petals drift upward. | `AST-BG-C2-MID` overlay `heart_window`; `ANM-WORLD-004`; `SFX-WORLD-004`. |
| `RESTORE-05` | After `LVL-03-01` | Long Ring braziers warm from grey to amber; a cracked floor bell glows softly; dust motes shift. | `AST-BG-C3-NEAR` overlay `braziers_amber`; `ANM-WORLD-005`; `SFX-WORLD-005`. |
| `RESTORE-06` | After `LVL-03-04` | Echo Chamber lanterns light; resonator rings turn slowly; a thin gold floor line leads deeper into the hall. | `AST-BG-C3-MID` overlay `echo_lanterns`; `ANM-WORLD-006`; `MUS-009` `strings_up` layer enters. |
| `RESTORE-07` | After `LVL-04-05` | The First Cradle outer rings bloom gold; the cartographer's map table lights twelve Echo markers. | `AST-BG-C4-MID` overlay `rings_gold`; `ANM-WORLD-007`; `SFX-WORLD-007`. |
| `RESTORE-08` | After `LVL-04-06` solved | Four regions link by a gentle golden pulse ribbon; full dawn fills the Cradle chamber; ending card uses variant dawn art. | `AST-BG-C4-FAR` `dawn_full`; `ANM-WORLD-008`; `MUS-011` epilogue bed. |

## 7. How the world visibly changes

- **Chapter 1 (The Quiet Workshop):** starts cool grey-teal with static dust and dead lamps; restorations add warm lamp light, turning gear rows, swinging chimes and a pale sunrise stripe.
- **Chapter 2 (Mossbell Reach):** starts frozen green-slate with suspended dew, tilted bells and grey stone; restorations bloom moss, drip water, light windows, flow a fountain and lift petals.
- **Chapter 3 (The Long Ring):** starts amber-grey dust and cold braziers; restorations warm the braziers, glow the cracked bell, light Echo Chamber lanterns and draw a gold floor line toward the First Cradle.
- **Chapter 4 (The First Cradle):** starts pre-dawn cloud sea with clamped still rings; restorations open clamps, warm rings, light the map table with twelve Echoes and finish in full dawn.
- The chapter map (`SCR-MAP-01`, chapter states) updates node lanterns, sky tint and background motifs from the same milestone state; changes are visible without reading a popup.

## 8. Dialogue/localization format and narrative state

- **String keys:** `story.<STB-ID>.speaker1`, `.line1`, `.speaker2`, `.line2`; endings `epilogue.<EPI-ID>.title/.line1/.line2`; choice labels `choice.ending1.title/.description`, and corresponding keys for `ENDING-02`/`ENDING-03`. English source text lives in the string table; no dialogue is baked into an image.
- **Beat data fields:** `beatId`, `screenOrLevel`, `variantBefore/After`, `speaker1Key`, `line1Key`, `speaker2Key`, `line2Key`, `skippable=true`, `durationHintMs`, `worldChangeId`, `musicCue`, `portraitAnmIds`.
- **State variables (saved in `save_v1.json` under `story`):**
  - `seenBeats[]`, `skippedBeats[]`, `chapterReached` 1..4, `restorationMilestones[]`, `storyLogUnread[]`.
  - `echoArchive[]` (discovered `ECHO-001..012`), `optionalEchoesFound` 0..12 (derived), `completedOptionalEchoLevels[]` for Resonant marks.
  - `choiceAvailable` (bool; true after `LVL-04-06` Solved and `STB-028` dismissed), `endingChosen` (`"none" | "ENDING-01" | "ENDING-02" | "ENDING-03"`), `epiloguesSeen[]`, `postGameUnlocked`.
- **Choice consequences:** `ENDING-01` and `ENDING-02` are always available when `choiceAvailable` is true. `ENDING-03` requires `optionalEchoesFound == 12`; otherwise its card is visible with a lock icon and exact copy "Need X more Echoes — the Echo Archive shows where." The player can cancel the choice before confirming and return to the chapter map to find remaining Echoes; after confirming, `endingChosen` and `postGameUnlocked` save. Echo Theatre lets the player replay other endings from a post-game menu without overwriting `endingChosen` until they confirm a new choice. No ending is labelled "best" or scored.
- **Continuity validation:** `tools/validate_package.py` checks 28 `STB` IDs, three `EPI` IDs, beat references from level data and UI, exact two-line beats, line length ≤72 English characters, every beat mapped to an existing level/screen, every beat skippable, `RESTORE-*` IDs resolve to art/audio hooks, and level `storyBefore/storyAfter` references exist.

## 9. Narrative acceptance criteria

- [x] Every character has a want, flaw and change (`CH-01..CH-04`).
- [x] Every beat maps to a level/screen, is skippable, has exact text of at most two short lines, and can be replayed.
- [x] Every chapter's mystery box is planted, recalled and answered.
- [x] Story text uses localization keys; no text is baked into art.
- [x] Characters appear in animation and sound tables (`ANM-CH-*`, `SFX-CHAR-*`).
- [x] Tone is warm and family-friendly; no guilt, shame, panic, gore or scary content; all three endings are dignified and Vesper is not villainised.
- [x] Midpoint twist (`STB-021`) reframes earlier events; climax (`LVL-04-06` + `STB-028`) uses every mastered mechanic; epilogues (`EPI-001..EPI-003`) resolve the final question.
