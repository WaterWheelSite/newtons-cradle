"""Generate levels.md and machine-readable level JSON samples from spec_levels."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_levels as SL  # noqa: E402

ECHO_NAMES = {
    "ECHO-001": ("The Quiet Bench", "One warm note still hangs in the workshop air."),
    "ECHO-002": ("The Slow Shell", "A small green leaf is tucked beneath the turtle's shell."),
    "ECHO-003": ("The Hushed Orchard", "A wind-chime remembers a breeze that never came."),
    "ECHO-004": ("The Sifting Shaft", "A brass bead rolls the same path every time."),
    "ECHO-005": ("The Echo Chamber", "Two resonators hum the same note an octave apart."),
    "ECHO-006": ("The Quiet Between", "A pause in the Long Ring holds a single bell tone."),
    "ECHO-007": ("The Endless Reaction", "The first echo of Nomi's strike, circling home."),
    "ECHO-008": ("The Open Gate", "Both paths of a gate remember being one road."),
    "ECHO-009": ("The Double Cradle", "Tik's first wingbeat, kept safe in glass."),
    "ECHO-010": ("The Lifting Choir", "Bird, turtle and giant breathing in time."),
    "ECHO-011": ("The Still Orchard", "A petal suspended mid-fall, waiting for a cadence."),
    "ECHO-012": ("The Cartographer's Cadence", "A map of every gentle motion in Resonance."),
}

SAMPLES = ["LVL-01-01", "LVL-01-04", "LVL-01-06", "LVL-02-02", "LVL-03-03", "LVL-03-06", "LVL-04-05", "LVL-04-06"]
SAMPLE_NOTES = {
    "LVL-01-01": "Learn walking to Strike Posts, opening the Power Ring and sending a single pulse. The goal is one gate with threshold 1, so any correct strike succeeds; the lesson is that Nomi's chosen power becomes motion in the sphere.",
    "LVL-01-04": "Teach directional impact: one medium sphere has both a left gate and a right gate. The player must use the left post for G_L and the right post for G_R; the sphere is a fork, not a one-way switch.",
    "LVL-01-06": "Relax level with three independent bells, any two needed, and Backlash disabled. It previews an optional Echo node without pressure; reading three different threshold values lets the player choose which two to wake.",
    "LVL-02-02": "Introduce living accumulation across two strikes: neither light sphere alone supplies 4 momentum to the turtle. The player must notice that living mechanisms store motion between actions, then wake and relay an output pulse to the gate.",
    "LVL-03-03": "Combine mass quantization with fragile limits: heavy S1 at power 2 gives 6, medium S2 (mass 2) passes 2×floor(6/2)=6 to fragile G1 (limit 6); power 3 would produce 8 and Backlash. The second circuit requires two measured charges into R1 (capacity 4) before release.",
    "LVL-03-06": "Chapter 3 climax: a heavy-to-medium mass chain opens a fragile gate, feeds resonator R1, wakes the giant, splits to fragile G2/G3, and sends a leftward output into R2; a light sphere tops R2 to 6 for the final fragile gate. Every rule is combined with visible numbers and safe backup steps.",
    "LVL-04-05": "Bonus/Spectacle synthesis: the mass chain feeds R1, the turtle wake fans out to G2 and R2, and R2 releases a pulse leftward into G3. It previews final-level cadence with generous action budget and an optional Echo.",
    "LVL-04-06": "Finale: five input circuits feed two resonators, a giant and the mechanical heart, ending at the First Cradle gate G5. Each fragile limit matches an exact safe pulse; every system contributes before the player reaches the final three-way choice.",
}


def act_text(a):
    if a["action"] == "strike":
        return f"Strike {a['sphere']} {a['direction']} P{a['power']}"
    return f"Release {a['node']}"


def node_text(n):
    if n["kind"] == "resonance":
        frag = f", fragile {n['fragileLimit']}" if n.get("fragileLimit") is not None else ""
        opt = f" [optional {n['echoId']}]" if n.get("optional") else ""
        return f"{n['id']} Resonator{opt}: accepts {n['acceptDirection']}, capacity {n['capacity']}, min release {n.get('minRelease',1)}, releases to {n['outTarget']} direction {n['outDirection']}{frag}"
    kind = "Gate" if n["kind"] == "gate" else f"Living ({n['archetype']})"
    frag = f", fragile limit {n['fragileLimit']}" if n.get("fragileLimit") is not None else ""
    thr = f"threshold {n['threshold']}" if n["kind"] == "gate" else f"accumulates to {n['threshold']}"
    outs = ", ".join(f"{o['to']} {o['direction']} P{o['momentum']}" for o in n.get("outputs", [])) or "none"
    opt = f" [optional {n['echoId']}]" if n.get("optional") else ""
    return f"{n['id']} {kind}{opt}: {thr}, accepts {n['acceptDirection']}{frag}; outputs: {outs}"


def circuit_summary(lv):
    sp = "; ".join(
        f"{s['id']} m{s['mass']} [{'/'.join(s['strikeDirections']) or 'relay'}] L:{s['outLeft'] or '-'} R:{s['outRight'] or '-'}"
        for s in lv["spheres"])
    nd = "; ".join(
        (f"{n['id']} {'res' if n['kind']=='resonance' else n['kind']} " +
         (f"cap{n['capacity']}→{n['outTarget']}({n['outDirection']})" if n["kind"] == "resonance" else
          f"th{n['threshold']} {n['acceptDirection']}" + (f"/frag{n['fragileLimit']}" if n.get('fragileLimit') is not None else "") +
          ("→" + ",".join(f"{o['to']}({o['direction']} P{o['momentum']})" for o in n.get("outputs", [])) if n.get("outputs") else "")))
        for n in lv["nodes"])
    return f"Spheres: {sp}. Nodes: {nd}."


def goal_summary(lv):
    g = lv["goals"]
    if g["required"]:
        req = ", ".join(g["required"])
        txt = f"Activate {req}."
    else:
        a = g["anyOf"]
        txt = f"Activate any {a['count']} of {', '.join(a['nodes'])}."
    return f"{txt} Solution: {'; '.join(act_text(a) for a in lv['hintSolution'])}."


def main():
    L = SL.LEVELS
    by_ch = {}
    for lv in L:
        by_ch.setdefault(lv["chapter"], []).append(lv)
    md = []
    md.append("# Level and Content Design — 24 Handcrafted Momentum Puzzles")
    md.append("")
    md.append("Owner of chapter structure, difficulty curve, `cradle-level/1` content format, the 24 launch puzzle definitions, 8 full sample specifications, content pipeline and validation rules. Rules and numbers are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; art/audio IDs by `art-assets.md` and `animation-audio.md`.")
    md.append("")
    md.append("## 1. Structure")
    md.append("")
    md.append("- **Chapters:** 4 — `CHAP-01` The First Impact (The Quiet Workshop), `CHAP-02` The Sleeping World (Mossbell Reach), `CHAP-03` The Endless Reaction (The Long Ring), `CHAP-04` The Final Motion (The First Cradle).")
    md.append("- **Content units:** 24 puzzles, 6 per chapter: `LVL-01-01` through `LVL-04-06`, plus the finale choice screen `SCR-CHOICE-01` and three epilogues `EPI-001..EPI-003` owned by `narrative.md`.")
    counts = {}
    for lv in L:
        counts[lv["type"]] = counts.get(lv["type"], 0) + 1
    md.append(f"- **Content types and counts:** Tutorial **{counts.get('Tutorial',0)}** (`LVL-01-01..LVL-01-03`); Standard **{counts.get('Standard',0)}**; Relax **{counts.get('Relax',0)}** (`LVL-01-06`, `LVL-02-05`, `LVL-03-05`, `LVL-04-04`); Story-Boss **{counts.get('Story-Boss',0)}** (`LVL-02-06`, `LVL-03-06`, `LVL-04-06`); Bonus-Spectacle **{counts.get('Bonus-Spectacle',0)}** (`LVL-04-05`). Total 24.")
    tiers = {}
    for lv in L:
        tiers[lv["tier"]] = tiers.get(lv["tier"], 0) + 1
    md.append("- **Difficulty tiers:** " + "; ".join(f"{k} {tiers[k]}" for k in ["Tutorial", "Easy", "Medium", "Hard", "Expert"] if k in tiers) + ". The per-level table in §2 is authoritative.")
    md.append("- **Relax rule:** Relax levels have `backlashEnabled=false` and no fragile nodes; any 2 of 3 goals wins. Tutorial levels also disable Backlash. Story-Boss levels pair a story reveal after the puzzle; every level ends with a warm closure card and autosave.")
    md.append("- **Optional Echoes:** exactly **12 optional Echo nodes** exist across 12 levels, one each in `LVL-01-06`, `02-02`, `02-05`, `03-03`, `03-04`, `03-05`, `03-06`, `04-01`, `04-02`, `04-03`, `04-04`, `04-05`. A level's **Resonant** mark is awarded when it is Solved with all optional Echo nodes in that level active and zero Backlashes. The global Echo Archive 12/12 unlocks `ENDING-03` The Living Cradle (DEC-007, ASM-015, ASM-016).")
    md.append("- **New-idea cadence:** strike power (`01-01`) → heavy mass threshold (`01-02`) → chain spheres (`01-03`) → directional fork (`01-04`) → resonance store/release (`01-05`) → Relax + optional Echo (`01-06`) → living bird relay (`02-01`) → living accumulation (`02-02`) → living fan-out (`02-03`) → resonance + heart (`02-04`) → Relax (`02-05`) → living chain story (`02-06`) → fragile node/Backlash (`03-01`) → different safe powers per direction (`03-02`) → mass quantization + fragile + charge (`03-03`) → chained resonators + fragile exact hit (`03-04`) → Relax (`03-05`) → full Chapter 3 synthesis (`03-06`) → both-direction fragile gates (`04-01`) → linked resonators around a living relay (`04-02`) → three living contributors (`04-03`) → Relax (`04-04`) → Bonus spectacle (`04-05`) → finale (`04-06`).")
    md.append("")
    md.append("## 2. Launch level map and difficulty curve")
    md.append("")
    md.append("Legend: `P` = Nomi strike power 1–3; `P_k` in the goal summary uses the syntax `Strike <sphere> <L/R> P<power>` or `Release <resonator>`. `m` = sphere mass (1 Light, 2 Medium, 3 Heavy). `th` = threshold, `frag` = fragile limit, `res` = resonator. Action budgets are solver/authoring limits and are never shown as a player fail condition; players have unlimited actions. Target first-try and average minutes are `ASM` starting values.")
    md.append("")
    md.append("| ID | Title | Tier / Type | New element | Circuit summary | Goal and canonical solution | Budget | Target first-try | Avg min | Psych target |")
    md.append("|---|---|---|---|---|---|---|---|---|---|")
    for lv in L:
        md.append("| `{}` | {} | {} / {} | {} | {} | {} | {} | {} | {} | {} |".format(
            lv["id"], lv["title"], lv["tier"], lv["type"], lv["newElement"], circuit_summary(lv).replace("|", "/"),
            goal_summary(lv).replace("|", "/"), lv["actionBudget"], lv["targetFirstTry"], lv["avgMin"], lv["psychTarget"]))
    md.append("")
    md.append("**Chapter totals:** Chapter 1 = 6 puzzles (~24 min), Chapter 2 = 6 (~31 min), Chapter 3 = 6 (~36 min), Chapter 4 = 6 (~44 min). With story, Echo reading and optional discovery, expected total is 2.5–4 hours (ASM-005). Optional Echo distribution is 1 / 4 / 4 / 3 across chapters.")
    md.append("")
    md.append("## 3. Content unit specification and data format (`cradle-level/1`)")
    md.append("")
    md.append("Every level is a JSON document under `data/levels/` with schema version `cradle-level/1` and the following fields. Files are validated by `CMP-004` and the solver `CMP-005` before build.")
    md.append("")
    md.append("| Field | Rule |")
    md.append("|---|---|")
    md.append("| `schema` | Exactly `\"cradle-level/1\"`. |")
    md.append("| `id` | Unique `LVL-<WW>-<NN>` matching the launch map. |")
    md.append("| `chapter` | One of `CHAP-01..CHAP-04`. |")
    md.append("| `index` | Integer 1–6 matching ID suffix. |")
    md.append("| `titleKey`, `title` | Localization key `level.<id>.title` with English fallback text. |")
    md.append("| `tier` | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`. |")
    md.append("| `type` | `Tutorial`, `Standard`, `Relax`, `Story-Boss`, `Bonus-Spectacle`. |")
    md.append("| `backlashEnabled` | Boolean; must be `false` for Tutorial and Relax, `true` for Standard/Story-Boss/Bonus-Spectacle. |")
    md.append("| `winEnabled` | Boolean; `true` for launch levels. |")
    md.append("| `estimatedMinutes` | Positive number matching the launch map ±1 min. |")
    md.append("| `actionBudget` | Solver cap; ≥ canonical actions + 2; never a player limit. |")
    md.append("| `minSolutionActions` | Length of canonical solution; validator requires BFS shortest solution to equal this. |")
    md.append("| `music` | Existing `MUS-*` ID. |")
    md.append("| `storyBefore`, `storyAfter` | Arrays of existing `STB-*` IDs. |")
    md.append("| `restorationMilestone` | `RESTORE-01A`, `RESTORE-01B`, `RESTORE-02..08` or `null`. |")
    md.append("| `spheres[]` | `{id, mass:1..3, strikeDirections: subset of [L,R] (may be empty for relay-only spheres), outLeft: target id|null, outRight: target id|null}`; max 7 spheres; IDs unique; targets exist in spheres or nodes. |")
    md.append("| `nodes[]` | `{id, kind: gate|living|resonance, archetype, threshold, acceptDirection: L|R|Any, fragileLimit: int 1..12|null, outputs:[{to, direction, momentum 1..12}], optional: bool, echoId: ECHO-xxx|null, capacity, outTarget, outDirection, minRelease}`; max 12 nodes; gate/living use threshold+outputs; resonance uses capacity+outTarget+outDirection+minRelease; optional Echo node has `optional=true` and an `ECHO-NNN` ID. |")
    md.append("| `goals` | `{required: [node IDs], anyOf: {nodes:[node IDs], count:int}|null}`; at least one goal; all IDs exist; all goal nodes are gates/living (not resonance). |")
    md.append("| `hintSolution[]` | Ordered actions: `{action:\"strike\", sphere, direction:\"L\"|\"R\", power:1..3}` or `{action:\"release\", node}`; solves the level without Backlash and matches solver canonical solution. |")
    md.append("| `optionalEchoCount` | Integer equal to the number of optional Echo nodes in this level (0 or 1). |")
    md.append("")
    md.append("**Validation rules (automated):** unique IDs; schema version present; allowed enums; masses 1–3; powers 1–3; node references resolve; sphere/node caps; no sphere-node ID collisions; `backlashEnabled` rule; optionalEchoCount matches; goal nodes exist; canonical solution replays without error or Backlash; all goals active; `minSolutionActions` equals BFS shortest solution; canonical length ≤ actionBudget; BFS solves level within actionBudget; every optional Echo is reachable in a non-Backlash sequence; no fragile node in Tutorial/Relax; chain queue never exceeds 64 events; all 12 `ECHO-001..ECHO-012` appear exactly once in the launch set; `STB`/`MUS`/`RESTORE` refs exist.")
    md.append("")
    md.append("**Small JSON example (`LVL-01-05` excerpt):**")
    md.append("")
    md.append("```json")
    md.append(json.dumps({
        "schema": "cradle-level/1", "id": "LVL-01-05", "chapter": "CHAP-01", "index": 5,
        "titleKey": "level.LVL-01-05.title", "title": "The Echo Jar", "tier": "Medium", "type": "Standard",
        "backlashEnabled": True, "winEnabled": True, "estimatedMinutes": 5, "actionBudget": 9, "minSolutionActions": 3,
        "music": "MUS-003", "storyBefore": [], "storyAfter": ["STB-006"], "restorationMilestone": "RESTORE-02",
        "spheres": [{"id": "S1", "mass": 1, "strikeDirections": ["R"], "outLeft": None, "outRight": "R1"}],
        "nodes": [
            {"id": "R1", "kind": "resonance", "archetype": "resonator", "acceptDirection": "R", "capacity": 4, "fragileLimit": None, "outTarget": "G1", "outDirection": "R", "minRelease": 1, "threshold": None, "outputs": [], "optional": False, "echoId": None},
            {"id": "G1", "kind": "gate", "archetype": "workshop_gate", "threshold": 4, "acceptDirection": "R", "fragileLimit": None, "outputs": [], "optional": False, "echoId": None}
        ],
        "goals": {"required": ["G1"], "anyOf": None},
        "hintSolution": [
            {"action": "strike", "sphere": "S1", "direction": "R", "power": 2},
            {"action": "strike", "sphere": "S1", "direction": "R", "power": 2},
            {"action": "release", "node": "R1"}
        ],
        "optionalEchoCount": 0
    }, indent=2))
    md.append("```")
    md.append("")
    md.append("Machine-readable files: [`data/levels/LVL-01-05.json`](data/levels/LVL-01-05.json) and [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json).")
    md.append("")
    md.append("## 4. Full sample levels (8 samples, covering every type)")
    md.append("")
    md.append("Each sample lists goal, limits, layout, canonical solution, optional Echo / Resonant condition, teaching purpose, expected time and Psych Rationale. Layout lines are generated from the same data the solver verifies.")
    md.append("")
    sample_titles = {
        "LVL-01-01": "Tutorial", "LVL-01-04": "Easy / Standard", "LVL-01-06": "Relax / Easy",
        "LVL-02-02": "Medium / Standard", "LVL-03-03": "Hard / Standard", "LVL-03-06": "Expert / Story-Boss",
        "LVL-04-05": "Hard / Bonus-Spectacle", "LVL-04-06": "Expert / Story-Boss / Finale",
    }
    for idx, lid in enumerate(SAMPLES, 1):
        lv = next(x for x in L if x["id"] == lid)
        md.append(f"### Sample {idx} — `{lv['id']}` {lv['title']} ({sample_titles[lid]})")
        md.append("")
        md.append(f"- **Goal:** {lv['goalText']} **Limits:** `backlashEnabled={str(lv['backlashEnabled']).lower()}`, `actionBudget={lv['actionBudget']}`, `minSolutionActions={lv['minSolutionActions']}`; no timer and no player action limit.")
        md.append("- **Layout (spheres):** " + "; ".join(
            f"`{s['id']}` mass {s['mass']} ({['','Light','Medium','Heavy'][s['mass']]}), strike dirs `{','.join(s['strikeDirections']) or 'none'}`; outLeft `{s['outLeft'] or '-'}`, outRight `{s['outRight'] or '-'}`" for s in lv["spheres"]) + ".")
        md.append("- **Layout (nodes):** " + "; ".join(node_text(n) for n in lv["nodes"]) + ".")
        md.append(f"- **Canonical solution:** {'; '.join(act_text(a) for a in lv['hintSolution'])}. {lv['solutionText']}")
        opt_nodes = [n for n in lv["nodes"] if n.get("optional")]
        if opt_nodes:
            for n in opt_nodes:
                eid = n["echoId"]
                nm, sn = ECHO_NAMES[eid]
                md.append(f"- **Optional Echo:** `{eid}` — {nm}: {sn} Activate optional node `{n['id']}` (threshold {n['threshold']}, accepts {n['acceptDirection']}) by any non-Backlash strike or output. Resonant requires this node active at Solved with zero Backlashes.")
        else:
            md.append("- **Optional Echo:** none in this level; Resonant cannot be awarded here.")
        md.append(f"- **Teaching purpose / new idea:** {lv['newElement']}. {SAMPLE_NOTES[lid]}")
        md.append(f"- **Expected time:** {lv['avgMin']} min ({lv['tier']}). **Psych rationale:** {lv['psychTarget']}")
        md.append("")
    md.append("## 5. Content pipeline")
    md.append("")
    md.append("- **Authoring:** levels are authored in a Unity editor window (`Level Editor`, companion to `CMP-005`) that edits a `cradle-level/1` JSON document; a template starts with one sphere, one gate and one post. Authors pick sphere masses/directions, node kinds/thresholds/fragile limits, outputs and goals from dropdowns; no raw IDs are typed.")
    md.append("- **Validation before acceptance:** (1) schema/field validator (`CMP-004`); (2) solver checks shortest solution, canonical solution, hint match, all optional Echo reachability, acyclic/no-overflow chains; (3) 100-run domain replay compares state hashes; (4) human playtest against time/success targets; (5) readability check at 1080p and 150% text.")
    md.append("- **Rejection criteria (any one rejects):** unsolvable; BFS solution shorter than `minSolutionActions`; canonical solution fails or triggers Backlash; hint mismatch; optional Echo unreachable; infinite/overflowing chain; fragile node in Tutorial/Relax; goal node unknown; duplicate or colliding IDs; more than 7 spheres or 12 nodes; estimated time outside target after two playtests; duplicate teaching idea with no twist; any `TEMP-ASSET` in a build candidate.")
    md.append("- **Production rate estimate:** 1–2 fully validated levels per designer-week once the editor and solver are stable (ASM-022; validate in vertical slice). With 1–2 designers and 24 levels, content production is 12–18 working weeks including playtests.")
    md.append("- **Versioning and rollback:** level JSON is versioned in Git; release builds read immutable content from the `Content/Levels` Addressables/Resources group keyed by ID. A broken level can be replaced by a patched JSON while save data (`completedLevelIds`, `resonantLevelIds`, `echoArchive`) remains keyed by stable IDs and is never deleted by rollback. No live server is required.")
    md.append("- **Quality bar for release:** all 24 levels pass validator and solver; 8 samples match full specs; each level has at least one human playtest log within ±1.5 min of target or a recorded adjustment; zero P0/P1 content defects; all story/music/restoration references resolve; all 12 optional Echoes are reachable and collectible in one save.")
    md.append("")
    md.append("## 6. Post-launch content")
    md.append("")
    md.append("`N/A — no live operations, events or post-launch content cadence in the premium v1.0 scope (DEC-006).` Post-launch maintenance covers bug fixes, localization patches and optional accessibility improvements; new levels would be a separate content-pack decision in the Decision Log, not live ops.")
    md.append("")
    md.append("## 7. Level acceptance criteria")
    md.append("")
    md.append("- [x] Every level has an ID, tier, type, goal, canonical solution and action budget; 24 levels across four chapters.")
    md.append("- [x] 8 full sample levels are specified, covering Tutorial, Easy, Medium, Hard, Expert, Relax, Story-Boss and Bonus-Spectacle; living mechanisms, resonators, fragile nodes and optional Echoes all appear.")
    md.append("- [x] Difficulty curve uses sawtooth ramps with four Relax relief levels; per-level table is authoritative.")
    md.append("- [x] No level requires a paid hint or purchase; hints are free and solver-derived.")
    md.append("- [x] Relax and Tutorial levels disable Backlash; 12 optional Echo nodes exist and all are solver-reachable.")
    md.append("- [x] `cradle-level/1` data format, validation rules and two machine-readable sample files exist; local verifier confirms all 24 canonical solutions, BFS minima and Echo reachability.")
    md.append("- [x] Every level's target duration is an `ASM` to be validated in prototype/vertical-slice playtests.")
    md.append("- [x] All content units are checked for solvability, hint mismatch, Backlash and broken references by the documented pipeline; no unfilled placeholder IDs exist.")
    md.append("")
    (DOCS / "levels.md").write_text("\n".join(md), encoding="utf-8")

    # JSON sample files
    (DOCS / "data" / "levels").mkdir(parents=True, exist_ok=True)
    for lid in ("LVL-01-05", "LVL-04-06"):
        lv = next(x for x in L if x["id"] == lid)
        out = {
            "schema": "cradle-level/1", "id": lv["id"], "chapter": lv["chapter"], "index": lv["index"],
            "titleKey": lv["titleKey"], "title": lv["title"], "tier": lv["tier"], "type": lv["type"],
            "backlashEnabled": lv["backlashEnabled"], "winEnabled": lv["winEnabled"],
            "estimatedMinutes": lv["estimatedMinutes"], "actionBudget": lv["actionBudget"],
            "minSolutionActions": lv["minSolutionActions"], "music": lv["music"],
            "storyBefore": lv["storyBefore"], "storyAfter": lv["storyAfter"],
            "restorationMilestone": lv["restorationMilestone"], "spheres": lv["spheres"],
            "nodes": lv["nodes"], "goals": lv["goals"], "hintSolution": lv["hintSolution"],
            "optionalEchoCount": lv["optionalEchoCount"],
        }
        (DOCS / "data" / "levels" / f"{lid}.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote levels.md ({len(md)} lines) and 2 JSON level files")


if __name__ == "__main__":
    main()
