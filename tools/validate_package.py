#!/usr/bin/env python3
"""Validate the Newton's Cradle Standard package: files, IDs, story, assets, levels, traceability."""
from __future__ import annotations
import csv
import json
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
import spec_levels as SL  # noqa: E402

errors: list[str] = []


def err(msg: str):
    errors.append(msg)


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "simulation.md", "art-assets.md", "animation-audio.md",
    "technical-plan.md", "accessibility-localization.md", "analytics-privacy.md", "release-legal.md",
    "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
    "data/levels/LVL-01-05.json", "data/levels/LVL-04-06.json", "data/asset-register.csv",
]
for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 50:
        err(f"missing or empty deliverable: {rel}")


def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# registers
req_ids = ids_from_table("registers/requirements.md", "REQ-")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
risk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
for name, ids_, expected in [("REQ", req_ids, 32), ("ASM", asm_ids, 24), ("DEC", dec_ids, 15), ("OQ", oq_ids, 11), ("RSK", risk_ids, 15), ("POL", pol_ids, 12)]:
    if len(ids_) != expected or len(set(ids_)) != expected:
        err(f"{name}: expected {expected} unique rows, got {len(ids_)} rows / {len(set(ids_))} unique")

# tests + traceability
tc_rows = ids_from_table("test-notes.md", "TC-")
tc_set = set(tc_rows)
if len(tc_rows) != 77 or len(tc_set) != 77:
    err(f"test-notes: expected 77 unique tests, got {len(tc_rows)} rows / {len(tc_set)} unique")
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs = set()
links = 0
with trace_path.open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        links += 1
        trace_reqs.add(row["requirement_id"])
        if row["test_id"] not in tc_set:
            err(f"traceability references unknown test {row['test_id']} for {row['requirement_id']}")
        if not all(row[k] for k in ("design_id", "system_id", "component_id", "asset_or_data_id")):
            err(f"traceability missing link field for {row['requirement_id']}")
for r in req_ids:
    if r not in trace_reqs:
        err(f"traceability missing requirement {r}")

# screens
screen_rows = ids_from_table("screens-and-ui.md", "SCR-")
if len(screen_rows) != 17 or len(set(screen_rows)) != 17:
    err(f"screens-and-ui: expected 17 unique screens, got {len(screen_rows)} / {len(set(screen_rows))}")

# levels from spec + JSON samples
levels = SL.LEVELS
expected_levels = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
if [lv["id"] for lv in levels] != expected_levels:
    err(f"spec_levels IDs mismatch: {[lv['id'] for lv in levels]}")
actual_echoes = sorted(n["echoId"] for lv in levels for n in lv["nodes"] if n.get("optional"))
if actual_echoes != [f"ECHO-{i:03d}" for i in range(1, 13)]:
    err(f"optional Echo IDs mismatch across levels: {actual_echoes}")
for lv in levels:
    st, evs, bl, e = SL.replay(lv)
    if e or bl or not SL.goals_met(lv, st):
        err(f"{lv['id']}: canonical replay invalid/backlash/goals unmet: {e} bl={bl} active={sorted(st['active'])}")
    min_len, sol, visited, sols = SL.solve_bfs(lv)
    if min_len != lv["minSolutionActions"]:
        err(f"{lv['id']}: BFS minimum {min_len} != minSolutionActions {lv['minSolutionActions']}")
    if lv["minSolutionActions"] > lv["actionBudget"]:
        err(f"{lv['id']}: solution exceeds actionBudget")
# JSON samples equal definitions
for lid in ("LVL-01-05", "LVL-04-06"):
    jp = DOCS / "data" / "levels" / f"{lid}.json"
    if jp.exists():
        try:
            data = json.loads(jp.read_text(encoding="utf-8"))
        except Exception as e:
            err(f"{lid}.json invalid JSON: {e}")
            continue
        lv = next(x for x in levels if x["id"] == lid)
        for key in ("schema", "id", "chapter", "index", "tier", "type", "backlashEnabled", "actionBudget", "minSolutionActions", "spheres", "nodes", "goals", "hintSolution", "optionalEchoCount"):
            if key == "schema":
                if data.get(key) != "cradle-level/1":
                    err(f"{lid}.json schema wrong")
            elif data.get(key) != lv[key]:
                err(f"{lid}.json field {key} does not match spec_levels")

# narrative delivery
narr = (DOCS / "narrative.md").read_text(encoding="utf-8") if (DOCS / "narrative.md").exists() else ""
if narr:
    ds = narr.index("## 4. Story delivery table")
    de = narr.index("## 5. Mystery boxes", ds)
    delivery_rows = []
    for line in narr[ds:de].splitlines():
        m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
        if m and '"' in line:
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
            delivery_rows.append((m.group(1), quoted))
    if len(delivery_rows) != 28:
        err(f"narrative delivery table: expected 28 beats, got {len(delivery_rows)}")
    seen = set()
    for bid, quoted in delivery_rows:
        if bid in seen:
            err(f"duplicate story beat {bid}")
        seen.add(bid)
        if len(quoted) != 2:
            err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
        for q in quoted:
            if len(q) > 72:
                err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
    if seen != {f"STB-{i:03d}" for i in range(1, 29)}:
        err("story beat IDs are not exactly STB-001..STB-028")

# asset coverage
expected_visual = []
font_ids = {f[0] for f in FONTS}
for a in ASSETS:
    vs = a["variants"]
    for v in vs:
        expected_visual.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
expected_sfx = []
for s in SFX:
    for v in s["variants"]:
        expected_sfx.append(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}")
expected_music = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
expected_anim = [a["id"] for a in ANIMS]
expected_store = [st["id"] for st in STORE]
expected_fonts = [f[0] for f in FONTS]
expected_generated = expected_visual + expected_anim + expected_sfx + expected_music + expected_store
expected_all = expected_generated + expected_fonts
ae_path = DOCS / "asset-engine.md"
if ae_path.exists():
    ae = ae_path.read_text(encoding="utf-8")
    ae_ids = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae, re.M)
    ae_set = set(ae_ids)
    for gname, group in [("visual", expected_visual), ("anim", expected_anim), ("sfx", expected_sfx), ("music", expected_music), ("store", expected_store), ("fonts", expected_fonts)]:
        missing = [x for x in group if x not in ae_set]
        if missing:
            err(f"asset-engine missing {gname} rows: {missing[:8]}")
    extra = sorted(ae_set - set(expected_all))
    if extra:
        err(f"asset-engine unexpected rows: {extra[:10]}")
    dups = sorted({x for x in ae_ids if ae_ids.count(x) > 1})
    if dups:
        err(f"asset-engine duplicate rows: {dups[:10]}")
    if len(expected_generated) != 485:
        err(f"expected 485 generated outputs, got {len(expected_generated)}")
    if "Coverage result: PASS — zero missing prompts." not in ae:
        err("asset-engine missing coverage PASS statement")

# asset register
reg_path = DOCS / "data" / "asset-register.csv"
if reg_path.exists():
    with reg_path.open(encoding="utf-8") as f:
        reg_rows = list(csv.DictReader(f))
    reg_ids = {r["asset_id"] for r in reg_rows}
    expected_reg = {a["id"] for a in ASSETS} | font_ids
    if reg_ids != expected_reg or len(reg_rows) != len(expected_reg):
        err(f"asset register mismatch: missing {sorted(expected_reg - reg_ids)[:5]} extra {sorted(reg_ids - expected_reg)[:5]} rows={len(reg_rows)}")
art_path = DOCS / "art-assets.md"
if art_path.exists():
    art = art_path.read_text(encoding="utf-8")
    for a in ASSETS:
        if f"`{a['id']}`" not in art:
            err(f"art-assets missing base asset {a['id']}")
    for f_ in FONTS:
        if f"`{f_[0]}`" not in art:
            err(f"art-assets missing font {f_[0]}")

# forbidden placeholder wording
for p in sorted(DOCS.rglob("*.md")):
    if p.name == "id-registry.md":
        continue
    txt = p.read_text(encoding="utf-8")
    for pat, label in [(r"\bTBD\b", "TBD"), (r"\betc\.", "etc."), (r"and so on", "and so on")]:
        if re.search(pat, txt, re.I):
            err(f"{p.relative_to(DOCS)} contains forbidden placeholder phrase '{label}'")

# reference resolution
texts = []
for p in sorted(DOCS.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".csv"):
        continue
    rel = p.relative_to(DOCS).as_posix()
    if rel in ("registers/id-registry.md", "asset-engine.md", "GAME-DESIGN.md"):
        continue
    texts.append((rel, p.read_text(encoding="utf-8", errors="replace")))
defined_anm = set(expected_anim)
defined_sfx_base = {s["id"] for s in SFX}
defined_sfx_out = set(expected_sfx)
defined_mus = {m["id"] for m in MUSIC} | set(expected_music)
defined_ast_base = {a["id"] for a in ASSETS} | set(expected_fonts)
defined_ast_out = set(expected_visual) | set(expected_fonts)
defined_store = set(expected_store)
defined_hap = {h["id"] for h in HAPTICS}
defined_scr = set(screen_rows)
defined_lvl = set(expected_levels)
defined_stb = {f"STB-{i:03d}" for i in range(1, 29)}
defined_epi = {"EPI-001", "EPI-002", "EPI-003"}
defined_dm = {f"DM-{i:03d}" for i in range(1, 19)}
defined_eth = {f"ETH-{i:03d}" for i in range(1, 63)}
defined_anl = {f"ANL-{i:03d}" for i in range(1, 23)}
defined_lic = {f"LIC-{i:03d}" for i in range(1, 16)}
defined_echo = {f"ECHO-{i:03d}" for i in range(1, 13)}
CHECK_PATTERNS = [
    ("ANM", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9_]+)+", lambda x: x in defined_anm or any(a.startswith(x + "-") for a in defined_anm)),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9_]+)+", lambda x: x in defined_sfx_out or x in defined_sfx_base or any(a.startswith(x + "-") for a in defined_sfx_out)),
    ("MUS", r"MUS-\d{3}(?:-[a-z_]+)?", lambda x: x in defined_mus),
    ("AST", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9_]+)+", lambda x: x in defined_ast_out or x in defined_ast_base or any(a.startswith(x + "-") for a in defined_ast_out)),
    ("STORE", r"STORE-\d{3}", lambda x: x in defined_store),
    ("HAP", r"HAP-\d{3}", lambda x: x in defined_hap),
    ("SCR", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in defined_scr),
    ("LVL", r"LVL-\d{2}-\d{2}", lambda x: x in defined_lvl),
    ("STB", r"STB-\d{3}", lambda x: x in defined_stb),
    ("EPI", r"EPI-\d{3}", lambda x: x in defined_epi),
    ("DM", r"DM-\d{3}", lambda x: x in defined_dm),
    ("ETH", r"ETH-\d{3}", lambda x: x in defined_eth),
    ("ANL", r"ANL-\d{3}", lambda x: x in defined_anl),
    ("LIC", r"LIC-\d{3}", lambda x: x in defined_lic),
    ("ECHO", r"ECHO-\d{3}", lambda x: x in defined_echo),
    ("TC", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in tc_set),
]
for rel, txt in texts:
    for fam, pat, ok in CHECK_PATTERNS:
        rx = re.compile(r"\b(" + pat + r")\b")
        for m in rx.finditer(txt):
            val = m.group(1).rstrip(".,")
            if any(ch in val for ch in "*<>"):
                continue
            if not ok(val):
                err(f"{rel}: unresolved {fam} reference '{val}'")

# id registry coverage
regp = DOCS / "registers" / "id-registry.md"
if regp.exists():
    registry = regp.read_text(encoding="utf-8")
    reg_set = set(re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", registry, re.M))
    must = (set(req_ids) | set(asm_ids) | set(dec_ids) | set(oq_ids) | set(risk_ids) | set(pol_ids) | set(tc_set) |
            defined_scr | defined_lvl | defined_stb | defined_epi | defined_dm | defined_eth | defined_anl | defined_lic |
            defined_echo | defined_anm | defined_sfx_out | defined_mus | defined_ast_base | defined_ast_out |
            defined_store | defined_hap)
    missing = sorted(x for x in must if x not in reg_set)
    if missing:
        err(f"id-registry missing {len(missing)} IDs, first: {missing[:12]}")

print("Newton's Cradle package validation")
print(f"  requirements: {len(req_ids)} | tests: {len(tc_rows)} | screens: {len(screen_rows)} | levels: {len(levels)} | story beats: 28 | optional Echoes: {len(actual_echoes)}")
print(f"  asset-engine rows: {len(expected_all)} expected ({len(expected_visual)}+{len(expected_anim)}+{len(expected_sfx)}+{len(expected_music)}+{len(expected_store)}+{len(expected_fonts)}) | traceability links: {links}")
if errors:
    print(f"FAILED with {len(errors)} error(s):")
    for e in errors[:100]:
        print("  ERROR:", e)
    sys.exit(1)
print("PASS: zero validation errors")
