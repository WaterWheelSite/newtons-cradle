"""Level definitions, metadata and solver for Newton's Cradle: The Last Echo."""

CHAPTERS = [
    {"id": "CHAP-01", "number": 1, "title": "The First Impact", "region": "The Quiet Workshop", "music": "MUS-003"},
    {"id": "CHAP-02", "number": 2, "title": "The Sleeping World", "region": "Mossbell Reach", "music": "MUS-004"},
    {"id": "CHAP-03", "number": 3, "title": "The Endless Reaction", "region": "The Long Ring", "music": "MUS-005"},
    {"id": "CHAP-04", "number": 4, "title": "The Final Motion", "region": "The First Cradle", "music": "MUS-007"},
]


def S(id, mass, left=None, right=None, dirs=("L", "R")):
    return {"id": id, "mass": mass, "outLeft": left, "outRight": right, "strikeDirections": list(dirs)}


def O(to, direction, momentum):
    return {"to": to, "direction": direction, "momentum": momentum}


def G(id, threshold, accept, fragile=None, outputs=(), optional=False, echo=None, archetype="gate"):
    return {"id": id, "kind": "gate", "archetype": archetype, "threshold": threshold, "acceptDirection": accept,
            "fragileLimit": fragile, "outputs": list(outputs), "optional": optional, "echoId": echo}


def L(id, threshold, accept, archetype, outputs=(), fragile=None):
    return {"id": id, "kind": "living", "archetype": archetype, "threshold": threshold, "acceptDirection": accept,
            "fragileLimit": fragile, "outputs": list(outputs), "optional": False, "echoId": None}


def R(id, accept, capacity, out_target, out_dir, fragile=None, min_release=1):
    return {"id": id, "kind": "resonance", "archetype": "resonator", "acceptDirection": accept, "capacity": capacity,
            "fragileLimit": fragile, "outTarget": out_target, "outDirection": out_dir, "minRelease": min_release,
            "threshold": None, "outputs": [], "optional": False, "echoId": None}


def strike(sphere, direction, power):
    return {"action": "strike", "sphere": sphere, "direction": direction, "power": power}


def release(node):
    return {"action": "release", "node": node}


def goal(required=(), any_of=None, count=2):
    return {"required": list(required), "anyOf": ({"nodes": list(any_of), "count": count} if any_of else None)}


def lvl(id, chapter, index, title, tier, type_, backlash, est, music, before, after, restore, opt_count,
        spheres, nodes, goals, solution, new_element, goal_text, solution_text, target_first_try, avg_min, psych_target, sample=None):
    return {
        "id": id, "chapter": chapter, "index": index, "title": title, "titleKey": f"level.{id}.title",
        "tier": tier, "type": type_, "backlashEnabled": backlash, "winEnabled": True,
        "estimatedMinutes": est, "actionBudget": 0, "minSolutionActions": len(solution),
        "music": music, "storyBefore": before, "storyAfter": after, "restorationMilestone": restore,
        "optionalEchoCount": opt_count, "spheres": spheres, "nodes": nodes, "goals": goals,
        "hintSolution": solution, "newElement": new_element, "goalText": goal_text, "solutionText": solution_text,
        "targetFirstTry": target_first_try, "avgMin": avg_min, "psychTarget": psych_target, "sample": sample,
    }


LEVELS = [
    lvl("LVL-01-01", "CHAP-01", 1, "The First Nudge", "Tutorial", "Tutorial", False, 3, "MUS-003", [], ["STB-002"], "RESTORE-01A", 0,
        [S("S1", 1, right="G1", dirs=("R",))],
        [G("G1", 1, "R", archetype="workshop_gate")],
        goal(required=["G1"]),
        [strike("S1", "R", 1)],
        "Strike Posts and the Power Ring",
        "G1 active. Strike S1 to the right with power 1 (light sphere P=1×1=1).",
        "Strike S1 R power 1 → P=1 reaches G1 (threshold 1) and opens the workshop gate.",
        "95%", "3", "First competence and cause/effect; safe no-backlash tutorial."),
    lvl("LVL-01-02", "CHAP-01", 2, "Heavier Than It Looks", "Tutorial", "Tutorial", False, 3, "MUS-003", [], ["STB-003"], "RESTORE-01B", 0,
        [S("S1", 3, right="G1", dirs=("R",))],
        [G("G1", 6, "R", archetype="bell_gate")],
        goal(required=["G1"]),
        [strike("S1", "R", 2)],
        "Heavy spheres multiply power into momentum; choose enough motion",
        "G1 active (threshold 6). S1 is heavy (mass 3): power 2 gives P=3×2=6; power 1 gives only 3.",
        "Strike S1 R power 2 → P=6 meets G1 threshold 6.",
        "90%", "3", "Mass insight: same power on a heavy sphere carries more momentum, but power 1 is not enough."),
    lvl("LVL-01-03", "CHAP-01", 3, "The Long Shaft", "Tutorial", "Tutorial", False, 4, "MUS-003", [], ["STB-004"], None, 0,
        [S("S1", 1, right="S2", dirs=("R",)), S("S2", 1, right="S3", dirs=()), S("S3", 1, right="G1", dirs=())],
        [G("G1", 2, "R", archetype="workshop_gate")],
        goal(required=["G1"]),
        [strike("S1", "R", 2)],
        "Chain spheres: one pulse travels down a line",
        "G1 active. Strike S1 R power 2: P=2 passes through light spheres S2 and S3 unchanged to G1.",
        "Strike S1 R power 2 → S2 receives 2, emits 2 → S3 emits 2 → G1 (threshold 2) active.",
        "90%", "4", "Chain-reaction insight; nothing moves alone."),
    lvl("LVL-01-04", "CHAP-01", 4, "The Forked Path", "Easy", "Standard", True, 4, "MUS-003", [], ["STB-005"], None, 0,
        [S("S1", 2, left="G_L", right="G_R", dirs=("L", "R"))],
        [G("G_L", 2, "L", archetype="left_gate"), G("G_R", 2, "R", archetype="right_gate")],
        goal(required=["G_L", "G_R"]),
        [strike("S1", "L", 1), strike("S1", "R", 1)],
        "Directional impact: left and right posts send the pulse different ways",
        "G_L and G_R active. S1 is medium (mass 2): power 1 gives P=2 in either chosen direction.",
        "Strike S1 L power 1 → G_L active; strike S1 R power 1 → G_R active.",
        "85%", "4", "Directional agency and reading the two target lanes."),
    lvl("LVL-01-05", "CHAP-01", 5, "The Echo Jar", "Medium", "Standard", True, 5, "MUS-003", [], ["STB-006"], "RESTORE-02", 0,
        [S("S1", 1, right="R1", dirs=("R",))],
        [R("R1", "R", 4, "G1", "R"), G("G1", 4, "R", archetype="workshop_gate")],
        goal(required=["G1"]),
        [strike("S1", "R", 2), strike("S1", "R", 2), release("R1")],
        "Resonance node: store movement, release it later",
        "G1 active. Charge R1 with two strikes of power 2 (2+2=4, capacity 4), then release R1 to send P=4 to G1 (threshold 4).",
        "Strike S1 R power 2 twice → R1 charge 4; release R1 → P=4 to G1 active.",
        "75%", "5", "Stored-motion insight and planning across multiple actions."),
    lvl("LVL-01-06", "CHAP-01", 6, "The Quiet Bench", "Easy", "Relax", False, 5, "MUS-003", [], ["STB-007"], None, 1,
        [S("S1", 1, right="G1", dirs=("R",)), S("S2", 2, left="G2", dirs=("L",)), S("S3", 3, right="G3", dirs=("R",)), S("S4", 1, right="E1", dirs=("R",))],
        [G("G1", 2, "R", archetype="bench_gate"), G("G2", 4, "L", archetype="bench_gate"), G("G3", 6, "R", archetype="bench_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-001", archetype="echo")],
        goal(required=[], any_of=["G1", "G2", "G3"], count=2),
        [strike("S1", "R", 2), strike("S2", "L", 2)],
        "Relax: any two of three bells; no Backlash",
        "Any 2 of G1, G2, G3 active. Strike S1 R power 2 (P=2) and S2 L power 2 (P=4).",
        "Strike S1 R power 2 → G1; strike S2 L power 2 → G2. Optional Echo-001: strike S4 R power 1.",
        "90%", "5", "Calm and autonomy; optional Echo preview."),
    lvl("LVL-02-01", "CHAP-02", 1, "The Sleeping Bird", "Medium", "Standard", True, 4, "MUS-006", ["STB-008"], ["STB-009"], None, 0,
        [S("S1", 1, right="L1", dirs=("R",))],
        [L("L1", 2, "R", "bird", outputs=[O("G1", "R", 2)]), G("G1", 2, "R", archetype="perch_gate")],
        goal(required=["L1", "G1"]),
        [strike("S1", "R", 2)],
        "Living mechanism accumulates motion, wakes and fires outputs",
        "L1 (Tik the bird) and G1 active. A single P=2 strike fills L1's threshold 2; L1 wakes and emits P=2 to G1.",
        "Strike S1 R power 2 → L1 active → L1 emits 2 to G1 active.",
        "75%", "4", "Relatedness; living mechanism as partner, not switch."),
    lvl("LVL-02-02", "CHAP-02", 2, "The Slow Shell", "Medium", "Standard", True, 5, "MUS-004", [], ["STB-010"], "RESTORE-03", 1,
        [S("S_A", 1, left="L1", dirs=("L",)), S("S_B", 1, left="L1", dirs=("L",)), S("S_C", 1, right="E1", dirs=("R",))],
        [L("L1", 4, "L", "turtle", outputs=[O("G1", "L", 2)]), G("G1", 2, "L", archetype="shell_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-002", archetype="echo")],
        goal(required=["L1", "G1"]),
        [strike("S_A", "L", 2), strike("S_B", "L", 2)],
        "Accumulating motion across two impacts; optional Echo",
        "L1 and G1 active. L1 (turtle) needs stored 4: strike S_A L power 2 (2) and S_B L power 2 (2) → wake → emits 2 to G1.",
        "Strike S_A L power 2; strike S_B L power 2 → L1 active → G1 active. Optional Echo-002: strike S_C R power 1.",
        "70%", "5", "Accumulation and patience; gentle creature payoff."),
    lvl("LVL-02-03", "CHAP-02", 3, "The Giant's Hand", "Medium", "Standard", True, 4, "MUS-004", [], ["STB-011"], None, 0,
        [S("S1", 3, right="L1", dirs=("R",))],
        [L("L1", 6, "R", "giant", outputs=[O("G1", "R", 3), O("G2", "R", 3)]), G("G1", 3, "R", archetype="hand_gate"), G("G2", 3, "R", archetype="hand_gate")],
        goal(required=["L1", "G1", "G2"]),
        [strike("S1", "R", 2)],
        "Fan-out: one living activation opens two paths",
        "L1, G1, G2 active. Heavy S1 at power 2 yields P=6, waking the giant (threshold 6), which emits 3 to both gates.",
        "Strike S1 R power 2 → L1 active → G1 and G2 active.",
        "70%", "4", "Scale and consequence; one decision wakes a giant and two paths."),
    lvl("LVL-02-04", "CHAP-02", 4, "The Heart's First Beat", "Hard", "Standard", True, 6, "MUS-004", [], ["STB-012"], "RESTORE-04", 0,
        [S("S1", 1, right="R1", dirs=("R",)), S("S2", 1, right="R1", dirs=("R",))],
        [R("R1", "R", 6, "L1", "R"), L("L1", 6, "R", "heart", outputs=[O("G1", "R", 4), O("G2", "R", 4)]),
         G("G1", 4, "R", archetype="heart_gate"), G("G2", 4, "R", archetype="heart_gate")],
        goal(required=["L1", "G1", "G2"]),
        [strike("S1", "R", 3), strike("S2", "R", 3), release("R1")],
        "Store motion across two light sources, then wake the mechanical heart",
        "L1, G1, G2 active. Charge R1 with S1 power 3 (P=3) and S2 power 3 (P=3) = 6; release R1 to wake the heart (threshold 6), which sends 4 to both gates.",
        "Strike S1 R power 3; strike S2 R power 3 → R1 charge 6; release R1 → L1 active → G1 and G2 active.",
        "60%", "6", "Synthesis of resonance and living mechanisms; city-scale payoff."),
    lvl("LVL-02-05", "CHAP-02", 5, "The Hushed Orchard", "Easy", "Relax", False, 5, "MUS-004", [], ["STB-013"], None, 1,
        [S("S1", 1, right="G1", dirs=("R",)), S("S2", 2, left="G2", dirs=("L",)), S("S3", 3, right="G3", dirs=("R",)), S("S4", 1, right="E1", dirs=("R",))],
        [G("G1", 2, "R", archetype="orchard_gate"), G("G2", 4, "L", archetype="orchard_gate"), G("G3", 3, "R", archetype="orchard_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-003", archetype="echo")],
        goal(required=[], any_of=["G1", "G2", "G3"], count=2),
        [strike("S1", "R", 2), strike("S2", "L", 2)],
        "Relax: any two of three orchard bells; no Backlash",
        "Any 2 of G1, G2, G3 active. Strike S1 R power 2 → G1; strike S2 L power 2 → G2.",
        "Strike S1 R power 2; strike S2 L power 2. Optional Echo-003: strike S4 R power 1.",
        "90%", "5", "Calm after Chapter 2 ramp; optional Echo."),
    lvl("LVL-02-06", "CHAP-02", 6, "The Waking Menagerie", "Hard", "Story-Boss", True, 7, "MUS-006", [], ["STB-014"], None, 0,
        [S("S1", 1, right="R1", dirs=("R",))],
        [R("R1", "R", 6, "L_bird", "R"), L("L_bird", 2, "R", "bird", outputs=[O("L_turtle", "R", 4)]),
         L("L_turtle", 4, "R", "turtle", outputs=[O("L_giant", "R", 6)]),
         L("L_giant", 6, "R", "giant", outputs=[O("G1", "R", 4)]), G("G1", 4, "R", archetype="menagerie_gate")],
        goal(required=["L_bird", "L_turtle", "L_giant", "G1"]),
        [strike("S1", "R", 2), release("R1")],
        "A single stored release wakes bird, turtle, giant and gate in sequence; outputs grow the chain",
        "All four nodes active. Strike S1 R power 2 → R1 charge 2; release R1 → L_bird (threshold 2) wakes and emits 4 → L_turtle (threshold 4) emits 6 → L_giant (threshold 6) emits 4 → G1 (threshold 4).",
        "Strike S1 R power 2 → R1 charge 2; release R1 → L_bird → L_turtle → L_giant → G1.",
        "55%", "7", "Chapter 2 climax; chain of living creatures and emotional payoff."),
    lvl("LVL-03-01", "CHAP-03", 1, "The First Fracture", "Medium", "Standard", True, 4, "MUS-005", ["STB-015"], ["STB-016"], "RESTORE-05", 0,
        [S("S1", 2, right="G1", dirs=("R",))],
        [G("G1", 4, "R", fragile=4, archetype="fragile_gate")],
        goal(required=["G1"]),
        [strike("S1", "R", 2)],
        "Fragile nodes and Backlash: too much force rings out",
        "G1 active without Backlash. G1 threshold 4, fragile limit 4: S1 power 2 yields P=4 (safe); power 3 yields P=6 > 4 (Backlash).",
        "Strike S1 R power 2 → P=4 meets threshold and fragile limit → G1 active.",
        "70%", "4", "Careful force: 'enough is not the same as more'."),
    lvl("LVL-03-02", "CHAP-03", 2, "The Measured Blow", "Medium", "Standard", True, 4, "MUS-005", [], ["STB-017"], None, 0,
        [S("S1", 3, left="G_L", right="G_R", dirs=("L", "R"))],
        [G("G_L", 3, "L", fragile=3, archetype="fragile_gate"), G("G_R", 6, "R", fragile=6, archetype="fragile_gate")],
        goal(required=["G_L", "G_R"]),
        [strike("S1", "L", 1), strike("S1", "R", 2)],
        "Different safe powers for two fragile gates on one heavy sphere",
        "G_L and G_R active. Heavy S1: left power 1 gives P=3 (safe for limit 3); right power 2 gives P=6 (safe for limit 6).",
        "Strike S1 L power 1 → G_L; strike S1 R power 2 → G_R.",
        "65%", "4", "Power calibration and direction; fragile limits readable before acting."),
    lvl("LVL-03-03", "CHAP-03", 3, "The Sifting Shaft", "Hard", "Standard", True, 7, "MUS-005", [], ["STB-018"], None, 1,
        [S("S1", 3, right="S2", dirs=("R",)), S("S2", 2, right="G1", dirs=()), S("S3", 1, left="R1", dirs=("L",)), S("S4", 1, right="E1", dirs=("R",))],
        [G("G1", 6, "R", fragile=6, archetype="fragile_gate"), R("R1", "L", 4, "G2", "L"), G("G2", 4, "L", fragile=4, archetype="fragile_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-004", archetype="echo")],
        goal(required=["G1", "G2"]),
        [strike("S1", "R", 2), strike("S3", "L", 2), strike("S3", "L", 2), release("R1")],
        "Mass quantization through a medium sphere; fragile limit 6; resonance charge 4",
        "G1 and G2 active. S1 power 2 gives P=6; S2 (mass 2) keeps P_out=2×floor(6/2)=6 → G1 (limit 6). Charge R1 with two S3 L power 2 strikes (2+2=4), release → G2 (threshold/limit 4).",
        "Strike S1 R power 2 → S2 → G1 (6); strike S3 L power 2 twice → R1 4; release R1 → G2 (4). Optional Echo-004: strike S4 R power 1.",
        "60%", "7", "Mass quantization and careful charge; optional echo."),
    lvl("LVL-03-04", "CHAP-03", 4, "The Echo Chamber", "Hard", "Standard", True, 7, "MUS-005", [], ["STB-019"], "RESTORE-06", 1,
        [S("S1", 2, left="R1", dirs=("L",)), S("S4", 1, right="G3", dirs=("R",)), S("S5", 1, right="E1", dirs=("R",))],
        [R("R1", "L", 6, "G1", "L"), G("G1", 6, "L", fragile=6, archetype="fragile_gate", outputs=[O("R2", "L", 4)]),
         R("R2", "L", 4, "G2", "L"), G("G2", 4, "L", fragile=4, archetype="fragile_gate"),
         G("G3", 2, "R", fragile=2, archetype="fragile_gate"), G("E1", 1, "R", optional=True, echo="ECHO-005", archetype="echo")],
        goal(required=["G1", "G2", "G3"]),
        [strike("S1", "L", 3), release("R1"), release("R2"), strike("S4", "R", 2)],
        "Two chained resonators and a separate fragile exact-hit gate",
        "G1, G2, G3 active. S1 L power 3 → P=6 into R1; release R1 → G1 (6) → charges R2 by 4; release R2 → G2 (4); S4 R power 2 → G3 (P=2, limit 2).",
        "Strike S1 L power 3; release R1; release R2; strike S4 R power 2. Optional Echo-005: strike S5 R power 1.",
        "55%", "7", "Multi-stage stored motion and exact fragile control."),
    lvl("LVL-03-05", "CHAP-03", 5, "The Quiet Between", "Easy", "Relax", False, 5, "MUS-005", [], ["STB-020"], None, 1,
        [S("S1", 1, right="G1", dirs=("R",)), S("S2", 2, left="G2", dirs=("L",)), S("S3", 3, right="L_bird", dirs=("R",)), S("S4", 1, right="E1", dirs=("R",))],
        [G("G1", 2, "R", archetype="vault_gate"), G("G2", 4, "L", archetype="vault_gate"),
         L("L_bird", 3, "R", "bird", outputs=[O("G3", "R", 2)]), G("G3", 2, "R", archetype="vault_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-006", archetype="echo")],
        goal(required=[], any_of=["G1", "G2", "G3"], count=2),
        [strike("S1", "R", 2), strike("S2", "L", 2)],
        "Relax: any two of three vault bells; no Backlash",
        "Any 2 of G1, G2, G3 active. S1 R power 2 → G1; S2 L power 2 → G2.",
        "Strike S1 R power 2; strike S2 L power 2. Optional Echo-006: strike S4 R power 1.",
        "90%", "5", "Relief before the truth; optional Echo."),
    lvl("LVL-03-06", "CHAP-03", 6, "The Endless Reaction", "Expert", "Story-Boss", True, 9, "MUS-005", [], ["STB-021"], None, 1,
        [S("S1", 3, right="S2", dirs=("R",)), S("S2", 2, right="G1", dirs=()), S("S3", 1, right="R1", dirs=("R",)),
         S("S6", 1, left="R2", dirs=("L",)), S("S7", 1, right="E1", dirs=("R",))],
        [G("G1", 6, "R", fragile=6, archetype="fragile_gate", outputs=[O("R1", "R", 4)]),
         R("R1", "R", 6, "L1", "R"), L("L1", 6, "R", "giant", outputs=[O("G2", "R", 4), O("G3", "R", 4)]),
         G("G2", 4, "R", fragile=4, archetype="fragile_gate"), G("G3", 4, "R", fragile=4, archetype="fragile_gate", outputs=[O("R2", "L", 3)]),
         R("R2", "L", 6, "G5", "L"), G("G5", 6, "L", fragile=6, archetype="fragile_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-007", archetype="echo")],
        goal(required=["G1", "L1", "G2", "G3", "G5"]),
        [strike("S1", "R", 2), strike("S3", "R", 2), release("R1"), strike("S6", "L", 3), release("R2")],
        "Full Chapter 3 synthesis: mass chain, fragile gates, giant, two resonators, direction split",
        "G1, L1, G2, G3, G5 active. S1 R power 2 → S2 → G1 (6, limit 6) → R1 +4; S3 R power 2 → R1 6; release R1 → giant wakes → G2 (4, limit 4) and G3 (4, limit 4) → R2 +3; S6 L power 3 → R2 6; release R2 → G5 (6, limit 6).",
        "Strike S1 R power 2; strike S3 R power 2; release R1; strike S6 L power 3; release R2. Optional Echo-007: strike S7 R power 1.",
        "50%", "9", "Midpoint mastery: a five-action cascade across every Chapter 3 system."),
    lvl("LVL-04-01", "CHAP-04", 1, "The Open Gate", "Hard", "Standard", True, 6, "MUS-007", ["STB-022"], ["STB-023"], None, 1,
        [S("S1", 2, left="G1", right="G2", dirs=("L", "R")), S("S2", 1, right="R1", dirs=("R",)), S("S3", 1, left="E1", dirs=("L",))],
        [G("G1", 4, "L", fragile=4, archetype="fragile_gate", outputs=[O("R1", "R", 4)]), G("G2", 4, "R", fragile=4, archetype="fragile_gate"),
         R("R1", "R", 6, "G3", "R"), G("G3", 6, "R", fragile=6, archetype="fragile_gate"),
         G("E1", 1, "L", optional=True, echo="ECHO-008", archetype="echo")],
        goal(required=["G1", "G2", "G3"]),
        [strike("S1", "L", 2), strike("S1", "R", 2), strike("S2", "R", 2), release("R1")],
        "Both directions of one medium sphere feed separate fragile gates and a resonator",
        "G1, G2, G3 active. S1 L power 2 → G1 (4) → R1 +4; S1 R power 2 → G2 (4); S2 R power 2 → R1 6; release R1 → G3 (6).",
        "Strike S1 L power 2; strike S1 R power 2; strike S2 R power 2; release R1. Optional Echo-008: strike S3 L power 1.",
        "55%", "6", "Choice of direction, exact fragile limits and delayed release."),
    lvl("LVL-04-02", "CHAP-04", 2, "The Double Cradle", "Hard", "Standard", True, 7, "MUS-007", [], ["STB-024"], None, 1,
        [S("S1", 3, right="S2", dirs=("R",)), S("S2", 1, right="G1", dirs=()),
         S("S4", 1, right="R2", dirs=("R",)), S("S5", 1, left="E1", dirs=("L",))],
        [G("G1", 6, "R", fragile=6, archetype="fragile_gate", outputs=[O("R1", "R", 4)]),
         R("R1", "R", 6, "L1", "R"), L("L1", 3, "R", "bird", outputs=[O("R2", "R", 3)]),
         R("R2", "R", 6, "G2", "R"), G("G2", 6, "R", fragile=6, archetype="fragile_gate"),
         G("E1", 1, "L", optional=True, echo="ECHO-009", archetype="echo")],
        goal(required=["G1", "L1", "G2"]),
        [strike("S1", "R", 2), strike("S4", "R", 3), release("R1"), release("R2")],
        "Two linked resonators around a living relay; release timing matters",
        "G1, L1, G2 active. S1 R power 2 → S2 → G1 (6) → R1 +4; S4 R power 3 → R2 +3; release R1 (charge 4) → Tik wakes → R2 +3 = 6; release R2 → G2 (6).",
        "Strike S1 R power 2; strike S4 R power 3; release R1; release R2. Optional Echo-009: strike S5 L power 1.",
        "50%", "7", "Resonator-to-living-to-resonator cadence; careful power3 on light sphere only."),
    lvl("LVL-04-03", "CHAP-04", 3, "The Lifting Choir", "Hard", "Standard", True, 7, "MUS-007", [], ["STB-025"], None, 1,
        [S("S1", 1, right="L_bird", dirs=("R",)), S("S2", 2, left="L_turtle", dirs=("L",)), S("S3", 3, right="L_giant", dirs=("R",)), S("S4", 1, left="E1", dirs=("L",))],
        [L("L_bird", 2, "R", "bird", fragile=3, outputs=[O("R1", "R", 2)]),
         L("L_turtle", 4, "L", "turtle", fragile=4, outputs=[O("R1", "R", 2)]),
         L("L_giant", 6, "R", "giant", fragile=6, outputs=[O("R1", "R", 2)]),
         R("R1", "R", 6, "G1", "R"), G("G1", 6, "R", fragile=6, archetype="fragile_gate"),
         G("E1", 1, "L", optional=True, echo="ECHO-010", archetype="echo")],
        goal(required=["L_bird", "L_turtle", "L_giant", "G1"]),
        [strike("S1", "R", 2), strike("S2", "L", 2), strike("S3", "R", 2), release("R1")],
        "Three living mechanisms each contribute 2 to a shared resonator",
        "L_bird, L_turtle, L_giant and G1 active. S1 R power 2 (P=2 ≤3) → bird; S2 L power 2 (P=4 ≤4) → turtle; S3 R power 2 (P=6 ≤6) → giant; each emits 2 to R1 (charge 6); release R1 → G1 (6).",
        "Strike S1 R power 2; strike S2 L power 2; strike S3 R power 2; release R1. Optional Echo-010: strike S4 L power 1.",
        "50%", "7", "Community of creatures sharing a beat; fragile choices teach restraint."),
    lvl("LVL-04-04", "CHAP-04", 4, "The Still Orchard", "Easy", "Relax", False, 5, "MUS-007", [], ["STB-026"], None, 1,
        [S("S1", 1, right="G1", dirs=("R",)), S("S2", 2, left="G2", dirs=("L",)), S("S3", 3, right="L_bird", dirs=("R",)), S("S4", 1, right="E1", dirs=("R",))],
        [G("G1", 2, "R", archetype="orchard_gate"), G("G2", 4, "L", archetype="orchard_gate"),
         L("L_bird", 3, "R", "bird", outputs=[O("G3", "R", 2)]), G("G3", 2, "R", archetype="orchard_gate"),
         G("E1", 1, "R", optional=True, echo="ECHO-011", archetype="echo")],
        goal(required=[], any_of=["G1", "G2", "G3"], count=2),
        [strike("S1", "R", 2), strike("S2", "L", 2)],
        "Relax: any two of three orchard bells; no Backlash",
        "Any 2 of G1, G2, G3 active. S1 R power 2 → G1; S2 L power 2 → G2.",
        "Strike S1 R power 2; strike S2 L power 2. Optional Echo-011: strike S4 R power 1.",
        "90%", "5", "Calm before the final ascent; optional Echo."),
    lvl("LVL-04-05", "CHAP-04", 5, "The Cartographer's Cadence", "Hard", "Bonus-Spectacle", True, 7, "MUS-007", [], ["STB-027"], "RESTORE-07", 1,
        [S("S1", 3, right="S2", dirs=("R",)), S("S2", 2, right="G1", dirs=()), S("S3", 1, right="R1", dirs=("R",)),
         S("S4", 1, right="R2", dirs=("R",)), S("S5", 1, left="E1", dirs=("L",))],
        [G("G1", 6, "R", fragile=6, archetype="fragile_gate", outputs=[O("R1", "R", 3)]),
         R("R1", "R", 6, "L1", "R"), L("L1", 6, "R", "turtle", fragile=6, outputs=[O("G2", "R", 4), O("R2", "R", 3)]),
         G("G2", 4, "R", fragile=4, archetype="fragile_gate"), R("R2", "R", 6, "G3", "L"), G("G3", 6, "L", fragile=6, archetype="fragile_gate"),
         G("E1", 1, "L", optional=True, echo="ECHO-012", archetype="echo")],
        goal(required=["G1", "L1", "G2", "G3"]),
        [strike("S1", "R", 2), strike("S3", "R", 3), release("R1"), strike("S4", "R", 3), release("R2")],
        "Bonus spectacle: mass chain, resonator, turtle fan-out, reversed-direction resonator",
        "G1, L1, G2, G3 active. S1 R power 2 → S2 → G1 (6, limit 6) → R1 +3; S3 R power 3 → R1 6; release R1 → turtle wakes (6, limit 6) → G2 (4, limit 4) and R2 +3; S4 R power 3 → R2 6; release R2 emits L 6 → G3 (6, limit 6).",
        "Strike S1 R power 2; strike S3 R power 3; release R1; strike S4 R power 3; release R2. Optional Echo-012: strike S5 L power 1.",
        "50%", "7", "Spectacle of all systems with a backward final pulse; optional Echo-012."),
    lvl("LVL-04-06", "CHAP-04", 6, "The First Cradle", "Expert", "Story-Boss", True, 11, "MUS-010", [], ["STB-028"], "RESTORE-08", 0,
        [S("S1", 1, right="G1", dirs=("R",)), S("S2", 2, left="S3", dirs=("L",)), S("S3", 3, left="G2", dirs=()),
         S("S4", 3, right="S5", dirs=("R",)), S("S5", 1, right="R2", dirs=()), S("S6", 3, left="S7", dirs=("L",)), S("S7", 2, left="G5", dirs=())],
        [G("G1", 2, "R", fragile=3, archetype="fragile_gate", outputs=[O("R1", "R", 4)]),
         G("G2", 3, "L", fragile=3, archetype="fragile_gate", outputs=[O("R1", "R", 2)]),
         R("R1", "R", 6, "L_giant", "R"), L("L_giant", 6, "R", "giant", fragile=6, outputs=[O("G3", "R", 4), O("R2", "R", 3)]),
         G("G3", 4, "R", fragile=4, archetype="fragile_gate"),
         R("R2", "R", 6, "L_heart", "R"), L("L_heart", 6, "R", "heart", fragile=6, outputs=[O("G4", "R", 6)]),
         G("G4", 6, "R", fragile=6, archetype="fragile_gate"), G("G5", 6, "L", fragile=6, archetype="fragile_gate")],
        goal(required=["G1", "G2", "G3", "L_giant", "L_heart", "G4", "G5"]),
        [strike("S1", "R", 2), strike("S2", "L", 2), release("R1"), strike("S4", "R", 1), release("R2"), strike("S6", "L", 2)],
        "Finale: directional mass chains, two resonators, giant, heart and the First Cradle gate",
        "G1, G2, G3, L_giant, L_heart, G4, G5 active. S1 R p2 → G1 (+4 to R1); S2 L p2 → S3 (mass 3) emits 3 → G2 (+2 to R1 = 6); release R1 → giant wakes → G3 and R2+3; S4 R p1 → S5 emits 3 → R2 6; release R2 → heart wakes → G4; S6 L p2 → S7 emits 6 → G5.",
        "Strike S1 R power 2; strike S2 L power 2; release R1; strike S4 R power 1; release R2; strike S6 L power 2.",
        "45%", "11", "Finale mastery and final choice; every system contributes."),
]


ACTION_BUDGETS = {
    "LVL-01-01": 5, "LVL-01-02": 5, "LVL-01-03": 6, "LVL-01-04": 7, "LVL-01-05": 9, "LVL-01-06": 9,
    "LVL-02-01": 6, "LVL-02-02": 8, "LVL-02-03": 6, "LVL-02-04": 10, "LVL-02-05": 9, "LVL-02-06": 10,
    "LVL-03-01": 6, "LVL-03-02": 7, "LVL-03-03": 10, "LVL-03-04": 10, "LVL-03-05": 9, "LVL-03-06": 12,
    "LVL-04-01": 9, "LVL-04-02": 10, "LVL-04-03": 10, "LVL-04-04": 9, "LVL-04-05": 10, "LVL-04-06": 12,
}
for _lv in LEVELS:
    _lv["actionBudget"] = ACTION_BUDGETS[_lv["id"]]

KN = {
    "caps": [
        ("spheres", 7), ("nodes", 9), ("actions", 12),
    ]
}


def clone_level(lv):
    import copy
    return copy.deepcopy(lv)


def resolve_action(level, state, action):
    """Apply one action to state dict {'active':set,'stored':dict,'charge':dict,'backlash':bool} and return (new_state, events, backlash)."""
    active = set(state["active"])
    stored = dict(state["stored"])
    charge = dict(state["charge"])
    nodes = {n["id"]: n for n in level["nodes"]}
    spheres = {s["id"]: s for s in level["spheres"]}
    events = []
    queue = []
    backlash = False

    def validate_dir(node, d):
        return node["acceptDirection"] == "Any" or node["acceptDirection"] == d

    def enqueue_pulse(target, direction, momentum):
        if target is None or momentum <= 0:
            return
        queue.append((target, direction, momentum))

    if action["action"] == "strike":
        sp = spheres[action["sphere"]]
        if action["direction"] not in sp["strikeDirections"]:
            raise ValueError("direction not available")
        if action["power"] not in (1, 2, 3):
            raise ValueError("power must be 1..3")
        p = sp["mass"] * action["power"]
        target = sp["outRight"] if action["direction"] == "R" else sp["outLeft"]
        events.append({"event": "strike", "sphere": sp["id"], "direction": action["direction"], "power": action["power"], "pulse": p})
        enqueue_pulse(target, action["direction"], p)
    elif action["action"] == "release":
        rid = action["node"]
        if rid not in nodes or nodes[rid]["kind"] != "resonance":
            raise ValueError("not a resonance node")
        if charge.get(rid, 0) < nodes[rid].get("minRelease", 1):
            raise ValueError("charge below minRelease")
        p = charge[rid]
        charge[rid] = 0
        events.append({"event": "release", "node": rid, "pulse": p, "direction": nodes[rid]["outDirection"]})
        enqueue_pulse(nodes[rid]["outTarget"], nodes[rid]["outDirection"], p)
    else:
        raise ValueError("unknown action")

    steps = 0
    while queue and not backlash:
        steps += 1
        if steps > 64:
            raise ValueError("chain queue overflow")
        target, d, p = queue.pop(0)
        if target in spheres:
            sp = spheres[target]
            v = p // sp["mass"]
            if v < 1:
                events.append({"event": "stall", "sphere": target, "pulse": p, "direction": d})
                continue
            pout = sp["mass"] * v
            events.append({"event": "sphere_pass", "sphere": target, "direction": d, "pulse_in": p, "pulse_out": pout})
            nxt = sp["outRight"] if d == "R" else sp["outLeft"]
            enqueue_pulse(nxt, d, pout)
            continue
        if target not in nodes:
            raise ValueError(f"unknown target {target}")
        node = nodes[target]
        if not validate_dir(node, d):
            events.append({"event": "deflect", "node": target, "direction": d, "pulse": p})
            continue
        frag = node.get("fragileLimit")
        if frag is not None and p > frag:
            backlash = True
            events.append({"event": "backlash", "node": target, "pulse": p, "limit": frag})
            break
        kind = node["kind"]
        if kind in ("gate", "living"):
            if target in active:
                events.append({"event": "already_active", "node": target, "pulse": p})
                continue
            if kind == "gate":
                if p < node["threshold"]:
                    events.append({"event": "insufficient", "node": target, "pulse": p, "threshold": node["threshold"]})
                    continue
                active.add(target)
                events.append({"event": "activate", "node": target, "pulse": p})
            else:
                prior = stored.get(target, 0)
                stored[target] = min(node["threshold"], prior + p)
                events.append({"event": "accumulate", "node": target, "pulse": p, "stored": stored[target], "threshold": node["threshold"]})
                if stored[target] >= node["threshold"]:
                    active.add(target)
                    events.append({"event": "activate", "node": target, "pulse": stored[target]})
                else:
                    continue
            for out in node["outputs"]:
                enqueue_pulse(out["to"], out["direction"], out["momentum"])
        elif kind == "resonance":
            prior = charge.get(target, 0)
            charge[target] = min(node["capacity"], prior + p)
            events.append({"event": "charge", "node": target, "pulse": p, "charge": charge[target], "capacity": node["capacity"]})
        else:
            raise ValueError("unknown node kind")
    if backlash:
        return state, events, True
    new_state = {"active": active, "stored": stored, "charge": charge}
    return new_state, events, False


def initial_state(level):
    return {"active": set(), "stored": {}, "charge": {}}


def goals_met(level, state):
    g = level["goals"]
    if any(n not in state["active"] for n in g["required"]):
        return False
    if g.get("anyOf"):
        if sum(1 for n in g["anyOf"]["nodes"] if n in state["active"]) < g["anyOf"]["count"]:
            return False
    return True


def state_key(state):
    return (frozenset(state["active"]), tuple(sorted(state["stored"].items())), tuple(sorted(state["charge"].items())))


def state_hash(level, state):
    import hashlib
    raw = repr((state_key(state), level["id"])).encode()
    return hashlib.sha256(raw).hexdigest()[:16]


def available_actions(level, state):
    acts = []
    for sp in level["spheres"]:
        for d in sp["strikeDirections"]:
            for p in (1, 2, 3):
                acts.append(strike(sp["id"], d, p))
    for n in level["nodes"]:
        if n["kind"] == "resonance" and state["charge"].get(n["id"], 0) >= n.get("minRelease", 1):
            acts.append(release(n["id"]))
    return acts


def replay(level, solution=None, fail_on_error=False):
    state = initial_state(level)
    events = []
    solution = level["hintSolution"] if solution is None else solution
    for i, a in enumerate(solution, 1):
        try:
            state, ev, bl = resolve_action(level, state, a)
        except Exception as e:
            if fail_on_error:
                raise ValueError(f"action {i} invalid: {e}")
            return state, events, True, str(e)
        events.extend(ev)
        if bl:
            return state, events, True, None
    return state, events, False, None


def solve_bfs(level, find_all_echoes=False, allow_backlash=False):
    """BFS for shortest non-backlash solution. Returns (min_actions, solution, visited_states, active_sets)."""
    from collections import deque
    start = initial_state(level)
    q = deque([(start, [])])
    seen = {state_key(start)}
    echo_ids = {n["id"]: n.get("echoId") for n in level["nodes"] if n.get("optional")}
    echo_seen = set(echo_ids[k] for k in start["active"] if k in echo_ids)
    solutions = []
    min_len = None
    while q:
        st, path = q.popleft()
        if min_len is not None and len(path) >= min_len:
            continue
        if len(path) >= level["actionBudget"]:
            continue
        for a in available_actions(level, st):
            try:
                ns, ev, bl = resolve_action(level, st, a)
            except Exception:
                continue
            if bl:
                continue
            np = path + [a]
            if goals_met(level, ns):
                if min_len is None:
                    min_len = len(np)
                if len(np) == min_len:
                    solutions.append(np)
                continue
            k = state_key(ns)
            if k in seen:
                continue
            seen.add(k)
            q.append((ns, np))
    return min_len, (solutions[0] if solutions else None), len(seen), solutions


if __name__ == "__main__":
    print(len(LEVELS), "levels")
