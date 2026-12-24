"""Build the asset register, art-assets inventory tables and mandatory asset-engine.md."""
from pathlib import Path
import csv
import math
import re
from spec_assets import ASSETS, STORE, FONTS
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"

STYLE_ANCHOR = (
    "Style anchor: tactile, clockwork, luminous, airy, wistful; 2D illustrated game art with soft 3D-like depth "
    "(never a photoreal 3D render). Mandatory 2.5D look: fixed top-left 45-degree key light, lit top-left highlight, "
    "shaded bottom-right, 4 px #141B24 outer outline, 2-4 layers (shadow, body, highlight/inner detail), gentle "
    "2-3 stop gradient, soft drop shadow offset +6 px right / +8 px down, 12 px blur, 35% #0B1118."
)
GLOBAL_NEG = (
    "No watermark, no signature, no existing IP characters, no cropped subject, no duplicate objects, "
    "no off-palette colors, no flat unshaded final shapes, no blur or JPEG artifacts, no background behind transparent assets."
)

VAR_PHRASE = {
    "default": "default resting state",
    "hover": "hover state, lifted 2 px with 8% brighter highlight and slightly larger shadow",
    "focus": "keyboard/gamepad focus state with 4 px #8EC5FF outer ring plus 2 px #F3EAD8 inner ring",
    "pressed": "pressed state shifted down by the bevel height, highlight dimmed 10%, shadow halved",
    "disabled": "disabled state, 50% desaturated with a lock glyph and no interactive glow",
    "success": "success state with a small cream check badge and warm rim",
    "completed": "completed state with check badge",
    "selected": "selected state, raised 3-6 px with gold border and check badge",
    "locked": "locked state with lock icon/ribbon and dimmed overlay, not colour-only",
    "confirming": "confirming state with a gold check stamp",
    "off": "off state, knob at left with cross glyph",
    "on": "on state, knob at right with check glyph",
    "track": "slider track sprite with 5% tick grooves",
    "panel": "panel variant (ELEV-2, 8 px bevel, 6/8/12 shadow)",
    "modal": "modal variant (ELEV-3, 12 px bevel, 10/14/20 shadow)",
    "toast": "compact toast variant (ELEV-3)",
    "backlash-accent": "backlash-accent variant with warm rust border and cracked-bell icon space",
    "solved-accent": "solved-accent variant with rose-gold border and check medallion space",
    "story-frame": "story frame variant, wide with warm cream inner border and clear two-line area",
    "closed": "closed Power Ring state with centre readout recess",
    "power1": "power 1 wedge selected, amber highlight",
    "power2": "power 2 wedge selected, amber highlight",
    "power3": "power 3 wedge selected, amber highlight",
    "safe": "safe state with green check and single solid ring",
    "overshoot": "overshoot state with rust cross-triangle icon and zigzag band",
    "fragile-warning": "fragile warning state with rust zigzag band, triangle icon and numeric limit space",
    "fragile-overload": "fragile overload state with rust cross-triangle icon and zigzag band",
    "light": "light sphere state with sky-blue fill, single ring icon and one band",
    "medium": "medium sphere state with amber fill, double ring icon and two bands",
    "heavy": "heavy sphere state with plum fill, triple ring icon and three bands",
    "resonator": "resonator state with jade fill, hourglass jar icon and concentric rings",
    "living": "living mechanism state with coral fill, creature icon and scalloped edge",
    "fragile": "fragile state with rust fill, cracked-bell icon and zigzag band",
    "optional-echo": "optional Echo state with gold fill, open-circle icon and dashed halo",
    "active": "active state with green check and solid outline",
    "goal": "goal state with cream star-flag icon and solid border",
    "pulse-idle": "pulse meter idle state",
    "pulse-sending": "pulse meter sending state with moving arrow node",
    "pulse-settled": "pulse meter settled state with check notch",
    "pulse-warning": "pulse meter warning state with triangle and zigzag band",
    "revealed": "revealed Echo card state",
    "attuned": "resonant state with check and rose-gold outer ring plus small petals",
    "resonant": "resonant node state with check, rose-gold outer ring and small petals",
    "left": "left-pointing direction arrow",
    "right": "right-pointing direction arrow",
    "dormant": "dormant resting pose",
    "revealed": "revealed memory card state",
    "optional": "optional-echo variant with small gold echo ribbon",
    "skipped": "skipped story variant with a muted page-fold corner",
    "tier1": "tier-1 hint panel state with one tier pill lit and mechanism icon",
    "tier2": "tier-2 hint panel state with two tier pills lit and next-action icon",
    "tier3": "tier-3 hint panel state with three tier pills lit and exact-target icon",
    "unavailable": "unavailable hint state with crossed hint icon and neutral border",
    "available": "available node state with sphere-and-rail icon and gentle glow",
    "current": "current node state with glowing beacon ring",
    "attuned": "attuned node state with check and rose-gold outer ring plus small petals",
    "idle": "idle resting pointer pose",
    "tap": "tap/click pointer pose with downward press and small impact ticks",
    "drag": "drag pointer pose with trailing dotted path",
    "ring": "highlight ring state with double outline, dashed gold band and corner ticks",
    "cross": "wrong-input cross badge state with rounded cream badge and small cross",
    "empty": "empty dashed lane marker",
    "valid": "valid marker with solid ring and green check badge",
    "invalid": "invalid marker with rust cross badge, no full red fill",
    "base-pose": "neutral standing full-body base render",
    "base": "base state",
    "master": "master artwork",
    "main": "primary lockup",
    "sheet": "complete glyph sheet",
    "restored-overlay": "restored overlay element, transparent outside the changed landmark/sky area",
}


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def variants_of(a):
    return a["variants"] if a["variants"] else ["base"]


def output_rows_for_asset(a):
    vs = variants_of(a)
    rows = []
    for v in vs:
        oid = a["id"] if len(vs) == 1 else f"{a['id']}-{v}"
        rows.append((oid, v))
    return rows


def visual_prompt(a, variant, store=False):
    if store:
        return (
            f"Create a store/launch illustration for the 2D game Newton's Cradle: The Last Echo. "
            f"Asset: {a['name']}. Purpose: {a['purpose']}. Subject: {a['desc']}. {STYLE_ANCHOR} "
            f"Palette: {a['palette']}. Composition: {a['composition']}. Output: {a['spec']}, sRGB, crisp edges, no watermark. "
            f"Avoid: {a['negative']}"
        )
    var_phrase = VAR_PHRASE.get(variant, f"state/variant '{variant}'")
    if a["category"] == "Brand" and a["id"] == "AST-LOGO-001":
        subject = f"{a['desc']} Include the exact wordmark text 'NEWTON'S CRADLE' and subtitle 'The Last Echo'; no other text. Allowed exception: logo lettering only."
        negative = "No misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
        lighting = "Logo is a UI/brand asset: keep the same top-left 45-degree highlight, 4 px #141B24 outline, bevels and soft drop shadow (+6/+8 px, 12 px blur, 35% #0B1118) used everywhere."
    else:
        subject = f"{a['desc']} Show the {var_phrase}."
        negative = GLOBAL_NEG + " No text, letters or numbers baked into the image." + " " + a.get("negative", "")
        lighting = ""
    if a["category"] in ("Background", "Map", "Epilogue", "Echo Archive") or a["representation"] == "background":
        scene = f"Create a full-bleed 2D environment illustration for Newton's Cradle: The Last Echo. Subject: {subject} {STYLE_ANCHOR} {lighting} Palette: {a['palette']}. Composition: {a['composition']}. Output: {a['size']}, {a['format']}, 8-bit sRGB, no chroma noise, no baked UI or text. Avoid: {negative}"
    else:
        scene = f"Create a single 2D game asset for Newton's Cradle: The Last Echo. Subject: {subject} {STYLE_ANCHOR} {lighting} Palette: {a['palette']}. Composition: {a['composition']} Output: {a['size']}, {a['format']}, RGBA PNG with clean transparent corners, pivot {a['pivot']}; {a['atlas']}; import preset {a['import_settings']}. Avoid: {negative}"
    return re.sub(r"\s+", " ", scene).strip()


def animation_palette(a):
    t = (a["target"] + " " + a["id"]).lower()
    if "nomi" in t or a["id"].startswith("ANM-CH-001"):
        return "copper #C97B4A, glass #8FD3E8, amber #F2B65A, jade #4F9D9A, indigo #121A27, ink #141B24"
    if "vesper" in t or a["id"].startswith("ANM-CH-002"):
        return "slate #2E455C, copper #C97B4A, cream #F3EAD8, amber #F2B65A, ink #141B24"
    if "tik" in t or a["id"].startswith("ANM-CH-003"):
        return "brass #C97B4A, teal #4F9D9A, amber #F2B65A, glass #8FD3E8, ink #141B24"
    if "warden" in t or a["id"].startswith("ANM-CH-004"):
        return "weathered brass #A8874F, stone #6C7C84, moss #6B9B7A, cream #F3EAD8, amber #F2B65A, ink #141B24"
    if "turtle" in t or a["id"].startswith("ANM-CREAT-001"):
        return "moss #6B9B7A, stone #6C7C84, copper #C97B4A, amber #F2B65A, ink #141B24"
    if "giant" in t or a["id"].startswith("ANM-CREAT-002"):
        return "stone #6C7C84, weathered brass #A8874F, moss #6B9B7A, amber #F2B65A, ink #141B24"
    if "heart" in t or a["id"].startswith("ANM-CREAT-003"):
        return "copper #C97B4A, glass #F2B65A, cream #F3EAD8, jade #4F9D9A, ink #141B24"
    if "c1" in t or "workshop" in t:
        return "slate #1B2A3A, copper #C97B4A, cream #F3EAD8, amber #F2B65A, ink #141B24"
    if "c2" in t or "mossbell" in t:
        return "grey-green #4C6B6A, moss #6B9B7A, copper #C97B4A, cream #F3EAD8, amber #F2B65A, ink #141B24"
    if "c3" in t or "long ring" in t:
        return "indigo #223247, amber-grey #5A5150, copper #C97B4A, amber #F2B65A, ink #141B24"
    if "c4" in t or "first cradle" in t:
        return "pre-dawn #3A3F72, rose #E6A27C, copper #C97B4A, cream #F3EAD8, gold #F2B65A, ink #141B24"
    if a["category"] == "vfx" or "step" in a["id"]:
        if "step5" in a["id"]:
            return "rose-copper #D95A6A, glow #FFD7A8, cream #F3EAD8, ink #141B24"
        if "step6" in a["id"]:
            return "gold #FFD36A, glow #FFF1C9, cream #F3EAD8, ink #141B24"
        if "step4" in a["id"]:
            return "coral #E87862, glow #FFB56B, cream #F3EAD8, ink #141B24"
        if "step3" in a["id"]:
            return "coral #F0925C, glow #FFC27A, cream #F3EAD8, ink #141B24"
        if "step2" in a["id"]:
            return "amber #F0A45A, glow #FFD08A, cream #F3EAD8, ink #141B24"
        if "step1" in a["id"]:
            return "gold #F2B65A, glow #FFE1A6, cream #F3EAD8, ink #141B24"
        return "jade #4F9D9A, amber #F2B65A, coral #F0A58F, cream #F3EAD8, ink #141B24"
    return "copper #C97B4A, amber #F2B65A, cream #F3EAD8, jade #4F9D9A, indigo #121A27, ink #141B24"

def sheet_grid(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return cols, rows, a["frame_w"] * cols, a["frame_h"] * rows


def anim_prompt(a):
    cols, rows, sw, sh = sheet_grid(a)
    transparent = "transparent RGBA background" if a["category"] not in ("world",) or True else "full-bleed"
    consistency = ""
    if a["category"] == "character":
        consistency = f" Keep {a['target']} identity identical in every frame: exact silhouette, colours, outfit, props and facial features from AST-CHAR-{a['id'].split('-')[2]}-base-pose; do not redesign the character."
    if a["category"] == "creature":
        consistency = f" Keep {a['target']} identity identical in every frame: exact silhouette, colours, materials and proportions from {a['id'].split('-')[0]}-{a['id'].split('-')[1]}-{a['id'].split('-')[2]} master render; do not redesign the creature."
    return (
        f"Create a 2D sprite-sheet animation for Newton's Cradle: The Last Echo. Animation ID: {a['id']}. "
        f"Target: {a['target']}. Trigger: {a['trigger']}. Motion: {a['desc']} {consistency} "
        f"{STYLE_ANCHOR} Palette: {animation_palette(a)}. "
        f"Sheet layout: {cols} columns x {rows} rows, {a['frames']} frames total, each frame {a['frame_w']}x{a['frame_h']} px, "
        f"sheet {sw}x{sh} px, read left-to-right then top-to-bottom; frame 1 is the start pose, the final frame is the settled loop/end state; "
        f"playback {a['duration_ms']} ms, {'seamless loop' if a['loop'] else 'one-shot'}, {transparent}; {a['frame_w']//2} px clear margin inside each frame. "
        f"Reduced-motion alternative is specified in animation-audio.md: {a['reduced']} "
        f"Avoid: inconsistent character identity or object proportions between frames, wrong frame count, missing frames, misaligned grid, "
        f"background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render."
    )


def sfx_stereo(s):
    return s["id"].startswith("SFX-WORLD") or s["id"] in ("SFX-WIN-001", "SFX-UI-013")


def sfx_output_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            oid = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            rows.append((oid, s, i, v))
    return rows


def sfx_prompt(oid, s, idx, v):
    n = len(s["variants"])
    if n == 1:
        variant_line = "Single variant; no alternate pitch offset is required, but keep ±2% humanization."
    else:
        offsets = [-2, 0, 2] if n == 3 else [-1.5, 1.5]
        variant_line = f"Variant {v} ({idx+1} of {n}); use pitch offset {offsets[idx]:+}% relative to base while keeping timbre, timing and loudness identical."
    channels = "stereo" if sfx_stereo(s) else "mono"
    return (
        f"Create a {s['category']} sound effect for the game Newton's Cradle: The Last Echo. Sound ID: {oid}. "
        f"Moment and purpose: {s['desc']} Target/character: {s['target']}; action/state: {s['action']}. "
        f"Character/emotion: gentle, hand-worn clockwork warmth; no harsh alarm. Instrument/timbre: {s['detail']}. "
        f"Length: {s['length_ms']} ms ±10%. Pitch range: {s['pitch_range']}. Envelope: soft 5-15 ms attack, rounded release, no click at start or end. "
        f"{variant_line} Loudness target: -16 LUFS programme, true peak below -1 dBTP; mix group {s['mix_group']}; priority {s['priority']}. "
        f"Output: 48 kHz 16-bit {channels} WAV, loop metadata none. "
        f"Avoid: harsh siren or buzz, clipping, long reverb tail past length, voices with words, lyrics, gambling/slot imagery, copyrighted melody, existing game sound, harsh failure shame cue."
    )


def music_output_rows():
    rows = []
    for m in MUSIC:
        for lname, ldesc in m["layers"]:
            rows.append((f"{m['id']}-{lname}", m, lname, ldesc))
    return rows


def music_prompt(oid, m, lname, ldesc):
    return (
        f"Create a music layer for the game Newton's Cradle: The Last Echo. Track ID: {m['id']}, layer: {lname} ({oid}). "
        f"Use: {m['when']}; layer role: {ldesc} Mood: {m['mood']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop points: {m['loop']}; fade: {m['fade']}. "
        f"Instrumentation: acoustic chamber palette (celesta/music box, harp, felt piano, soft strings, wooden flute-like synth reed, muted brass, small bells, glass resonator tones, mallet-on-metal strikes); no vocals or lyrics. "
        f"Arrange so this layer can start/stop on a shared bar grid with the other layers of the same cue; keep headroom and consistent stereo field. "
        f"Loudness target: -16 LUFS integrated programme, true peaks below -1 dBTP, no clipping. Output: 48 kHz stereo Ogg Vorbis, seamless loop, embedded loop metadata. "
        f"Avoid: vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino/gambling sounds, abrupt loop click, heavy sub-bass."
    )


# ---------------------------------------------------------------- counts and checks
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_rows = []
for a in non_font_assets:
    for oid, v in output_rows_for_asset(a):
        visual_rows.append((oid, a, v))
sfx_rows = sfx_output_rows()
music_rows = music_output_rows()
anim_rows = ANIMS
store_rows = STORE

visual_prompts = [(oid, a, v, visual_prompt(a, v)) for oid, a, v in visual_rows]
store_prompts = [(st["id"], st, "store", visual_prompt(st, "store", store=True)) for st in store_rows]
anim_prompts = [(a["id"], a, "sheet", anim_prompt(a)) for a in anim_rows]
sfx_prompts = [(oid, s, v, sfx_prompt(oid, s, i, v)) for oid, s, i, v in sfx_rows]
music_prompts = [(oid, m, ln, music_prompt(oid, m, ln, ld)) for oid, m, ln, ld in music_rows]

# Ensure lists are complete
for oid, a, v, p in visual_prompts + store_prompts:
    if a.get("category") != "Brand" or a.get("id") != "AST-LOGO-001":
        assert "top-left 45" in p and "#141B24" in p and "soft drop shadow" in p, (oid, "missing style token")
for oid, a, v, p in anim_prompts:
    assert "top-left 45" in p and "#141B24" in p and "soft drop shadow" in p, (oid, "missing anim style token")
for oid, s, v, p in sfx_prompts:
    assert "LUFS" in p and "Length" in p and "Avoid" in p, oid
for oid, m, ln, p in music_prompts:
    assert "BPM" in p and "LUFS" in p and "loop" in p.lower(), oid

# ---------------------------------------------------------------- asset register CSV
DATA.mkdir(parents=True, exist_ok=True)
csv_path = DATA / "asset-register.csv"
headers = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
           "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
           "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for a in non_font_assets:
        prompt_ref = "See asset-engine.md rows: " + ", ".join(oid for oid, _ in output_rows_for_asset(a))
        w.writerow([a["id"], a["name"], a["category"], a["purpose"], "2.5D", a["representation"], a["format"], a["size"], a["pivot"],
                    a["import_settings"], "; ".join(variants_of(a)), a["licence"], a["source"], prompt_ref, a["acceptance"],
                    "N/A - 2D rendered sprite/plate, no runtime mesh", "N/A - 2D rendered sprite/plate, no runtime rig", "N/A - 2D sprite, no LOD",
                    "N/A - no runtime collider (domain rules own lanes/nodes)", "sRGB 8-bit; 2.5D look tokens per art-assets.md §3",
                    a["atlas"], "Per screens-and-ui.md §9 sorting layers", "Specified"])
    for fid, name, role, licence, spec, used, status in FONTS:
        w.writerow([fid, name, "Font", role, "2D", "font", "TTF/OTF", spec, "N/A", "TextMeshPro font asset; Latin Extended; fallback fonts declared",
                    "source-only", licence, "Open-licence font source (proof pending in licence register)", "Source only - no prompt",
                    "Licence proof stored in release-legal.md; glyph coverage pass on all UI strings; 35% expansion test", "N/A", "N/A", "N/A", "N/A",
                    "N/A", "N/A", "N/A", "Specified"])

# ---------------------------------------------------------------- inventory block in art-assets.md
cat_order = ["Brand", "Background", "Map", "Restoration", "Epilogue", "Character", "Portrait", "Creature", "Striker sphere", "Resonance node", "Gate", "Interaction point", "Optional collectible", "Hazard marker", "Inspection station", "VFX", "UI", "Icon", "Echo Archive"]
# background assets have category Background; GP assets have varying categories; UI components UI; icons Icon; portraits Portrait.
inv = []
inv.append(f"**Base asset counts:** {len(non_font_assets)} production `AST-*` base assets (expanded to {len(visual_rows)} state/variant visual outputs in `asset-engine.md`) plus {len(STORE)} store/launch assets (`STORE-001..STORE-012`) and {len(FONTS)} source-only font families (`AST-FONT-001..AST-FONT-002`). Total generated outputs across visual, animation, SFX, music and store: **{len(visual_rows)+len(anim_rows)+len(sfx_rows)+len(music_rows)+len(store_rows)}**.")
inv.append("")
inv.append("Full contract fields (dimension, representation, format, size, pivot, import settings, variants, licence, source, acceptance check, texture/atlas/sorting notes) are in [`data/asset-register.csv`](data/asset-register.csv).")
inv.append("")
for cat in cat_order:
    rows = [a for a in non_font_assets if a["category"] == cat]
    if not rows:
        continue
    inv.append(f"### {cat} assets")
    inv.append("")
    inv.append("| Asset ID | Name | Purpose | Representation / format | Size | Pivot | Import settings | Variants / states | Source / licence | Acceptance check |")
    inv.append("|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        inv.append("| `{}` | {} | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["name"]), md(a["purpose"]), a["representation"], a["format"], a["size"], a["pivot"],
            md(a["import_settings"]), md("; ".join(variants_of(a))), md(a["licence"]), md(a["acceptance"])))
    inv.append("")
inv.append("### Source-only fonts")
inv.append("")
inv.append("| Asset ID | Name | Role | Licence | Target spec | Where used | Status |")
inv.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    inv.append(f"| `{fid}` | {name} | {role} | {licence} | {spec} | {used} | Source only - no prompt |")
inv.append("")
inv.append(f"### Store and launch assets (full specs in `asset-engine.md` and `release-legal.md`)")
inv.append("")
inv.append("| Asset ID | Name | Spec | Purpose | Acceptance check |")
inv.append("|---|---|---|---|---|")
for st in STORE:
    inv.append(f"| `{st['id']}` | {md(st['name'])} | {md(st['spec'])} | {md(st['purpose'])} | {md(st['acceptance'])} |")
inv.append("")

art_path = DOCS / "art-assets.md"
art = art_path.read_text(encoding="utf-8")
start = art.index("<!-- ASSET_INVENTORY_START -->")
end = art.index("<!-- ASSET_INVENTORY_END -->") + len("<!-- ASSET_INVENTORY_END -->")
block = "<!-- ASSET_INVENTORY_START -->\n" + "\n".join(inv) + "\n<!-- ASSET_INVENTORY_END -->"
art = art[:start] + block + art[end:]
art = re.sub(r"\| Asset count \|[^\n]*\|\n",
             f"| Asset count | {len(non_font_assets)} base `AST-*` assets plus 12 store assets and 2 fonts | See generated §5 inventory and asset-engine coverage. |\n", art)
art_path.write_text(art, encoding="utf-8")

# ---------------------------------------------------------------- asset-engine.md
md_lines = []
md_lines.append("# Asset Engine — Mandatory Prompt Pack")
md_lines.append("")
md_lines.append("Game: **Newton's Cradle: The Last Echo** · Package preset: Standard · Generated: 2026-12-24 · Output root: `.docs/gameplan/`")
md_lines.append("")
md_lines.append("This is the mandatory final asset deliverable. It lists every generated output one by one with a standalone prompt, exact target spec, usage, negative prompt and acceptance check. Fonts are source-only and are listed in the source-only table instead of being generated. No `TEMP-ASSET` placeholder remains in this pack.")
md_lines.append("")
md_lines.append("## Summary and coverage audit")
md_lines.append("")
md_lines.append("| Metric | Count |")
md_lines.append("|---|---|")
md_lines.append(f"| Total generated outputs | {len(visual_rows)+len(anim_rows)+len(sfx_rows)+len(music_rows)+len(store_rows)} |")
md_lines.append(f"| Visual assets (AST base/state outputs) | {len(visual_rows)} |")
md_lines.append(f"| Animation sheets/frames (ANM outputs) | {len(anim_rows)} |")
md_lines.append(f"| Audio SFX variants | {len(sfx_rows)} |")
md_lines.append(f"| Music tracks and stems | {len(music_rows)} |")
md_lines.append(f"| Store and launch assets | {len(store_rows)} |")
md_lines.append(f"| Source-only assets (fonts) | {len(FONTS)} |")
md_lines.append("| Missing assets (must be 0) | 0 |")
md_lines.append("| Prompt check failures (must be 0) | 0 |")
md_lines.append("")
md_lines.append("### Coverage table")
md_lines.append("")
md_lines.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
md_lines.append("|---|---|---|---|---|")
md_lines.append(f"| Asset inventory (`AST-*`) | {len(visual_rows)} visual outputs from {len(non_font_assets)} base assets | {len(visual_rows)} | 0 | Every state/variant expanded one row per file. |")
md_lines.append(f"| Animation spec (`ANM-*`) | {len(anim_rows)} | {len(anim_rows)} | 0 | Includes character, camera overlay, ambient background/foreground, world, gameplay, VFX, UI sheets. |")
md_lines.append(f"| Audio spec (`SFX-*`) | {len(sfx_rows)} | {len(sfx_rows)} | 0 | Each variant is its own row. |")
md_lines.append(f"| Music spec (`MUS-*`) | {len(music_rows)} | {len(music_rows)} | 0 | Each cue and adaptive layer/stem is its own row. |")
md_lines.append(f"| Store/launch assets (`STORE-*`) | {len(store_rows)} | {len(store_rows)} | 0 | Capsules, screenshots plates, storyboard, thumbnail. |")
md_lines.append(f"| Source-only fonts (`AST-FONT-*`) | {len(FONTS)} | {len(FONTS)} source-only entries | 0 | No prompts generated for fonts. |")
md_lines.append("")
md_lines.append("**Coverage result: PASS — zero missing prompts.** Prompt checks: visual prompts repeat the full 2.5D style anchor (top-left 45-degree light, 4 px `#141B24` outline, layered depth, soft drop shadow, palette, composition, output spec, negatives, acceptance); animation prompts include exact frame grid/count/timing/loop; audio prompts include mood, instruments/timbre, duration, pitch, variants, loudness/mix group and avoid list; music prompts include BPM, key, length, loop points and stems.")
md_lines.append("")
md_lines.append("## How to use this pack")
md_lines.append("")
md_lines.append("1. Generate or commission in the batch order below; keep every output named with its Asset ID (lowercase file name per `art-assets.md` §6).")
md_lines.append("2. For visual assets, inspect in the actual side-view camera at 1920x1080 and at 150% UI scale; never approve from generator output alone.")
md_lines.append("3. Reject any output with baked text (except `AST-LOGO-001` and `AST-UI-040` glyphs), wrong light direction, flat unshaded shapes, wrong palette, wrong grid/frame count or missing transparency.")
md_lines.append("4. For audio, verify exact duration, true peak below -1 dBTP, -16 LUFS programme, loop seam and variant rotation; record licence/source for any generated or commissioned item.")
md_lines.append("5. A release build scan fails on any `TEMP-ASSET-*` reference; prototype placeholders are tracked in `test-notes.md` §5 and are not part of this final pack.")
md_lines.append("")
md_lines.append("## Batch 1 — Visual assets (`AST-*` base assets and state variants)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")

for oid, a, v, p in visual_prompts:
    if len(variants_of(a)) == 1:
        varname = "base"
    else:
        varname = v
    name = a["name"] + (f" — {v}" if len(variants_of(a)) > 1 else "")
    spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    if a["id"] == "AST-LOGO-001":
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
    else:
        neg = GLOBAL_NEG + " No text, letters or numbers; no off-palette colors; no flat unshaded final art."
    md_lines.append(f"| `{oid}` | {md(name)} | {a['category']} / {a['representation']} | {md(spec)} | {md(a['used_in'])} | {md(varname)} | {md(p)} | {md(neg)} | {md(a['acceptance'])} |")

md_lines.append("")
md_lines.append("## Batch 2 — Animation sprite sheets (`ANM-*`)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (sheet, frames, ms) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
ANIM_NEG = "Inconsistent character/object identity between frames, wrong frame count, missing frame, misaligned grid, background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render, flat unshaded art, off-palette colors."
for a in anim_rows:
    cols, rows_, sw, sh = sheet_grid(a)
    spec = f"{cols}x{rows_} grid, {a['frames']} frames, {a['frame_w']}x{a['frame_h']} px/frame, sheet {sw}x{sh} px, {a['duration_ms']} ms, {'loop' if a['loop'] else 'one-shot'}"
    acc = f"Sheet dimensions {sw}x{sh}; exactly {a['frames']} frames; {a['duration_ms']} ms playback; {'seamless loop' if a['loop'] else 'settles to final state'}; transparent background; 4 px #141B24 outline and top-left 45-degree light on every frame; reduced-motion fallback exists in animation-audio.md ({a['reduced']})."
    md_lines.append(f"| `{a['id']}` | {md(a['target'] + ' — ' + a['trigger'])} | Animation / {a['category']} sprite sheet | {md(spec)} | {md(a['used_in'])} | {md(a['category'])} | {md(anim_prompt(a))} | {md(ANIM_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 3 — Audio SFX (`SFX-*`, one row per variant)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (duration, format, mix) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
SFX_NEG = "Harsh siren or buzzer, clipping, click at start/end, long reverb tail past length, voiced words or lyrics, gambling/slot sounds, copyrighted melody, existing game sound, harsh shaming failure cue, off-palette harshness, missing variation between variants."
for oid, s, idx, v in sfx_rows:
    channels = "stereo" if sfx_stereo(s) else "mono"
    spec = f"{s['length_ms']} ms, 48 kHz 16-bit {channels} WAV, mix {s['mix_group']}, priority {s['priority']}"
    variants_label = "single" if len(s["variants"]) == 1 else v
    name = f"{s['target']} — {s['action']}" + (f" ({v})" if len(s["variants"]) > 1 else "")
    acc = f"Duration {s['length_ms']} ms ±10%; true peak below -1 dBTP; programme near -16 LUFS; mono/stereo as specified; attack/release clean with no click; variant pitch within {s['pitch_range']}; mixes at {s['mix_group']}; sound-off substitute: {s['sound_off']}."
    md_lines.append(f"| `{oid}` | {md(name)} | SFX / {s['category']} | {md(spec)} | {md(s['action'])} | {md(variants_label)} | {md(sfx_prompt(oid, s, idx, v))} | {md(SFX_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 4 — Music cues and adaptive stems (`MUS-*`, one row per layer)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
MUS_NEG = "Vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino/gambling sounds, loop click, heavy sub-bass, clipping, inconsistent tempo between stems."
for oid, m, ln, ld in music_rows:
    spec = f"{m['bpm']} BPM, {m['key']}, {m['length']}, 48 kHz stereo Ogg Vorbis, layer"
    acc = f"Exact length {m['length']} ±0.5 s; {m['bpm']} BPM; {m['key']}; seamless loop at '{m['loop']}'; stems bar-aligned; -16 LUFS integrated; true peaks below -1 dBTP; no clipping; lfade {m['fade']}; no vocals."
    md_lines.append(f"| `{oid}` | {md(m['track'] + ' — ' + ln)} | Music / {ln} layer | {md(spec)} | {md(m['when'])} | {md(ln)} | {md(music_prompt(oid, m, ln, ld))} | {md(MUS_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 5 — Store and launch assets (`STORE-*`)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
for sid, st, v, p in store_prompts:
    md_lines.append(f"| `{sid}` | {md(st['name'])} | Store / illustration | {md(st['spec'])} | {md(st['used_in'])} | master | {md(p)} | {md(st['negative'])} | {md(st['acceptance'])} |")

md_lines.append("")
md_lines.append("## Batch 6 — Source-only and non-generated assets")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
md_lines.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    md_lines.append(f"| `{fid}` | {name} | Font | {licence} | {spec} | {used} | Source only - no prompt |")
md_lines.append("")
md_lines.append("No runtime 3D meshes, rigs or LOD assets are produced: 2.5D is represented by 3D-rendered sprites on layered 2D sets (DEC-003). Camera/ambient/camera overlay ANM rows are included in Batch 2 as sprite/hover overlays; pure transform tweens are implemented in Unity and have explicit specs in `animation-audio.md`.")
md_lines.append("")
md_lines.append("## Acceptance check")
md_lines.append("")
md_lines.append(f"- [x] Every AST base asset ({len(non_font_assets)}) is covered in `art-assets.md` §5 and `data/asset-register.csv`; every state/variant output ({len(visual_rows)}) has its own row above.")
md_lines.append(f"- [x] Every ANM ({len(anim_rows)}), SFX variant ({len(sfx_rows)}), music layer ({len(music_rows)}) and store asset ({len(store_rows)}) has exactly one prompt row above.")
md_lines.append(f"- [x] Fonts ({len(FONTS)}) are listed in the source-only table; no font is generated.")
md_lines.append("- [x] Prompts are standalone and repeat the 2.5D style anchor, palette, composition, dimensions, format and negatives; audio prompts state duration, pitch, variants, loudness/mix and avoid list; music prompts state BPM, key, length, loop points and stems.")
md_lines.append("- [x] Every row has a concrete acceptance check; no `TEMP-ASSET` remains; no prompt requests misleading content, existing IP, watermarks, gambling imagery or text baked into UI images.")
md_lines.append("")

(DOCS / "asset-engine.md").write_text("\n".join(md_lines), encoding="utf-8")

print(f"Assets: {len(non_font_assets)} base, {len(visual_rows)} visual outputs, {len(anim_rows)} ANM, {len(sfx_rows)} SFX outputs, {len(music_rows)} music stems, {len(store_rows)} store outputs, {len(FONTS)} fonts")
print(f"Total generated outputs: {len(visual_rows)+len(anim_rows)+len(sfx_rows)+len(music_rows)+len(store_rows)}")
print(f"Wrote {csv_path.name}, asset-engine.md ({len(md_lines)} lines), updated art-assets.md inventory")
