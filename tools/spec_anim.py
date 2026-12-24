"""Animation specification data for Newton's Cradle: The Last Echo."""


def A(id, category, target, trigger, desc, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic, priority, frame_w, frame_h, frames, cols, used_in):
    return {"id": id, "category": category, "target": target, "trigger": trigger, "desc": desc,
            "duration_ms": duration_ms, "easing": easing, "loop": loop, "layers": layers,
            "interrupt": interrupt, "reduced": reduced, "sound": sound, "haptic": haptic,
            "priority": priority, "frame_w": frame_w, "frame_h": frame_h, "frames": frames,
            "cols": cols, "used_in": used_in}


ANIMS = []


def add(*rows):
    ANIMS.extend(rows)


def char_rows(prefix, target, fw, fh, frames, cols, used_in, specs, cat="character"):
    for suffix, trigger, desc, dur, loop, sound, haptic, reduced in specs:
        add(A(f"{prefix}-{suffix}", cat, target, trigger, desc, dur, "ease-in-out sine", loop,
              "sprite", "Cancel on state change; blend to current required state within 120 ms.",
              reduced, sound, haptic, "P1", fw, fh, frames, cols, used_in))


char_rows("ANM-CH-001", "Nomi", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01, SCR-MAP-01", [
    ("idle", "Idle in Explore or story", "Nomi's chest sphere bobs in a small orbit; lens eye blinks once; spring tail sways.", 1600, True, "SFX-CHAR-001-idle", "None", "Static pose with core glow; no orbit or blink."),
    ("walk", "Walking left or right", "Nomi rolls on little brass feet, chest sphere spinning faster, spring tail trailing.", 620, True, "SFX-MOVE-001", "None", "Static walking pose sliding with no roll or tail bounce."),
    ("strike", "Confirming a strike at a post", "Nomi leans back, then pushes both magnetic hands forward; chest sphere flashes amber.", 520, False, "SFX-GP-002", "HAP-002", "Static push pose with core flash; no lean/travel."),
    ("listen", "Inspecting or opening Pulse View", "Nomi tilts body toward the selected node, core dims to listening glow, eye narrows.", 1100, True, "SFX-CHAR-001-listen", "None", "Static listening pose with steady glow."),
    ("celebrate", "Level Solved or Resonant", "Nomi hops twice and spins his chest sphere once; eye curves into a happy arc.", 900, False, "SFX-CHAR-001-happy", "HAP-002", "Static happy pose with happy-eye icon; no hop."),
    ("softsad", "Backlash or soft story moment", "Nomi lowers head, core dims slightly, hands fold.", 800, False, "SFX-CHAR-001-softsad", "None", "Static downcast pose."),
    ("surprised", "Reveal twist or giant wake", "Nomi hops 4 px, eye widens, core flares once.", 500, False, "SFX-CHAR-001-surprised", "None", "Static wide-eye pose; no hop."),
    ("point", "Hint or tutorial target", "Nomi extends one arm toward target and leans 3 degrees.", 700, False, "SFX-UI-005", "None", "Static pointing pose with static highlight ring."),
])
char_rows("ANM-CH-002", "Vesper", 320, 400, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Vesper present in workshop or Cradle", "Vesper turns her tuning-fork staff once; slate coat moves slightly in the air.", 1800, True, "SFX-CHAR-002-idle", "None", "Static Vesper pose."),
    ("turn", "Story beat starts", "Vesper turns from profile to three-quarter view, staff resting at her side.", 700, False, "SFX-CHAR-002-speak", "None", "Instant three-quarter pose."),
    ("speak", "Speaking a story line", "Vesper gestures gently with the tuning-fork staff; a faint chime shimmers.", 1000, True, "SFX-CHAR-002-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Explaining the Endless Reaction", "Vesper raises the staff toward a ring or gate, pausing with eyes closed.", 800, False, "SFX-CHAR-002-staff", "None", "Static pointing pose."),
    ("softsad", "Chapter 4 reconciliation", "Vesper's shoulders lower; she closes her eyes and holds the staff close.", 900, False, "SFX-CHAR-002-idle", "None", "Static soft expression."),
    ("listen", "Listening to Nomi or the Warden", "Vesper tilts head; staff rings softly once.", 1400, True, "SFX-CHAR-002-staff", "None", "Static listening pose."),
])
char_rows("ANM-CH-003", "Tik", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01, SCR-MAP-01", [
    ("idle", "Tik perched or in story", "Tik hops twice on brass feet; cracked glass wing catches light; chest bell glints.", 1500, True, "SFX-CHAR-003-idle", "None", "Static Tik pose."),
    ("fly", "Tik flies a loop or carries Nomi", "Tik spreads glass wings, flaps twice and glides a small loop; bell emits a tiny trail.", 720, True, "SFX-CHAR-003-fly", "None", "Static winged pose sliding without flap."),
    ("perch", "Tik settles on a perch or resonator", "Tik folds wings, bobs head twice, and tucks feet.", 600, False, "SFX-CHAR-003-idle", "None", "Static perched pose."),
    ("chirp", "Tik accumulates motion or calls", "Tik opens beak, chest bell vibrates, head tilts; two chirp pulses.", 520, False, "SFX-CHAR-003-chirp", "HAP-001", "Static chirp pose + text 'Tik stirs'."),
    ("cheer", "Tik wakes or celebrates", "Tik flaps once and lifts off 10 px, wings glowing, bell trilling.", 900, False, "SFX-CHAR-003-cheer", "HAP-002", "Static raised-wing pose."),
    ("softsad", "Tik shares a sad thought", "Tik tucks head under one wing; bell dims.", 1000, False, "SFX-CHAR-003-softsad", "None", "Static tucked pose."),
    ("surprised", "Tik surprised", "Tik's eye widens and wings flare; hops 6 px.", 500, False, "SFX-CHAR-003-chirp", "None", "Static wide-wing pose."),
    ("thankyou", "Tik thanks Nomi", "Tik bows, then raises one wing in a salute; bell rings once.", 800, False, "SFX-CHAR-003-cheer", "None", "Static salute pose."),
    ("point", "Tik points out a target", "Tik points a wing toward a node; head bobs.", 700, False, "SFX-CHAR-003-idle", "None", "Static pointing pose."),
])
char_rows("ANM-CH-004", "The Warden", 384, 512, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Warden resting at the First Cradle", "Sphere-pan eyes tick once; chest cradle clicks softly; moss and chains stir.", 2400, True, "SFX-CHAR-004-idle", "None", "Static Warden pose with faint chest glow."),
    ("awake", "Warden notices Nomi", "Both sphere-pan eyes open fully; shoulder gears turn a quarter-step; chains lift.", 1800, False, "SFX-CHAR-004-sigh", "None", "Static open-eye pose."),
    ("speak", "Speaking a story line", "Chest cradle swings once; a slow bell-tone pulse travels through chains.", 1600, True, "SFX-CHAR-004-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Presenting final choice / cradle", "One long brass arm opens toward the First Cradle / choice cards.", 1200, False, "SFX-CHAR-004-speak", "None", "Static open-hand pose."),
    ("rest", "After choice or calm beat", "Shoulders lower; chest cradle slows; chains settle.", 2200, True, "SFX-CHAR-004-sigh", "None", "Static rest pose."),
    ("listen", "Listening to Nomi or Vesper", "Eyes dim slightly; chest cradle stills mid-swing.", 2000, True, "SFX-CHAR-004-idle", "None", "Static listening pose."),
])
char_rows("ANM-CREAT-001", "Frozen Turtle", 384, 256, 6, 3, "SCR-GAME-01, SCR-STORY-01", [
    ("dormant", "Turtle dormant / accumulating", "Turtle shell rises 1 px with a slow dormant breath; moss dim.", 1800, True, "SFX-CHAR-005-idle", "None", "Static dormant pose."),
    ("wake", "Turtle threshold reached", "Head lifts from shell, moss glows green, eyes open; warm chime pulse.", 620, False, "SFX-CHAR-005-wake", "HAP-002", "Static awake pose."),
    ("slow_walk", "Turtle shifts on output", "Turtle takes one slow step; shell bobs; small leaves drift.", 900, False, "SFX-CHAR-005-happy", "None", "Static step pose."),
    ("happy", "Turtle happy / relay", "Turtle nods twice; head sways; moss sparkles.", 700, False, "SFX-CHAR-005-happy", "None", "Static happy pose."),
    ("rest", "Turtle settled after wake", "Turtle tucks head slightly, breathing slow; moss steady glow.", 1200, True, "SFX-CHAR-005-idle", "None", "Static rest pose."),
    ("listen", "Turtle listening / story", "Turtle tilts head; one eye blinks slowly.", 1000, True, "SFX-CHAR-005-idle", "None", "Static listening pose."),
], cat="creature")
char_rows("ANM-CREAT-002", "Sleeping Giant", 512, 512, 6, 3, "SCR-GAME-01, SCR-STORY-01", [
    ("dormant", "Giant dormant / accumulating", "Giant's chest rises in a deep slow breath; dust shifts from joints.", 2000, True, "SFX-CHAR-006-idle", "None", "Static dormant pose."),
    ("wake", "Giant threshold reached", "Giant's head lifts, one huge hand opens, dust falls from shoulders; two chest lights glow.", 760, False, "SFX-CHAR-006-wake", "HAP-002", "Static awake pose."),
    ("hand_lift", "Giant fan-out output", "Giant lifts an arm slowly, palm turning upward; lanterns along path light.", 620, False, "SFX-CHAR-006-hand", "HAP-002", "Static raised-hand pose."),
    ("happy", "Giant happy / story", "Giant's eyes curve into soft arcs; shoulders bounce once.", 800, False, "SFX-CHAR-006-hand", "None", "Static happy pose."),
    ("rest", "Giant settled", "Giant lowers arm, shoulders relax, breathing slow.", 1200, True, "SFX-CHAR-006-idle", "None", "Static rest pose."),
    ("listen", "Giant listening", "Giant tilts head slightly; chest light pulses once.", 1000, True, "SFX-CHAR-006-idle", "None", "Static listening pose."),
], cat="creature")
char_rows("ANM-CREAT-003", "Mechanical Heart", 320, 320, 6, 3, "SCR-GAME-01, SCR-STORY-01", [
    ("dormant", "Heart dormant / accumulating", "Glass-and-brass heart shell glows faintly; tiny inner gears twitch.", 1600, True, "SFX-CHAR-007-idle", "None", "Static dormant heart with faint glow."),
    ("beat", "Heart stores motion", "Heart pulses once, shell flexes 3%, inner lantern brightens.", 420, False, "SFX-CHAR-007-beat", "HAP-001", "Static lit heart."),
    ("wake", "Heart threshold reached", "Heart expands in a warm double beat; amber light spills out; surrounding lanterns warm.", 760, False, "SFX-CHAR-007-wake", "HAP-002", "Static awake heart with glow."),
    ("thrill", "Heart chain near complete", "Heart beats twice quickly with bright pulses; petals begin to lift.", 520, False, "SFX-CHAR-007-beat", "HAP-002", "Static bright heart."),
    ("celebrate", "Heart city-scale payoff", "Heart beats in a four-pulse rhythm; light radiates in rings; tiny gears spin.", 800, False, "SFX-CHAR-007-cheer", "HAP-002", "Static celebratory heart."),
    ("rest", "Heart settled", "Slow steady pulse; warm lantern glow.", 1200, True, "SFX-CHAR-007-idle", "None", "Static steady heart."),
], cat="creature")

# camera overlays
add(
    A("ANM-CAM-001-pulse-in", "camera", "Pulse View overlay", "Enter Pulse View", "Soft edge vignette tightens with four brass corner brackets as view overlays lanes and pulses.", 300, "ease-out cubic", False, "UI/overlay", "Reverse with ANM-CAM-002-pulse-out; end state always full Pulse View frame.", "Instant cut to Pulse View frame; static vignette.", "SFX-UI-003", "None", "P0", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-002-pulse-out", "camera", "Pulse View overlay", "Close Pulse View", "Vignette opens and brass brackets retract to Explore framing.", 240, "ease-in-out cubic", False, "UI/overlay", "Instant end to Explore frame on new input.", "Instant cut to Explore frame.", "SFX-UI-002", "None", "P0", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-003-parallax-drift", "camera", "World ambient light-dust overlay", "Always during Explore (motion enabled)", "Sparse dust motes and tiny gear glints drift diagonally up-right at 8 px/s; loops seamlessly.", 12000, "linear", True, "overlay/particles", "Pause with Pause/story/modal; resume from same phase.", "Hidden or static; no drifting motes.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-GAME-01, SCR-MAP-01"),
    A("ANM-CAM-004-slow-pan", "camera", "Distant cloud/steam layer overlay", "Chapter map or intro slow drift", "Thin cloud/steam band drifts left 24 px over loop; soft alpha; loops seamlessly.", 18000, "linear", True, "overlay/background", "Freeze on Pause/popups; restart cleanly on screen enter.", "Static cloud band; no drift.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-MAP-01, SCR-LEVEL-INTRO-01"),
)

BG_META = {
    "C1": {
        "FAR": ("Quiet Workshop far sky: cool slate-teal gradients, distant floating clock-tower silhouettes in haze, thin grey cloud bands, one faint amber glow on horizon.", 16000),
        "MID": ("Quiet Workshop mid distance: dead workshop towers, hanging brass chains, wind-chimes frozen mid-swing, soft steam wisps.", 14000),
        "NEAR": ("Quiet Workshop near architecture: weathered copper-and-indigo workshop terraces, round keyhole windows, hanging spheres, dormant gears, clean ledges for Nomi and posts.", 10000),
        "FG": ("Quiet Workshop foreground overlay: blurred brass chains and suspended cream dust motes at corners, transparent centre.", 12000),
    },
    "C2": {
        "FAR": ("Mossbell Reach far sky: grey-green cold sky, frozen cloud sea, distant crooked bell towers and floating garden silhouettes.", 14000),
        "MID": ("Mossbell Reach mid distance: mossy stone arches, giant dormant bird perches, hanging garden bells, frozen waterfall ribbons.", 12000),
        "NEAR": ("Mossbell Reach near architecture: moss-covered brass rail, flower boxes, dormant lantern strings, round stone ledges for creatures, clean background.", 10000),
        "FG": ("Mossbell Reach foreground overlay: blurred fern fronds and suspended dew droplets at corners, transparent centre.", 11000),
    },
    "C3": {
        "FAR": ("The Long Ring far background: vast amber-grey hall fading into indigo shadow, giant suspended sphere silhouettes, rows of distant ring rails.", 18000),
        "MID": ("The Long Ring mid background: colossal Newton's cradle frames, brass chains, dormant bell columns, dust-hazed arches, cold braziers.", 14000),
        "NEAR": ("The Long Ring near architecture: riveted brass rail, stone catwalks, cracked floor bell, fragile seals on columns, clean ledges for spheres/posts.", 12000),
        "FG": ("The Long Ring foreground overlay: blurred chain links and hanging dust motes at left/right edges, transparent centre.", 16000),
    },
    "C4": {
        "FAR": ("The First Cradle far background: pre-dawn cloud sea in lavender and rose, pale horizon, tiny floating region silhouettes, faint morning stars.", 18000),
        "MID": ("The First Cradle mid background: the colossal original cradle, giant suspended first sphere held by brass clamps, concentric gold rings, ivory pulse threads.", 16000),
        "NEAR": ("The First Cradle near architecture: observatory platform, cartographer map table, brass rail, dawn braziers, sleeping Warden pedestal, clean background.", 12000),
        "FG": ("The First Cradle foreground overlay: blurred ivory petals and thin golden pulse threads at corners, transparent centre.", 13000),
    },
}
for chapter, layers in BG_META.items():
    for layer, (desc, dur) in layers.items():
        add(A(f"ANM-BG-{chapter}-{layer}-LOOP", "background", f"{chapter} {layer} ambient overlay", "Chapter active (motion enabled)",
              f"Ambient overlay for {layer} layer: {desc} Motion: slow drift/flutter at under 12 px/s; seamless loop.", dur, "linear", True, "parallax",
              "Pause on Pause/popups; resume from same phase; unload when leaving chapter.",
              "Hide motion overlay; base plate remains static.", "None", "None", "P2", 1024, 576, 4, 2, f"SCR-MAP-01, CHAP-{chapter[-2:]} levels"))

WORLD_SPECS = [
    ("ANM-WORLD-001A", "RESTORE-01A workshop lamp and single gear", "One lamp warms from grey to amber; one gear behind the wall ticks once; tiny dust puff.", 900, "SFX-WORLD-001"),
    ("ANM-WORLD-001B", "RESTORE-01B window opens and gear row turns", "Workshop window swings open; six gear teeth turn in sequence; warm light spills across the sill; dust floats.", 1800, "SFX-WORLD-001"),
    ("ANM-WORLD-002", "RESTORE-02 observatory rail and sunrise stripe", "Brass rail rises from floor; wind-chimes swing; thin rose-gold sunrise stripe enters far sky.", 2600, "SFX-WORLD-002"),
    ("ANM-WORLD-003", "RESTORE-03 garden bloom and stream drip", "Moss blooms across stone; stream drips begin; one large night-bloom opens; leaf glints.", 2400, "SFX-WORLD-003"),
    ("ANM-WORLD-004", "RESTORE-04 heart window, fountain, petals", "Tall heart-window glows amber; dry fountain flows upward; petals lift into the air.", 2400, "SFX-WORLD-004"),
    ("ANM-WORLD-005", "RESTORE-05 braziers warm and cracked bell", "Long Ring braziers warm amber; cracked floor bell glows; dust begins to drift.", 2200, "SFX-WORLD-005"),
    ("ANM-WORLD-006", "RESTORE-06 Echo Chamber lanterns and gold line", "Echo Chamber lanterns light in sequence; resonator rings turn slowly; gold floor line runs toward exit.", 2600, "SFX-WORLD-006"),
    ("ANM-WORLD-007", "RESTORE-07 Cradle rings gold and map table", "First Cradle outer rings bloom gold; cartographer map table rises with twelve faint Echo lights.", 3000, "SFX-WORLD-007"),
    ("ANM-WORLD-008", "RESTORE-08 regions link and full dawn", "Four region silhouettes link by a golden pulse ribbon; sky fills with rose-gold dawn; ivory petals rise.", 3200, "SFX-WORLD-008"),
]
for id, name, desc, dur, sound in WORLD_SPECS:
    add(A(id, "world", name, "Milestone triggered after the mapped level closes", desc, dur, "ease-in-out sine", False,
          "background/overlay + particles + UI", "If skipped, snap to final restored overlay; milestone state saves before animation.",
          "Static before/after overlay swap with caption 'Restored'; no petals or sweep.", sound, "HAP-003" if id in ("ANM-WORLD-002", "ANM-WORLD-008") else "None",
          "P1", 960, 540, 6, 3, "SCR-MAP-01, SCR-GAME-01, SCR-EPILOGUE-01"))

# gameplay mechanics
GP = [
    ("ANM-GP-001-strike", "Striker sphere / Nomi", "Confirm strike", "Nomi leans into the post, sphere swings toward its lane, core flashes amber; pulse ribbon launches.", 420, 220, "one-shot", "sprite/VFX", "Release cancels before confirm; after confirm chain presentation owns timing; final settled state from domain.", "Instant pulse launch + static core flash; no swing/sparks.", "SFX-GP-002", "HAP-002", "P0", 256, 256, 8, 4),
    ("ANM-GP-002-sphere-pass", "Relay sphere", "Sphere receives pulse and passes P_out", "Sphere swings out and back with a 4 px squash, brass dust at pivot; pulse ribbon exits its lane.", 180, 150, "one-shot", "sprite/VFX", "New pulse retargets from current swing; final pose is rest.", "Instant highlight + updated pulse number; no swing.", "SFX-GP-003", "HAP-001", "P0", 192, 192, 6, 3),
    ("ANM-GP-003-invalid", "Target / post", "Invalid action or unavailable direction", "Small horizontal head-shake 2 px and rust cross badge; no state change.", 150, 110, "one-shot", "UI overlay", "Clears immediately on next valid hover; no state effect.", "Static cross icon + text reason.", "SFX-GP-011", "None", "P1", 128, 128, 4, 2),
    ("ANM-GP-004-power-preview", "Power Ring", "Select power wedge", "Open ring locks selected wedge with 4 px lift and amber outline; predicted pulse and target summary update.", 180, 120, "one-shot", "UI", "Changing power retargets immediately; cancel fades ring.", "Instant wedge highlight + text update.", "SFX-UI-007", "None", "P1", 480, 480, 6, 3),
    ("ANM-GP-005-undo", "Nodes / resonators", "Undo last action", "Persistent state elements shimmer and rewind 180 ms to prior values; charge/active badges update.", 180, 140, "one-shot", "sprite/UI", "Rapid undo queues one action per 180 ms; final state from history.", "Instant state redraw; no shimmer.", "SFX-GP-005", "None", "P1", 256, 256, 6, 3),
    ("ANM-GP-006-reset", "All level nodes", "Reset or Restart", "Nodes and resonators settle to level-start poses in stagger order by node index; seams flash once.", 240, 200, "one-shot", "sprite/UI", "Input accepted after 240 ms; domain reset immediate.", "Instant level-start state; seam flash static.", "SFX-GP-006", "None", "P0", 256, 256, 6, 3),
    ("ANM-GP-007-resonator-store", "Resonator", "Resonator receives pulse", "Jar ring glows brighter; inner glass fills upward with amber; charge number counts up.", 200, 160, "one-shot", "sprite/VFX", "Overflow caps at capacity; glow stays at full.", "Static charge text + bar fill; no rise animation.", "SFX-RES-001", "HAP-001", "P1", 192, 256, 6, 3),
    ("ANM-GP-008-resonator-release", "Resonator / Release Lever", "Release confirmed", "Lever pulls down, jar empties from full to zero, amber pulse ring launches down outDirection lane.", 420, 300, "one-shot", "sprite/VFX", "Domain release atomic; presentation retargets from current charge; charge resets to 0.", "Instant charge 0 + arrow/label; no launch ring.", "SFX-RES-002", "HAP-002", "P1", 256, 256, 8, 4),
    ("ANM-GP-009-gate-open", "Gate / bridge mechanism", "Gate activates", "Gate latch rises, gear turns 90 degrees, check badge pops 4 px, warm light enters threshold seam.", 240, 200, "one-shot", "sprite/UI/particles", "Gate latches active once; no reverse except Reset/Backlash snapshot.", "Instant open gate pose + check badge; no gear rotation.", "SFX-GP-006", "HAP-001", "P0", 320, 320, 8, 4),
    ("ANM-GP-010-living-accumulate", "Living mechanism", "Living node stores pulse below threshold", "Creature stirs: shell/torso/head lifts 2 px, eyes half-open, stored-motion meter rises.", 220, 180, "one-shot", "sprite/UI", "Stored value from domain; next pulse retargets from current pose.", "Static stir pose + numeric meter update.", "SFX-GP-007", "HAP-001", "P1", 384, 320, 6, 3),
    ("ANM-GP-010-living-wake", "Living mechanism", "Living node reaches threshold", "Creature wakes fully: bird flies short loop, turtle rises, giant opens hand, heart beats double; outputs light lanes.", 520, 480, "one-shot", "sprite/VFX", "Once per living node per attempt; outputs queued by domain.", "Instant awake pose + 'Awake' label; no flight/hand motion.", "SFX-GP-008", "HAP-002", "P0", 384, 320, 8, 4),
    ("ANM-GP-011-echo-open", "Optional Echo node", "Optional Echo node activates", "Golden Echo bell opens like a flower; ribbon of light loops once; Echo icon locks in center.", 300, 240, "one-shot", "sprite/VFX", "Once per Echo per save; replay plays quiet settle only.", "Static open-bell pose + Echo badge; no ribbon.", "SFX-ECHO-001", "HAP-002", "P1", 256, 256, 6, 3),
    ("ANM-GP-012-post-idle", "Strike Post", "Always while level active", "Post beacon pulses softly with slow 4 px halo; direction arrow glints at tip.", 2000, 1800, "loop", "sprite/glow", "Pauses in overlays; selection highlight overrides pulse.", "Static beacon with steady glow and arrow.", "None", "None", "P2", 128, 256, 4, 2),
    ("ANM-GP-013-lever-idle", "Release Lever", "Always while resonator has charge", "Release lever ring glows jade when charge >= minRelease; gently breathes 2 px.", 2200, 1800, "loop", "sprite/glow", "Dims when charge below minRelease; pauses in overlays.", "Static jade glow when ready.", "None", "None", "P2", 128, 192, 4, 2),
]
for id, target, trigger, desc, dur, reduced_dur, loop_s, layers, interrupt, reduced, sound, haptic, prio, fw, fh, frames, cols in GP:
    add(A(id, "gameplay", target, trigger, desc, dur, "ease-out cubic", loop_s == "loop", layers, interrupt, reduced, sound, haptic, prio, fw, fh, frames, cols, "SCR-GAME-01"))

# VFX
VFX = [
    ("ANM-VFX-001-select", "Selection ring VFX", "Inspect / hover / hint highlight", "Single gold ring expands 40→96 px with central dot; static shape backup.", 180, "SFX-UI-004", "HAP-001", "P1", 256, 256, 6, 3),
    ("ANM-VFX-002-pulse-spark", "Pulse spark VFX", "Relay sphere passes pulse", "Two small amber rings and 8 radial sparks at sphere pivot.", 200, "SFX-GP-003", "HAP-001", "P1", 256, 256, 6, 3),
    ("ANM-VFX-003-living-spiral", "Living spiral VFX", "Living accumulates / wakes / Echo", "Spiral of light feathers and soft rings (amber-coral) rises around creature.", 420, "SFX-GP-008", "HAP-002", "P0", 512, 512, 10, 5),
    ("ANM-VFX-004-chain-ring", "Chain ring VFX", "Fan-out or resonator release chain", "Pulse ring travels along lane with gear teeth; 16 petals at each output.", 360, "SFX-GP-009", "HAP-002", "P1", 512, 512, 10, 5),
    ("ANM-VFX-005-release-sweep", "Resonator release sweep", "Resonator release", "Jade-to-amber sweep leaves jar in outDirection; open ring expands at target.", 420, "SFX-RES-002", "HAP-002", "P1", 512, 512, 10, 5),
    ("ANM-VFX-006-gate-burst", "Gate activation burst", "Gate opens", "Small warm burst of brass sparks and check-light at gate latch; no full-screen flash.", 260, "SFX-GP-006", "HAP-001", "P1", 256, 256, 8, 4),
    ("ANM-VFX-007-echo", "Optional Echo marker", "Echo node active / optional marker idle", "Golden open-circle and orbiting petals; gentle glow, transparent background.", 260, "SFX-ECHO-001", "HAP-002", "P1", 128, 128, 6, 3),
    ("ANM-VFX-008-pulse-ribbon", "Pulse ribbon", "Every travelling pulse", "Luminous ribbon with arrowhead travels along lane; amber for strike/relay, jade for resonator, coral for living output.", 180, "SFX-GP-003", "None", "P0", 256, 64, 6, 3),
    ("ANM-VFX-009-fragile-pulse", "Fragile seal warning VFX", "Fragile node selected or pulse approaching", "Rust zigzag ring and cracked-bell icon pulse twice around fragile seal; numeric limit label.", 260, "SFX-UI-009", "None", "P1", 256, 256, 6, 3),
    ("ANM-VFX-009-fragile-safe", "Fragile exact-limit safe VFX", "Fragile node activates at or below limit", "Rust zigzag turns to gold check ring; small safe chime pulse; no flash.", 300, "SFX-WARN-001", "HAP-002", "P1", 256, 256, 8, 4),
    ("ANM-VFX-010-step1", "Colour-combo step 1 VFX", "Valid strike tick", "4 copper sparks (#F2B65A / #FFE1A6) in 40 px radius.", 120, "SFX-GP-002", "HAP-001", "P1", 256, 256, 6, 3),
    ("ANM-VFX-011-step2", "Colour-combo step 2 VFX", "Relay pass / gate active / resonator charge", "8 gold spark rings (#F0A45A / #FFD08A) around node chip.", 180, "SFX-GP-003", "HAP-001", "P1", 256, 256, 8, 4),
    ("ANM-VFX-012-step3", "Colour-combo step 3 VFX", "Living accumulate/wake or optional Echo", "12 amber-coral feather petals (#F0925C / #FFC27A) spiral outward.", 260, "SFX-GP-008", "HAP-002", "P1", 256, 256, 10, 5),
    ("ANM-VFX-013-step4", "Colour-combo step 4 VFX", "Fan-out / resonator release / fragile safe exact", "16 coral petals + copper pulse ring (#E87862 / #FFB56B).", 320, "SFX-GP-009", "HAP-002", "P1", 256, 256, 10, 5),
    ("ANM-VFX-014-step5", "Colour-combo step 5 VFX", "Level Solved payoff", "24 copper-rose sparks + full ring (#D95A6A / #FFD7A8) behind Solved medallion; no full-screen flash.", 900, "SFX-WIN-001", "HAP-003", "P0", 512, 512, 12, 4),
    ("ANM-VFX-015-step6", "Colour-combo step 6 VFX", "Chapter restoration / ending commitment", "32 drifting gold motes + concentric halo (#FFD36A / #FFF1C9) around restored landmark or ending card.", 1400, "SFX-WORLD-001", "HAP-003", "P1", 512, 512, 12, 4),
]
for id, target, trigger, desc, dur, sound, haptic, prio, fw, fh, frames, cols in VFX:
    add(A(id, "vfx", target, trigger, desc, dur, "ease-out cubic", False, "VFX/particles",
          "Fade out in 120 ms; never blocks input; particle pool cap 200.", "Static icon/outline + text feedback; hide particle burst and scale pulse.",
          sound, haptic, prio, fw, fh, frames, cols, "SCR-GAME-01, SCR-SOLVED-01, SCR-MAP-01"))

# UI animations (same component state families as other packages, palette text is in descriptions)
def ui_rows(prefix, target, fw, fh, frames, cols, specs, used_in="All screens"):
    for suffix, trigger, desc, dur, sound, reduced in specs:
        loop = suffix in {"idle", "node-idle", "focus-ring-loop", "credits-roll", "loading-spinner", "splash-breathe"}
        add(A(f"{prefix}-{suffix}", "ui", target, trigger, desc, dur, "ease-out cubic", loop, "UI sprite sheet",
              "Retarget from current state; final state always matches actual UI state.", reduced, sound, "None", "P1", fw, fh, frames, cols, used_in))

ui_rows("ANM-UI-001", "Primary button", 256, 128, 6, 3, [
    ("idle", "Button resting", "Subtle 2 px highlight drift on copper top-left bevel; shadow static.", 2400, "SFX-UI-001", "No drift; static raised button."),
    ("hover", "Mouse hover", "Button lifts 2 px and highlight brightens 8%; soft shadow grows 1 px.", 160, "SFX-UI-001", "Static hover fill/border change."),
    ("focus", "Keyboard/gamepad focus", "4 px focus outer ring + 2 px cream inner ring fade in; button lifts 2 px.", 160, "SFX-UI-001", "Static focus ring; no lift."),
    ("pressed", "Press down", "Face moves down 8 px, highlight dims 10%, shadow halved.", 70, "SFX-UI-001", "Static pressed fill and 4 px down offset."),
    ("disabled", "Unavailable", "Desaturated copper with lock glyph; no motion.", 1, "SFX-UI-014", "Static disabled state."),
    ("success", "Action succeeded", "Top bevel flashes cream once and small check badge pops 2 px.", 240, "SFX-UI-004", "Static check badge, no pop/flash."),
    ("released", "Release / spring back", "Face returns up 8 px with 2 px overshoot and settles.", 180, "SFX-UI-001", "Instant return to idle/hover pose."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")
ui_rows("ANM-UI-002", "Secondary button", 256, 128, 6, 3, [
    ("idle", "Resting", "Jade face with gentle inner highlight; raised 6 px.", 2600, "SFX-UI-002", "Static raised button."),
    ("hover", "Hover", "Lifts 2 px; highlight brightens 8%.", 160, "SFX-UI-002", "Static hover border/fill change."),
    ("focus", "Focus", "4 px focus ring + 2 px cream inner ring; lifts 2 px.", 160, "SFX-UI-002", "Static focus ring."),
    ("pressed", "Pressed", "Face moves down 6 px; shadow shrinks; highlight dims; label switches to cream.", 70, "SFX-UI-002", "Static pressed fill/offset."),
    ("disabled", "Disabled", "Desaturated jade with lock glyph.", 1, "SFX-UI-014", "Static disabled state."),
    ("success", "Success", "Brief cream rim and check badge.", 220, "SFX-UI-004", "Static check badge."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")
ui_rows("ANM-UI-003", "Icon button", 128, 128, 6, 3, [
    ("idle", "Resting", "64 px copper icon button with subtle highlight; tooltip on long hover.", 2600, "SFX-UI-001", "Static raised icon."),
    ("hover", "Hover", "Lifts 2 px and brightens highlight; tooltip fades in 120 ms.", 150, "SFX-UI-001", "Static hover fill + tooltip."),
    ("focus", "Focus", "Double focus ring appears; tooltip shown.", 150, "SFX-UI-001", "Static focus ring."),
    ("pressed", "Pressed", "Moves down 6 px; shadow shrinks.", 70, "SFX-UI-001", "Static pressed offset."),
    ("disabled", "Disabled", "Desaturated with lock glyph.", 1, "SFX-UI-014", "Static disabled state."),
], "SCR-GAME-01 HUD, SCR-MENU-01")
ui_rows("ANM-UI-004", "Card / list row", 384, 192, 6, 3, [
    ("card-in", "Card appears", "Card rises 12 px and fades in with shadow settling.", 160, "SFX-UI-004", "Fade in 120 ms; no rise."),
    ("card-out", "Card closes", "Card fades and lowers 8 px over 140 ms.", 140, "SFX-UI-002", "Fade out 100 ms."),
    ("card-select", "Row/card selected", "Card lifts 3 px, gets focus border and check badge; content does not move.", 160, "SFX-UI-001", "Static border + check badge."),
], "SCR-ECHO-ARCHIVE-01, SCR-LEVEL-INTRO-01, SCR-GAME-01")
ui_rows("ANM-UI-005", "Hint panel", 512, 512, 6, 3, [
    ("hint-in", "Hint opens", "Panel slides in 24 px from right and fades; target ring starts simultaneously.", 180, "SFX-UI-005", "Fade/instant appear; no slide."),
    ("hint-out", "Hint closes", "Panel slides out 18 px and fades; target ring fades.", 140, "SFX-UI-002", "Instant close."),
], "SCR-HINT-01")
ui_rows("ANM-UI-006", "Story overlay", 512, 192, 6, 3, [
    ("story-in", "Story beat starts", "Letterbox bars close 180 ms; text panel rises 16 px; portrait fades in.", 280, "SFX-UI-006", "Instant letterbox + fade; no rise."),
    ("story-out", "Story beat closes", "Bars open and text fades over 180 ms.", 180, "SFX-UI-002", "Instant close."),
    ("story-advance", "Advance line", "Current line fades 60 ms and next line fades in 90 ms; small page-turn icon appears.", 150, "SFX-UI-006", "Instant text swap."),
], "SCR-STORY-01")
ui_rows("ANM-UI-007", "Choice card / Power Ring wedge", 512, 640, 6, 3, [
    ("choice-in", "Choice screen or Power Ring opens", "Cards rise staggered 60 ms apart and settle; Power Ring wedges fade in radially.", 320, "SFX-UI-007", "Fade in; no stagger/rise."),
    ("choice-select", "Card or wedge selected", "Selected element lifts 6 px, check badge pops 2 px, border glows.", 180, "SFX-UI-007", "Static selected border + check; no lift."),
    ("choice-confirm", "Selection confirmed", "Selected card settles 2 px and gold check stamp appears.", 360, "SFX-UI-017", "Static stamp; no scale."),
], "SCR-CHOICE-01, SCR-GAME-01 Power Ring")
ui_rows("ANM-UI-008", "Fragile warning / pulse meter", 256, 256, 6, 3, [
    ("fragile-warning", "Fragile node selected/approached", "Fragile chip switches to zigzag rust band; triangle icon appears; two gentle opacity pulses.", 160, "SFX-UI-009", "Static zigzag band + triangle icon + text."),
    ("fragile-overload", "Selection would exceed fragile limit", "Overshoot warning shows cross-triangle icon and rust zigzag; no screen flash.", 220, "SFX-UI-009", "Static overshoot icon + text 'exceeds limit'."),
], "SCR-GAME-01")
ui_rows("ANM-UI-009", "Panel / popup", 512, 512, 6, 3, [
    ("panel-in", "Side panel opens", "Panel slides in 24 px/fades with shadow settling.", 200, "SFX-UI-002", "Fade in; no slide."),
    ("panel-out", "Side panel closes", "Panel fades out 140 ms.", 140, "SFX-UI-002", "Instant close."),
    ("popup-in", "Modal opens", "Modal scales 0.97→1.0 (no bounce) and fades over 220 ms; background dims to 60% over 180 ms.", 220, "SFX-UI-002", "Fade + dim; no scale."),
    ("popup-out", "Modal closes", "Modal fades 140 ms and dim lifts.", 140, "SFX-UI-002", "Instant close."),
], "SCR-LEVEL-INTRO-01, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-SYSTEM-01, SCR-BACKLASH-01")
ui_rows("ANM-UI-010", "Toggle / slider / tab", 256, 128, 6, 3, [
    ("toggle-on", "Toggle on", "Knob slides right 44 px over 120 ms; check glyph fades in; On label appears.", 120, "SFX-UI-010", "Instant on state."),
    ("toggle-off", "Toggle off", "Knob slides left 44 px; cross glyph fades in; Off label appears.", 120, "SFX-UI-010", "Instant off state."),
    ("slider-track", "Slider changes", "Thumb moves to 5% increment; track fills; tick mark snaps.", 80, "SFX-UI-011", "Instant value redraw."),
    ("tab-switch", "Tab selected", "Selected underline slides to new tab over 160 ms; content cross-fades 120 ms.", 160, "SFX-UI-012", "Instant tab select + content swap."),
], "SCR-SETTINGS-01, SCR-ECHO-ARCHIVE-01")
ui_rows("ANM-UI-011", "Map nodes / path / avatar", 192, 192, 6, 3, [
    ("node-idle", "Available node resting", "Medallion highlight drifts gently; unlock condition text static.", 2600, "SFX-UI-001", "Static node."),
    ("node-locked", "Node locked", "Lock glyph shown; one gentle horizontal nudge when selected (2 px, twice), no colour-only state.", 300, "SFX-UI-014", "Static lock glyph + text; no nudge."),
    ("node-unlock", "Node becomes available", "Medallion flips/rises 6 px and check/lock glyph swaps; 8 gold sparks.", 420, "SFX-UI-004", "Instant state swap + check glyph."),
    ("path-draw", "Chapter path connects", "Gold pulse rail draws from prior node to next over 600 ms.", 600, "SFX-UI-012", "Path appears fully drawn instantly."),
    ("avatar-move", "Focus moves to node", "Small Nomi head medallion hops node to node along rail.", 420, "SFX-UI-001", "Avatar appears at focused node instantly."),
], "SCR-MAP-01")
ui_rows("ANM-UI-012", "Splash / screen transitions", 512, 288, 6, 3, [
    ("title-logo-in", "Splash logo appears", "Logo rises 10 px and fades in over 400 ms with a soft glow sweep.", 400, "MUS-013", "Static logo fade-in."),
    ("screen-fade-in", "Screen active", "Screen fades from 0→100% opacity over 300 ms.", 300, "SFX-UI-013", "Instant fade 100 ms."),
    ("screen-fade-out", "Screen leaves", "Screen fades to background over 220 ms.", 220, "SFX-UI-013", "Instant cut/fade 80 ms."),
    ("loading-spinner", "Loading", "Small brass gear spinner rotates 360° over 1200 ms; caption static.", 1200, "SFX-UI-013", "Static gear icon + loading text."),
    ("splash-breathe", "Splash idle", "Subtle steam glow breathes in opacity 80→100% over 2400 ms loop.", 2400, "MUS-013", "Static splash background."),
], "SCR-SPLASH-01, screen transitions")
ui_rows("ANM-UI-014", "Echo Archive / counters", 384, 96, 6, 3, [
    ("echo-list-row", "Echo Archive row appears/selected", "Row fades in 120 ms; selected row highlights with 2 px amber underline and icon.", 160, "SFX-UI-015", "Instant row state."),
    ("reward-count", "Counter increments", "Numeric label counts up visibly over 300 ms (not flashing); progress bar fills.", 300, "SFX-UI-015", "Numeric label jumps to final value; static bar."),
], "SCR-ECHO-ARCHIVE-01, SCR-SOLVED-01, SCR-MAP-01")
ui_rows("ANM-UI-015", "Solved card", 512, 512, 8, 4, [
    ("solved-in", "Level Solved", "Card rises 24 px and fades in; medallion check draws; stats count up; sparks VFX runs separately.", 420, "SFX-WIN-001", "Static card appears with final numbers and check medallion; no rise/sparks."),
], "SCR-SOLVED-01")
ui_rows("ANM-UI-016", "Backlash modal", 512, 512, 6, 3, [
    ("backlash-in", "Backlash", "Modal fades in 260 ms; cracked-bell icon eases upright 8 degrees; no screen shake or red flash.", 260, "SFX-GP-014", "Instant modal + static upright icon."),
    ("backlash-out", "Backlash dismissed", "Modal fades out 180 ms.", 180, "SFX-UI-002", "Instant close."),
], "SCR-BACKLASH-01")
ui_rows("ANM-UI-017", "Toast", 384, 96, 4, 2, [
    ("toast-in", "Toast appears", "Toast slides down 12 px and fades in 200 ms at top-right; does not block input.", 200, "SFX-UI-004", "Static toast appears for 4 s; no slide."),
    ("toast-out", "Toast dismisses", "Toast fades out 160 ms.", 160, "SFX-UI-004", "Instant hide."),
], "SCR-MAP-01, SCR-GAME-01, SCR-SOLVED-01")
ui_rows("ANM-UI-018", "Tutorial / focus", 192, 192, 4, 2, [
    ("focus-ring-loop", "Tutorial highlight target", "Ring pulses between 92% and 100% scale over 900 ms loop; label beside it.", 900, "SFX-UI-005", "Static ring + label; no pulse."),
    ("tutorial-nudge", "Wrong tutorial input", "Hand/arrow nudges 6 px toward correct control and returns; one soft hint tick.", 360, "SFX-UI-005", "Static arrow + text hint."),
], "Tutorial overlays, SCR-GAME-01")
ui_rows("ANM-UI-019", "Epilogue / credits", 960, 540, 6, 3, [
    ("epilogue-card-in", "Epilogue screen opens", "Final illustration fades in with gentle 8 px rise; text panel settles.", 700, "SFX-UI-017", "Static illustration and text fade-in; no rise."),
    ("credits-roll", "Credits scroll", "Credits column loops slowly; content fully readable with manual scroll always available.", 18000, "MUS-012", "No auto-scroll; manual scroll only."),
], "SCR-EPILOGUE-01, SCR-CREDITS-01")
ui_rows("ANM-UI-020", "Pause panel", 512, 512, 6, 3, [
    ("pause-in", "Pause opens", "Side panel slides in 24 px and fades; background dims to 55%; focus moves to Resume.", 200, "SFX-UI-019", "Fade/instant panel; no slide."),
    ("pause-out", "Pause closes", "Panel fades 160 ms; dim lifts; focus returns to prior HUD/gameplay.", 160, "SFX-UI-002", "Instant close."),
], "SCR-PAUSE-01")

if __name__ == "__main__":
    print(len(ANIMS), "animations")
