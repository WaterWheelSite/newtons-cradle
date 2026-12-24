"""Base asset and store asset specifications for Newton's Cradle: The Last Echo."""

UI_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
BG_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps on, sRGB on, max size 2048 (source 2560x1440)"
GP_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
VFX_IMPORT = "Sprite sheet, PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 1024"


def AST(id, name, category, purpose, representation, format, size, pivot, import_settings, variants,
        licence, source, acceptance, used_in, desc, palette, composition, atlas="Standalone texture",
        negative="No text, lettering, watermark, signature, existing IP characters, duplicate objects, off-palette colors, blur or JPEG artifacts."):
    return {"id": id, "name": name, "category": category, "purpose": purpose, "representation": representation,
            "format": format, "size": size, "pivot": pivot, "import_settings": import_settings, "variants": variants,
            "licence": licence, "source": source, "acceptance": acceptance, "used_in": used_in, "desc": desc,
            "palette": palette, "composition": composition, "atlas": atlas, "negative": negative}


ASSETS = []
ORIGINAL = "Original - project-owned"
PAL = "copper #C97B4A, amber #F2B65A, cream #F3EAD8, deep indigo #121A27, jade #4F9D9A, ink #141B24"
BRAND_PAL = "copper #C97B4A, amber #F2B65A, cream #F3EAD8, indigo #121A27, jade #4F9D9A, ink #141B24"

# Brand
ASSETS += [
    AST("AST-LOGO-001", "Newton's Cradle logo and wordmark", "Brand", "Splash, main menu, store header and credits logo.", "ui", "PNG with alpha", "1040x360 px", "center", UI_IMPORT,
        ["main"], ORIGINAL, "AST logo", "Emblem reads clearly at 520x180 and 240x83; exact spelling 'NEWTON'S CRADLE' and subtitle 'The Last Echo'; transparent corners; top-left light.",
        "SCR-SPLASH-01, SCR-MENU-01, STORE-001..005",
        "A brass Newton's cradle with three suspended spheres forming a gentle pulse arc around a small glowing amber core; beside it the exact wordmark 'NEWTON'S CRADLE' in warm cream Space Grotesk-style bold sans and subtitle 'The Last Echo' in smaller cream sans; hand-worn enamel and copper with soft shadow.",
        BRAND_PAL, "Horizontal lockup, emblem left occupying 34% width, wordmark and subtitle centered-right, generous 24 px clear margin; text allowed only for this logo."),
    AST("AST-ICON-001", "App icon master", "Brand", "Launcher/shortcut/store icon.", "sprite", "PNG", "512x512 px", "center", UI_IMPORT,
        ["master"], ORIGINAL, "AST icon", "Readable at 64x64 and 256x256: suspended sphere, amber core and Nomi silhouette identifiable; no text; rounded-square safe area 48 px.",
        "Store/launcher, STORE-001..005",
        "A rounded-square app icon: a copper Newton's cradle with one amber-lit sphere swinging into a dark indigo field, a tiny round copper Nomi with one lens eye standing below, concentric pulse rings in brass.",
        "indigo #121A27, copper #C97B4A, amber #F2B65A, jade #4F9D9A, cream #F3EAD8", "Centered emblem within 76% safe circle; strong silhouette; no text."),
    AST("AST-SPLASH-001", "Splash key art", "Brand", "Boot splash background behind logo.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
        ["master"], ORIGINAL, "AST splash", "Logo readable over centre; no text baked in; full-bleed 16:9 with safe crop for 21:9.",
        "SCR-SPLASH-01",
        "A vast frozen clockwork workshop at dawn: giant suspended brass spheres remain still above a maze of rails and gears, while small Nomi stands on a ledge with his amber chest sphere glowing; one slender pulse ribbon arcs across the hall.",
        BRAND_PAL + ", dawn rose #E6A27C", "Side-view wide vista, Nomi lower-left third, giant suspended spheres leading right, open sky centre for logo overlay; full bleed."),
]

# Backgrounds
BG_DESCS = {
    "C1": {
        "FAR": ("Quiet Workshop far background plate: cool slate-teal to pale grey sky, distant floating clock-tower silhouettes in haze, thin grey cloud bands, one faint amber glow on horizon.", "slate #1B2A3A to pale teal #8BA6B0, haze #A6B4C2, amber accent #F2B65A, cloud #C9D2DA"),
        "MID": ("Quiet Workshop mid background plate: dead workshop towers, hanging brass chains, frozen wind-chimes, dormant clock faces, soft steam wisps.", "slate #223247, copper #C97B4A, teal #4F9D9A, cream #F3EAD8, faded amber #B58B55"),
        "NEAR": ("Quiet Workshop playable-architecture plate: weathered copper-and-indigo workshop terraces, round keyhole windows, hanging spheres, dormant gears and clean ledges for Nomi and posts; background only, no characters or interactive objects.", "copper #C97B4A, indigo #223247, cream #F3EAD8, jade #4F9D9A, dim amber #D8A65C"),
        "FG": ("Quiet Workshop foreground overlay: blurred brass chains and suspended cream dust motes at upper corners; transparent centre and edges safe for HUD.", "copper #9C5B35, cream #F3EAD8, dark edge #121A27, alpha 70% edges"),
    },
    "C2": {
        "FAR": ("Mossbell Reach far background plate: cold grey-green sky, frozen cloud sea below, distant crooked bell towers and floating garden island silhouettes, thin pale mist.", "grey-green #4C6B6A to pale mist #C9D2DA, cloud #E6EEE8, moss accent #6FA58A, faded gold #D8C28A"),
        "MID": ("Mossbell Reach mid background plate: mossy stone arches, giant dormant bird perches, hanging garden bells, frozen waterfall ribbons, soft green haze.", "stone #5C6F76, moss #6FA58A, copper #C97B4A, jade #4F9D9A, cream #F3EAD8"),
        "NEAR": ("Mossbell Reach playable-architecture plate: moss-covered brass rail, flower boxes, dormant lantern strings, round stone ledges for creatures, clean ledges for Nomi and posts; background only, no characters or interactive objects.", "moss #6B9B7A, stone #6C7C84, copper #C97B4A, cream #F3EAD8, lantern #F2B65A"),
        "FG": ("Mossbell Reach foreground overlay: blurred fern fronds and suspended dew droplets at bottom corners, transparent centre; light airy framing.", "fern #5B8F72, dew #C9E3E8, cream #F3EAD8, alpha 70% edges"),
    },
    "C3": {
        "FAR": ("The Long Ring far background plate: vast amber-grey hall fading into indigo shadow, giant suspended sphere silhouettes in rows, distant ring rails and arches; calm not scary.", "amber-grey #5A5150 to indigo #1B2238, faded copper #8F6C52, dust glow #D8B27A at 20%"),
        "MID": ("The Long Ring mid background plate: colossal Newton's cradle frames, brass chains, dormant bell columns, dust-hazed arches, cold braziers with faint amber embers.", "amber-grey #4A4448, indigo #24304A, copper #A86A45, ember #D98E55, dust #C9D2DA"),
        "NEAR": ("The Long Ring playable-architecture plate: riveted brass rail, stone catwalks, cracked floor bell, fragile seals on columns, clean ledges for spheres and posts; background only, no characters or interactive objects.", "indigo #2A3650, stone #5F6672, copper #C97B4A, rust #A65B50, amber #E7B65C"),
        "FG": ("The Long Ring foreground overlay: blurred chain links and hanging dust motes at left and right edges, transparent centre; subdued depth.", "copper #7A553E, dust #C9D2DA, indigo #121A27, alpha 65% edges"),
    },
    "C4": {
        "FAR": ("The First Cradle far background plate: pre-dawn cloud sea in lavender and rose, pale gold horizon, tiny floating region silhouettes, a few faint morning stars.", "pre-dawn #3A3F72 to rose #E6A27C, cream #F3EAD8, gold #F2B65A, indigo #121A27"),
        "MID": ("The First Cradle mid background plate: the colossal original cradle with giant first sphere held by brass clamps, concentric golden rings, ivory pulse threads, cloud ribbons.", "copper #C97B4A, bright gold #F2B65A, ivory #F3EAD8, rose #E6A27C, indigo #223247"),
        "NEAR": ("The First Cradle playable-architecture plate: observatory platform, cartographer map table, brass rail, dawn braziers, sleeping Warden pedestal, clean ledges for Nomi and posts; background only, no characters or interactive objects.", "copper #C97B4A, cream #F3EAD8, amber #F2B65A, dawn rose #E6A27C, slate #2E455C"),
        "FG": ("The First Cradle foreground overlay: blurred ivory petals and thin golden pulse threads at upper and lower corners, transparent centre; airy depth.", "ivory #F3EAD8, gold #F2B65A, rose #E6A27C, alpha 60% edges"),
    },
}
CH_NAMES = {"C1": "The Quiet Workshop", "C2": "Mossbell Reach", "C3": "The Long Ring", "C4": "The First Cradle"}
for c, layers in BG_DESCS.items():
    for layer, (desc, pal) in layers.items():
        is_fg = layer == "FG"
        fmt = "PNG with alpha (transparent centre)" if is_fg else "PNG (full bleed)"
        purpose = f"Chapter {c[-1]} ({CH_NAMES[c]}) {layer} environment layer."
        acc = ("Full-bleed 2560x1440, transparent centre, foreground covers <10% of screen edges, no opaque central occlusion; 4 px ink outline and 45-degree top-left light on silhouettes; no text." if is_fg
               else "Full-bleed 2560x1440; horizon at 58-62% height; readable 16:9 and 21:9 safe crop; architecture follows top-left 45-degree light, 4 px ink outline, 2-3 stop gradients; no characters, operators, UI or text.")
        ASSETS.append(AST(f"AST-BG-{c}-{layer}", f"{CH_NAMES[c]} {layer} layer", "Background", purpose, "background", fmt,
                          "2560x1440 px", "center", BG_IMPORT, ["base"], ORIGINAL, "AST background art", acc,
                          f"CHAP-{c[-1]}, SCR-MAP-01, SCR-GAME-01", desc, pal,
                          f"Orthographic side-view 16:9 full-bleed plate; clear mid-band for characters/spheres at lower third; {layer} depth in four-layer stack; no text, UI or characters."))

MAP_DESC = {
    "001": ("The Quiet Workshop chapter map: cut-away illustrated workshop island floating above a pale cloud sea, 6 medallion nodes along a curved brass pulse rail, hanging spheres, one lit amber lamp on horizon.", "slate #1B2A3A, copper #C97B4A, cream #F3EAD8, amber #F2B65A"),
    "002": ("Mossbell Reach chapter map: floating moss-garden region with stone arches, dormant bell towers, frozen waterfall, 6 medallion nodes along a winding rail, hanging garden bells.", "grey-green #4C6B6A, moss #6B9B7A, copper #C97B4A, cream #F3EAD8, amber #F2B65A"),
    "003": ("The Long Ring chapter map: vast cut-away hall of giant suspended spheres, brass cradle frames, cracked floor bell, 6 medallion nodes along a descending golden rail.", "indigo #223247, amber-grey #5A5150, copper #C97B4A, amber #F2B65A"),
    "004": ("The First Cradle chapter map: observatory above a dawn cloud sea, colossal cradle with giant first sphere held by clamps, four region silhouettes gathering, map table with twelve tiny Echo lights, 6 medallion nodes on a curved brass rail.", "pre-dawn #3A3F72, rose #E6A27C, copper #C97B4A, cream #F3EAD8, gold #F2B65A"),
}
for i, (k, (desc, pal)) in enumerate(MAP_DESC.items(), start=1):
    ASSETS.append(AST(f"AST-MAP-{k}", f"Chapter {i} map backdrop", "Map", f"Illustrated chapter-select backdrop for CHAP-0{i}.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
                      ["base"], ORIGINAL, "AST map art", "Node rail readable and unobstructed; 6 node positions align to 96 px medallions; no baked UI text or numbers; top-left 45-degree light; 4 px ink outlines on architecture.",
                      f"SCR-MAP-01, CHAP-0{i}", desc, pal, "Side-on scenic overview, nodes arranged left-to-right along the brass pulse rail with clear space above each node for medallions and labels; no baked UI, text or characters."))

WORLD_DESC = [
    ("AST-WORLD-001A", "RESTORE-01A lamp overlay", "Single warm lit lamp overlay for Quiet Workshop near layer.", "One small warm amber workshop wall-lamp glowing on transparent background, copper bracket and tiny gear.", "copper #C97B4A, amber #F2B65A, indigo #121A27"),
    ("AST-WORLD-001B", "RESTORE-01B workshop lit overlay", "Open workshop window and turning gear row for Quiet Workshop.", "A round keyhole window swung open with warm light spilling out, a neat row of six lit amber lamps and turning brass gear teeth; transparent background.", "amber #F2B65A, copper #C97B4A, cream #F3EAD8"),
    ("AST-WORLD-002", "RESTORE-02 rail, chimes, sunrise overlay", "Observatory rail rise, swinging wind-chimes and sunrise stripe for Quiet Workshop.", "Raised brass observatory rail with swinging wind-chimes and a thin rose-gold sunrise stripe across the upper sky; transparent background.", "gold #F2B65A, copper #C97B4A, rose #E6A27C, cream #F3EAD8"),
    ("AST-WORLD-003", "RESTORE-03 garden bloom overlay", "Moss bloom, stream drip and night-bloom for Mossbell Reach.", "Moss spreading across stone with glowing green tips, first water drops from a frozen stream and one large cream-and-gold night-bloom opening; transparent background.", "moss #6B9B7A, jade #4F9D9A, cream #F3EAD8, amber #F2B65A"),
    ("AST-WORLD-004", "RESTORE-04 heart window and fountain overlay", "Glowing heart window, flowing fountain and lifting petals for Mossbell Reach.", "Tall amber heart-window glowing, a stone fountain flowing upward with sparkling drops and coral petals lifting; transparent background.", "amber #F2B65A, copper #C97B4A, coral #F0A58F, cream #F3EAD8"),
    ("AST-WORLD-005", "RESTORE-05 warm braziers overlay", "Long Ring braziers warmed and cracked bell glowing.", "Three stone-and-brass braziers with warm amber flames and a cracked floor bell glowing softly from within; transparent background.", "indigo #223247, copper #C97B4A, amber #E7B65C, stone #5F6672"),
    ("AST-WORLD-006", "RESTORE-06 Echo Chamber overlay", "Lanterns lit, resonator rings turning, gold floor line for Long Ring.", "A row of glass-and-brass lanterns lit along an Echo Chamber wall, concentric resonator rings turning slowly and a thin glowing gold line along the floor; transparent background.", "indigo #223247, jade #4F9D9A, amber #F2B65A, copper #C97B4A"),
    ("AST-WORLD-007", "RESTORE-07 Cradle rings and map table overlay", "First Cradle outer rings gold and map table with twelve Echo lights.", "Colossal copper cradle rings glowing gold with a warm halo, and a brass observatory map table lit by twelve tiny Echo markers; transparent background.", "gold #F2B65A, copper #C97B4A, cream #F3EAD8, rose #E6A27C"),
    ("AST-WORLD-008", "RESTORE-08 regions link and full dawn overlay", "Four regions linked by golden pulse ribbon at full dawn.", "Four floating region silhouettes linked by a gentle golden pulse ribbon around the First Cradle, full rose-gold dawn sky, ivory petals rising; transparent upper overlay.", "rose #E6A27C, gold #F2B65A, cream #F3EAD8, lavender #8B7BB5"),
]
for id, name, purpose, desc, pal in WORLD_DESC:
    ASSETS.append(AST(id, name, "Restoration", purpose, "rendered_sprite", "PNG with alpha", "2560x1440 px", "center", BG_IMPORT,
                      ["restored-overlay"], ORIGINAL, "AST restoration art", "Overlay aligns to matching chapter plate at 2560x1440; transparent outside changed area; light direction top-left; no text/characters; before/after swap readable at 1080p.",
                      "SCR-MAP-01, SCR-GAME-01", desc, pal, "Full-frame transparent overlay registered to same camera and horizon as matching AST-BG chapter layer; only changed landmark/sky elements visible."))

EPI_DESC = [
    ("AST-EPI-001", "Ending 1 — Let It Rest", "Nomi sits on the still First Cradle at twilight, one small workshop sphere glowing softly behind him, Vesper standing guard, world resting in quiet blue-gold stillness, not broken.", "deep indigo #121A27, copper #C97B4A, amber #F2B65A, cream #F3EAD8, twilight blue #3A4B7A"),
    ("AST-EPI-002", "Ending 2 — First Light", "Nomi strikes the first sphere at full force as a wave of golden pulse rings sweeps across Resonance; regions light in a wild bright cascade, the Warden’s great eyes opening on the horizon.", "sky #8EC5FF, gold #FFD36A, copper #C97B4A, cream #F3EAD8, dawn rose #E6A27C"),
    ("AST-EPI-003", "Ending 3 — The Living Cradle", "Nomi, Vesper, Tik, the Warden and the living creatures stand around the First Cradle as twelve Echo lights form a calm measured ring; the Warden’s chest cradle beats in time with the world at dawn.", "gold #FFD36A, cream #F3EAD8, jade #4F9D9A, copper #C97B4A, dawn rose #E6A27C"),
]
for id, name, desc, pal in EPI_DESC:
    ASSETS.append(AST(id, name, "Epilogue", f"Final illustration for {name}.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
                      ["master"], ORIGINAL, "AST epilogue art", "Readable at 1920x1080; lower-third left clear for 2-line title/text panel; no baked text; all three endings share dawn/twilight palette and visual dignity; no 'best ending' visual ranking.",
                      "SCR-EPILOGUE-01, SCR-ECHO-ARCHIVE-01", desc, pal, "Wide cinematic side-view tableau, horizon upper third, main figures mid-frame, open lower-third-left for epilogue text panel; warm top-left light."))

CHAR_DESC = {
    "001": ("Nomi", "A tiny round mechanical creature, 0.75 m tall, copper-and-glass body with a visible amber sphere floating in a circular chest window, one large round lens eye, two short magnetic hands, spring-wound tail and little brass feet.", "copper #C97B4A, glass #8FD3E8, amber #F2B65A, jade #4F9D9A, indigo #121A27, ink #141B24"),
    "002": ("Vesper", "A tall human-shaped clockwork engineer in a slate-blue long coat with brass epaulettes, silver-streaked hair, warm tired eyes, carrying a tuning-fork staff and a large wind-up key at her belt.", "slate #2E455C, copper #C97B4A, cream #F3EAD8, warm skin #D8A07A, amber #F2B65A, ink #141B24"),
    "003": ("Tik", "A small brass songbird with a cracked glass wing, teal enamel feather plates, a tiny bell in the chest, bright amber eye and copper feet.", "brass #C97B4A, teal #4F9D9A, amber #F2B65A, glass #8FD3E8, ink #141B24"),
    "004": ("The Warden", "A 4 m seated brass-and-stone automaton with two round sphere-pan eyes, a small Newton's cradle visible inside its ribcage, moss and tiny bell-chains on shoulders, crown of dormant gears.", "weathered brass #A8874F, stone #6C7C84, moss #6B9B7A, cream #F3EAD8, amber #F2B65A, ink #141B24"),
}
for k, (name, desc, pal) in CHAR_DESC.items():
    ASSETS.append(AST(f"AST-CHAR-{k}", f"{name} character render sheet", "Character", f"Master 3D-rendered 2.5D character sprite sheet for {name}; animation frames derive from this identity.", "rendered_sprite", "PNG with alpha", "1024x1024 px", "bottom-centre", GP_IMPORT,
                      ["base-pose"], ORIGINAL, "AST character art", f"{name} identity matches all ANM-CH-{k} rows (silhouette, palette, props); 4 px ink outline, top-left highlight, soft contact shadow; transparent corners; no text; readable at 150 px height.",
                      f"SCR-GAME-01, SCR-STORY-01, ANM-CH-{k}-*", f"Full-body 3/4 side-view character render of {desc} Standing neutral pose, facing slightly right, centered with 48 px clear margin.", pal,
                      "Single character centered, full body visible, feet at bottom-centre pivot, 3/4 side view facing right, transparent background; 4 px ink outline; soft contact shadow."))
    ASSETS.append(AST(f"AST-PORTRAIT-{k}", f"{name} story portrait", "Portrait", f"Story overlay and Echo Theatre portrait for {name}.", "portrait", "PNG with alpha", "600x720 px", "bottom-centre", UI_IMPORT,
                      ["neutral"], ORIGINAL, "AST portrait art", f"{name} matches AST-CHAR-{k}; head and shoulders readable inside 300x360 display; transparent background; 4 px ink outline; no text; 45-degree top-left light.",
                      "SCR-STORY-01, SCR-ECHO-ARCHIVE-01", f"Head-and-shoulders story portrait of {desc} with gentle, approachable expression, three-quarter view, warm rim light.", pal,
                      "Upper-body portrait centered, shoulders cropped at bottom edge, eyes on upper-third, transparent background."))

CREATURE_DESC = [
    ("AST-CREAT-001", "Frozen Turtle render", "Large moss-backed mechanical turtle with brass shell seams, sleepy amber eyes and stone-jade plating; dormant pose. Used for turtle living-mechanism art and animations.", "moss #6B9B7A, stone #6C7C84, brass #C97B4A, amber #F2B65A, ink #141B24"),
    ("AST-CREAT-002", "Sleeping Giant render", "Colossal gentle stone-and-brass giant seated with huge articulated hands, round stone-brass face and warm chest lights; dormant pose. Used for giant living mechanism art and animations.", "stone #6C7C84, weathered brass #A8874F, amber #F2B65A, moss #6B9B7A, ink #141B24"),
    ("AST-CREAT-003", "Mechanical Heart render", "Glass-and-brass heart-shaped mechanism with nested gears, amber inner lantern and soft copper ribs; dormant pose. Used for heart living mechanism art and animations.", "copper #C97B4A, glass #F2B65A, cream #F3EAD8, jade #4F9D9A, ink #141B24"),
]
for id, name, desc, pal in CREATURE_DESC:
    ASSETS.append(AST(id, name, "Creature", name + " master render used by living-mechanism animations.", "rendered_sprite", "PNG with alpha", "1024x1024 px", "bottom-centre", GP_IMPORT,
                      ["dormant"], ORIGINAL, "AST creature art", "Single creature readable at 200 px; friendly non-threatening silhouette; 4 px ink outline, top-left highlight; transparent background; no text.",
                      "SCR-GAME-01, SCR-STORY-01", f"Full-body 3/4 side-view render of {desc} Centered with 48 px clear margin.", pal,
                      "Single creature centered, full body visible, bottom-centre pivot, transparent background, 4 px ink outline, soft contact shadow."))

GP_LIST = [
    ("AST-GP-001", "Light sphere", "Striker sphere", "Mass 1 Light striker/relay sphere with single-ring badge and one band.", "rendered_sprite", "PNG", "192x192 px", "center", GP_IMPORT, "Small sky-blue enamel sphere with one thin brass ring, tiny keyhole pivot and bright top-left highlight; transparent background; no text.",
     "SCR-GAME-01, LVL-01-01", "A small round sky-blue enamel sphere with a single thin brass band around its waist, polished copper cap and central pivot pin; light and easy to lift, hand-worn.", "sky #8FD3E8, copper #C97B4A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-002", "Medium sphere", "Striker sphere", "Mass 2 Medium striker/relay sphere with double-ring badge and two bands.", "rendered_sprite", "PNG", "224x224 px", "center", GP_IMPORT, "Medium amber sphere with two brass bands and double ring badge; transparent background; no text.",
     "SCR-GAME-01, LVL-01-04", "A medium round amber-brass sphere with two inlaid copper bands, a broader pivot collar and a soft gold reflection; sturdy and balanced, hand-worn.", "amber #F2B65A, copper #C97B4A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-003", "Heavy sphere", "Striker sphere", "Mass 3 Heavy striker/relay sphere with triple-ring badge and three bands.", "rendered_sprite", "PNG", "256x256 px", "center", GP_IMPORT, "Large plum-and-brass sphere with three thick bands, reinforced pivot, heavier silhouette; transparent background; no text.",
     "SCR-GAME-01, LVL-01-02", "A large round plum-coated iron sphere with three thick copper bands, heavy bolted pivot collar and deep specular highlight; solid and weighty, hand-worn.", "plum #B56B8A, copper #C97B4A, amber #F2B65A, ink #141B24"),
    ("AST-GP-004", "Resonator", "Resonance node", "Glass-and-brass jar/ring resonator that stores pulse charge.", "rendered_sprite", "PNG", "192x256 px", "bottom-centre", GP_IMPORT, "Rounded glass jar with brass rings and inner amber glow, concentric ring icon; transparent background; no text.",
     "SCR-GAME-01, LVL-01-05, ANM-GP-007-resonator-store", "A rounded glass jar cradled in brass rings with an inner amber swirl of stored motion, a small copper release valve and a jade glass base; transparent background.", "jade #4F9D9A, amber #F2B65A, copper #C97B4A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-005", "Gate mechanism", "Gate", "Mechanical gate/bridge that opens on a valid pulse and shows a goal marker recess.", "rendered_sprite", "PNG", "320x320 px", "bottom-centre", GP_IMPORT, "Ornate copper gate with circular lock seam and gear hinge, hand-worn; transparent background; no text.",
     "SCR-GAME-01, LVL-01-01, ANM-GP-009-gate-open", "A rounded copper-and-indigo gate mechanism with a circular lock seam, brass gear hinge and a small cream goal medallion recess on top; friendly, heavy and hand-worn.", "copper #C97B4A, indigo #223247, amber #F2B65A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-006", "Strike Post", "Interaction point", "Left/right strike post with direction arrow and beacon.", "rendered_sprite", "PNG", "128x256 px", "bottom-centre", GP_IMPORT, "Slender copper post with round top beacon and arrow plate; transparent background; no text.",
     "SCR-GAME-01, LVL-01-01, ANM-GP-012-post-idle", "A slender copper-and-indigo strike post with a glowing amber beacon top, round direction arrow plate at chest height and stable weighted base with gear teeth.", "copper #C97B4A, amber #F2B65A, indigo #223247, cream #F3EAD8, ink #141B24"),
    ("AST-GP-007", "Release Lever", "Interaction point", "Release lever for a resonator with jade ready glow.", "rendered_sprite", "PNG", "128x192 px", "bottom-centre", GP_IMPORT, "Short brass lever with rounded handle and jade charge ring; transparent background; no text.",
     "SCR-GAME-01, LVL-01-05, ANM-GP-013-lever-idle", "A short copper release lever with a rounded cream handle, jade glass charge ring at its base and small brass hinge; ready-to-pull friendly silhouette.", "copper #C97B4A, jade #4F9D9A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-008", "Optional Echo node", "Optional collectible", "Golden Echo bell/node with open-circle petals marking an optional collectible.", "rendered_sprite", "PNG", "192x192 px", "bottom-centre", GP_IMPORT, "Golden flower-bell with open ring and two orbiting petals, distinct silhouette; transparent background; no text.",
     "SCR-GAME-01, LVL-01-06, ANM-GP-011-echo-open", "A small golden flower-shaped Echo bell with a glowing open circle at its heart, two delicate copper petals and a tiny jade stem; inviting and optional-looking.", "gold #F2B65A, copper #C97B4A, jade #4F9D9A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-009", "Fragile Seal", "Hazard marker", "Cracked-ring brass seal that marks a fragile node and its numeric limit.", "rendered_sprite", "PNG", "192x192 px", "center", GP_IMPORT, "Cracked copper ring with zigzag band and small bell icon; no text; transparent background.",
     "SCR-GAME-01, LVL-03-01, ANM-VFX-009-fragile-pulse", "A cracked copper ring seal with a zigzag rust-red band, small bell silhouette in the centre and a faint amber warning glow; visibly fragile but not scary.", "rust #D46A5E, copper #C97B4A, amber #F2B65A, cream #F3EAD8, ink #141B24"),
    ("AST-GP-010", "Tuning Lens station", "Inspection station", "Small lens pedestal used as Pulse View/tuning focus marker in dioramas.", "rendered_sprite", "PNG", "192x256 px", "bottom-centre", GP_IMPORT, "Brass pedestal with round teal glass lens and small orbit rings; transparent background; no text.",
     "SCR-GAME-01", "A small copper pedestal holding a round teal glass tuning lens with two thin orbit rings and a tiny amber beacon; clean silhouette.", "jade #4F9D9A, copper #C97B4A, amber #F2B65A, cream #F3EAD8, ink #141B24"),
]
for (id, name, cat, purpose, rep, fmt, size, piv, imp, acc, used, desc, pal) in GP_LIST:
    ASSETS.append(AST(id, name, cat, purpose, rep, fmt, size, piv, imp, ["base"], ORIGINAL, "AST object art", acc, used, desc, pal,
                      "Single object centered, full silhouette visible, bottom-centre pivot (center for spheres/seals), transparent background, 4 px ink outline, soft contact shadow for grounded objects."))

VFX_LIST = [
    ("AST-VFX-001", "Colour step 1 spark burst", "256x256 px", "4 copper sparks (#F2B65A / #FFE1A6) in a soft radial burst, single-ring shape cue, transparent background.", "gold #F2B65A, glow #FFE1A6", "SCR-GAME-01, DM-001"),
    ("AST-VFX-002", "Colour step 2 double ring", "256x256 px", "Double gold ring with small check-notch shape cue (#F0A45A / #FFD08A), 8 tiny sparks, transparent background.", "amber #F0A45A, glow #FFD08A", "SCR-GAME-01, DM-002, DM-003, DM-006"),
    ("AST-VFX-003", "Colour step 3 feather spiral", "256x256 px", "Twelve amber-coral feather petals in a soft spiral (#F0925C / #FFC27A), transparent background.", "coral #F0925C, glow #FFC27A", "SCR-GAME-01, DM-004, DM-005, DM-016"),
    ("AST-VFX-004", "Colour step 4 pulse ring", "256x256 px", "Coral gear-ring outline with 16 peach petals (#E87862 / #FFB56B), transparent background.", "coral #E87862, glow #FFB56B", "SCR-GAME-01, DM-007, DM-008"),
    ("AST-VFX-005", "Colour step 5 full ring burst", "512x512 px", "Rose-copper full ring burst with 24 sparks (#D95A6A / #FFD7A8) and check-medallion halo, no white flash, transparent background.", "rose-copper #D95A6A, glow #FFD7A8", "SCR-SOLVED-01, DM-009"),
    ("AST-VFX-006", "Colour step 6 motes and halo", "512x512 px", "Warm gold concentric halo with 32 drifting motes (#FFD36A / #FFF1C9), transparent background.", "gold #FFD36A, glow #FFF1C9", "SCR-GAME-01, SCR-MAP-01, SCR-EPILOGUE-01, DM-011, DM-012, DM-017"),
    ("AST-VFX-007", "Optional Echo marker", "128x128 px", "Small golden open-circle marker with two orbiting petals and a faint Echo glint, transparent background.", "gold #F2B65A, cream #F3EAD8", "SCR-GAME-01, DM-016"),
    ("AST-VFX-008", "Pulse ribbon strip", "512x128 px", "Luminous horizontal pulse ribbon with arrowhead, amber-to-cream gradient with jade tip, transparent background, usable as 6-frame strip.", "amber #F2B65A, jade #4F9D9A, cream #F3EAD8", "SCR-GAME-01, ANM-VFX-008-pulse-ribbon"),
]
for id, name, size, desc, pal, used in VFX_LIST:
    ASSETS.append(AST(id, name, "VFX", f"Reward/feedback particle sprite for {used}.", "vfx", "PNG with alpha", size, "center", VFX_IMPORT,
                      ["base"], ORIGINAL, "AST VFX art", "Transparent background; palette hex matches named step; <3 luminance pulses and no full-screen flash; readable at 128 px; shape backup included; no text.",
                      used, desc, pal, "Centered symmetrical burst or marker, 16 px clear margin, designed to overlay node/medallion without covering text."))

UI_COMPONENTS = [
    ("AST-UI-001", "Primary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "pressed", "disabled", "success"],
     "Copper primary button plate with bevel 8 px (ELEV-2), 4 px #141B24 outline, top-left cream highlight, bottom lip, subtle enamel grain, 16 px corner radius.",
     "copper #C97B4A, highlight #F2B65A, deep #121A27, cream #F3EAD8, ink #141B24", "Wide rounded button plate centered, 48 px 9-slice border, generous centre tile for text overlay (text not baked in).",
     "Deep label #121A27 on copper = 5.33:1; pressed shifts highlight/lip down 8 px; focus adds outer #8EC5FF + inner #F3EAD8 ring; disabled desaturated with lock glyph; success check badge space; no text."),
    ("AST-UI-002", "Secondary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "pressed", "disabled", "success"],
     "Jade secondary button plate with bevel 6 px (ELEV-1), 4 px outline, top-left cream highlight, rounded 14 px corners, cloth-grain texture.",
     "jade #4F9D9A, lighter #6FC2BD, deep #121A27, cream #F3EAD8, white #FFFFFF, ink #141B24", "Wide rounded button plate, 48 px border, centre tile left empty for deep/cream text overlay.",
     "Deep label #121A27 on jade = 5.51:1; pressed fill #3D7F7C with white label = 4.64:1; focus double ring; disabled desaturated + lock; success check badge; no text."),
    ("AST-UI-003", "Icon button", "9-slice UI sprite", "256x256 px PNG with alpha, 9-slice border 40 px", "center", ["default", "hover", "focus", "pressed", "disabled"],
     "Circular copper medallion button with bevel 6 px (ELEV-1), 4 px ink outline, inner cream ring, top-left highlight and soft shadow.",
     "copper #C97B4A, highlight #F2B65A, cream #F3EAD8, deep #121A27, ink #141B24", "Circular medallion centered with 20 px clear margin; centre left open for 32 px icon overlay.", "64 px display readable; focus double ring; pressed shifts down 6 px; disabled desaturated + lock; no icon/text baked."),
    ("AST-UI-004", "Card / list row", "9-slice UI sprite", "768x192 px PNG with alpha, 9-slice border 40 px", "center", ["default", "hover", "focus", "selected", "disabled", "completed"],
     "Indigo-and-slate card plate with bevel 6 px (ELEV-1), copper edge trim, 20 px rounded corners, paper/brass texture, left icon recess.",
     "slate #223247, copper #C97B4A, cream #F3EAD8, jade #4F9D9A, ink #141B24", "Horizontal card centered, icon recess left 80 px, content area centre/right, 40 px 9-slice border.", "Cream text on slate = 10.88:1; selected has copper underline + raised 3 px; completed has check badge recess; disabled desaturated; no text baked."),
    ("AST-UI-005", "Modal / panel frame", "9-slice UI sprite", "1024x1024 px PNG with alpha, 9-slice border 64 px", "center", ["panel", "modal", "toast", "backlash-accent", "solved-accent"],
     "Ornate copper-rimmed indigo panel frame with bevel 12 px (ELEV-3), 5 px ink outline, inner cream border line, corner gear/arc filigree, soft thick shadow; variants add rust border (backlash) or rose-gold border (solved).",
     "slate #223247, copper #C97B4A, highlight #F2B65A, cream #F3EAD8, ink #141B24, rust #D46A5E, rose #D95A6A", "Large rectangular panel centered, 64 px ornate border, clear centre and safe padding, corner filigree within border only.", "Interior supports 10.88:1 cream text; 9-slice corners intact at all sizes; panel (L2, bevel 8 px) vs modal (L3, bevel 12 px) distinct; accents paired with icons/text; no text baked."),
    ("AST-UI-006", "Tab and story frame", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 40 px", "center", ["tab-default", "tab-hover", "tab-focus", "tab-selected", "tab-disabled", "story-frame"],
     "Copper-trimmed indigo tab with bevel 6 px, rounded top corners, plus wide story letterbox frame with warm cream inner border and soft shadow; top-left highlight and ink outline.",
     "slate #223247, copper #C97B4A, cream #F3EAD8, jade #4F9D9A, ink #141B24", "Tab variants: 4:1 tab plate with bottom-edge conceal; story-frame variant: wide 6:1 panel with 40 px border and generous clear interior.", "Selected tab raised 4 px with amber underline; focus double ring; story-frame interior contrast ≥10.88:1 for cream text and 2-line layout; no text baked."),
    ("AST-UI-007", "Toggle switch", "2-layer sprite", "176x88 px PNG with alpha", "center", ["off", "on", "hover", "focus", "disabled"],
     "Rounded pill track with inset knob, copper rim, jade/amber states, bevel 4 px, top-left highlight, ink outline; knob carries check (on) or cross (off) glyph.",
     "copper #C97B4A, jade #4F9D9A, cream #F3EAD8, slate #223247, ink #141B24", "Horizontal pill track centered with 36 px knob at left (off) or right (on), 8 px inner padding.", "On/off differ by knob position, check/cross glyph and colour; focus double ring; disabled desaturated + lock; no text baked."),
    ("AST-UI-008", "Slider track and thumb", "2-layer sprite", "720x80 px PNG with alpha", "center", ["track", "thumb-default", "thumb-hover", "thumb-focus", "thumb-dragging", "thumb-disabled"],
     "Slim copper-and-indigo slider track with 5% tick grooves and a round porcelain-and-copper thumb with bevel and top-left highlight.",
     "slate #223247, copper #C97B4A, cream #F3EAD8, jade #4F9D9A, ink #141B24", "Track horizontal 720x32 px centered; thumb 40x40 px circular, centered on value position; variants separate.", "Track visible at 3:1 against panel; thumb states distinct by ring/glow and glyph; focus double ring; no text/numbers baked."),
    ("AST-UI-009", "Progress bar and pulse meter", "2D sprite", "480x64 px and 360x20 px PNG", "center", ["progress-empty", "progress-partial", "progress-full", "pulse-idle", "pulse-sending", "pulse-settled", "pulse-warning"],
     "Copper-rimmed progress bar with cream-to-amber fill; pulse meter as horizontal wave-line with arrow node; warning variant shows triangle icon and zigzag band.",
     "copper #C97B4A, amber #F2B65A, green #6FCB8F, rust #D46A5E, cream #F3EAD8, slate #121A27", "Progress bar horizontal rounded ends; pulse meter horizontal with centre notch and icon recess; numeric label added beside bar, not baked.", "Balanced/pulse states use icon + pattern + numeric text; contrast ≥3:1 essential UI; no text baked."),
    ("AST-UI-010", "Power Ring", "2D sprite + wedges", "480x480 px PNG", "center", ["closed", "power1", "power2", "power3", "safe", "overshoot", "disabled"],
     "Three large 120-degree wedges in a brass-and-indigo ring with centre readout recess; selected wedges glow amber; overshoot shows rubble-triangle and zigzag band.",
     "copper #C97B4A, amber #F2B65A, cream #F3EAD8, rust #D46A5E, indigo #121A27, ink #141B24", "Circular ring centered on 480x480 transparent canvas, wedges 72 px min target, clear centre for predicted-pulse text.", "Power 1/2/3 differ by number label + wedge count + arrow notch; overshoot shows triangle/zigzag and text; focus ring; no text or numerals baked into the sprite (numbers are rendered as UI text)."),
    ("AST-UI-011", "Node status chip", "9-slice sprite", "240x80 px PNG with alpha, 9-slice border 24 px", "center", ["light", "medium", "heavy", "resonator", "living", "fragile", "optional-echo", "active", "goal"],
     "Compact tag plate with left icon recess and pattern band: single/double/triple ring and bands for spheres; concentric rings for resonator; scallop for living; zigzag for fragile; dashed halo for Echo; check/solid outline for active/goal.",
     "sky #8FD3E8, amber #F2B65A, plum #B56B8A, jade #4F9D9A, coral #F0A58F, rust #D46A5E, gold #FFD36A, green #6FCB8F, deep #121A27", "Horizontal rounded chip with icon recess left 48 px and value text area right; 24 px 9-slice border.", "Each state distinct by icon + pattern + text; deep text contrast ≥4.52:1 on all fills; no text/numbers baked."),
    ("AST-UI-012", "Echo / Memory Card frame", "9-slice sprite", "720x220 px PNG with alpha, 9-slice border 40 px", "center", ["revealed", "optional", "skipped"],
     "Warm cream-paper card with ornate copper corners, bevel 8 px (ELEV-2), Echo medallion at left, subtle woven texture, soft shadow; optional variant has gold Echo ribbon; skipped variant has muted page fold.",
     "cream #F3EAD8, copper #C97B4A, gold #F2B65A, jade #4F9D9A, deep #121A27, ink #141B24", "Horizontal card 720x220 px with 40 px border, Echo medallion left, story text area right; no text baked.", "Deep text on cream = 14.61:1; medallion + icon and level separate; optional/skip states differ by icon/ribbon/text; no text baked."),
    ("AST-UI-013", "Hint panel frame", "9-slice sprite", "560x600 px PNG with alpha, 9-slice border 48 px", "center", ["tier1", "tier2", "tier3", "unavailable"],
     "Indigo hint panel with copper rim, bevel 8 px (ELEV-2), top header medallion with hint star/keyhole icon, three small tier pills, clear body, soft shadow.",
     "slate #223247, copper #C97B4A, cream #F3EAD8, jade #4F9D9A, ink #141B24", "Vertical panel 560x600 px with ornate 48 px border; header strip top, body clear, two button areas bottom; no text baked.", "Cream body text on slate = 10.88:1; tier pills differ by count + icon; unavailable shows crossed hint + text; no text baked."),
    ("AST-UI-014", "Choice card frame", "9-slice sprite", "520x640 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "selected", "locked", "confirming"],
     "Tall indigo-and-cream card with ornate copper border, bevel 10 px (ELEV-3), top icon medallion recess, clear central illustration/text area, bottom selection ledge; selected adds gold border and check; locked adds lock ribbon and dim overlay.",
     "slate #223247, cream #F3EAD8, copper #C97B4A, gold #F2B65A, ink #141B24", "Vertical card 520x640 px, medallion top-centre, clear text area, bottom selection ledge; no text baked.", "Selected/locked/confirming differ by check/lock/stamp icons and text; focus double ring; cream text on slate = 10.88:1; no text baked."),
    ("AST-UI-015", "Level node medallion", "2D sprite", "192x192 px PNG", "center", ["locked", "available", "current", "completed", "resonant"],
     "Squash-perspective copper medallion with ring outer edge; locked shows closed lock, available shows sphere-and-rail icon, current shows glowing beacon, completed shows check, resonant shows check with rose-gold ring and tiny petals.",
     "copper #C97B4A, amber #F2B65A, rose #D95A6A, cream #F3EAD8, slate #121A27, ink #141B24", "Circular-squash medallion centered on transparent 192x192 canvas, 96 px display; states distinct by icon + ring pattern.", "Readable at 64 px; states differ by lock/check/beacon icons + ring pattern, not colour alone; no text/numbers baked."),
]
for (id, name, rep, size, pivot, variants, desc, pal, comp, acc) in UI_COMPONENTS:
    ASSETS.append(AST(id, name, "UI", f"{name} component states used across screens.", rep, "PNG with alpha" + (" (9-slice)" if "9-slice" in rep else ""), size, pivot, UI_IMPORT, variants,
                      ORIGINAL, "AST UI art", acc, "SCR-MENU-01, SCR-GAME-01, SCR-SETTINGS-01, SCR-ECHO-ARCHIVE-01, SCR-SOLVED-01, modals", desc, pal, comp, atlas="ATL_UI_01 (4096x4096, 8 px padding)"))

ICONS = [
    ("020", "Hint icon", "A small golden keyhole/star hint spark inside a copper ring with rounded edges."),
    ("021", "Undo icon", "A curved copper arrow turning back over a small gear, rounded and friendly."),
    ("022", "Reset icon", "A circular copper arrow around a tiny cradle-sphere mark, rounded."),
    ("023", "Pause icon", "Two rounded copper pause bars inside a soft jade ring."),
    ("024", "Settings icon", "A single rounded copper gear with keyhole centre."),
    ("025", "Echo Archive icon", "An open small book with a glowing golden Echo bell rising from its pages."),
    ("026", "Story Log icon", "A speech-scroll ribbon with a single celesta note and a small lantern."),
    ("027", "Close icon", "A rounded cream-and-copper cross inside a small dark indigo circle."),
    ("028", "Lock icon", "A rounded copper padlock with keyhole and soft highlight."),
    ("029", "Check icon", "A thick rounded green-and-cream check mark with a subtle copper outline."),
    ("030", "Light sphere icon", "A sky-blue circle with single ring and one band."),
    ("031", "Medium sphere icon", "An amber circle with double ring and two bands."),
    ("032", "Heavy sphere icon", "A plum circle with triple ring and three bands."),
    ("033", "Resonator icon", "A jade glass-jar shape with concentric rings and small amber swirl."),
    ("034", "Living weight icon", "A friendly simple creature/person silhouette in a scalloped coral badge."),
    ("035", "Optional Echo icon", "A small golden open circle with two orbiting petals and a tiny sparkle."),
    ("036", "Fragile warning icon", "A rounded amber triangle with an exclamation mark integrated as a gear tooth, plus small crack line."),
    ("037", "Resonant icon", "A rose-gold ring with a small check and three tiny petals; decorative not text."),
    ("038", "Pulse Lens icon", "A stylised eye/lens over three small suspended spheres with copper frame."),
    ("039", "Strike Post icon", "A small copper post with round beacon and direction arrow."),
    ("043", "Privacy shield icon", "A rounded jade shield with small copper keyhole and cream rim, friendly not imposing."),
    ("044", "Living Cradle icon", "Three balanced golden spheres inside a copper ring with an open center and tiny petals."),
]
for num, name, desc in ICONS:
    ASSETS.append(AST(f"AST-UI-{num}", name, "Icon", f"{name} used in HUD, menus and accessibility labels.", "ui", "PNG with alpha", "64x64 px", "center", UI_IMPORT,
                      ["base"], ORIGINAL, "AST icon art", "Readable at 32 px and 64 px; shape differs from every other icon; 4 px ink outline on 64 px canvas; no text; top-left highlight; transparent background.",
                      "SCR-GAME-01, SCR-MENU-01, SCR-SETTINGS-01, SCR-ECHO-ARCHIVE-01, SCR-SOLVED-01",
                      desc + " 2D illustrated icon with soft 3D-like depth, 4 px ink outline, warm top-left highlight and small contact shadow.",
                      PAL, "Centered icon with 6 px safe margin on 64x64 canvas, transparent background, single readable silhouette."))
ASSETS.append(AST("AST-UI-040", "Input prompt glyph sheet", "UI", "Keyboard and gamepad prompt glyphs used on HUD, tutorials and menus.", "ui", "PNG with alpha", "768x192 px", "center", UI_IMPORT,
                  ["sheet"], ORIGINAL, "AST prompt glyphs", "Grid of 21 glyphs in 24 cells (8x3 of 96x64 px), each readable at 28 px inside 56 px keycap; allowed glyphs only A, D, E, R, F, T, H, Z, X, S, I, 1, 2, 3, Tab, Esc, Space, Enter and gamepad A, B, X, Y, LB, RB, Start, View with one D-pad glyph; no other text; glyphs are symbols, not localized prose.",
                  "Tutorials, HUD prompts, Settings controls, SCR-STORY-01",
                  "A clean sheet of rounded copper-and-cream keycap glyphs and small gamepad button symbols: keyboard A, D, E, R, F, T, H, Z, X, S, I, 1, 2, 3, Tab, Esc, Space, Enter and gamepad A, B, X, Y, LB, RB, Start, View with one D-pad cross; remaining cells empty transparent.",
                  PAL, "8 columns x 3 rows of 96x64 px cells on 768x192 px sheet, each glyph centered with 8 px margin; allowed key letters/numbers and ABXY/LB/RB/D-pad/Start/View symbols only; no other text.", atlas="ATL_UI_01"))
ASSETS.append(AST("AST-UI-041", "Tutorial hand pointer", "UI", "Tutorial pointing hand/animated arrow prompt.", "ui", "PNG with alpha", "192x192 px", "top-left", UI_IMPORT,
                  ["idle", "tap", "drag"], ORIGINAL, "AST tutorial art", "Stylised copper-and-cream hand/arrow distinct from mouse cursor; idle/tap/drag states differ by finger/arrow pose; readable at 64 px; transparent background; no text.",
                  "SCR-GAME-01 tutorial overlays, LVL-01-01..LVL-02-04",
                  "A friendly stylised cream glove with a copper cuff and small amber arrow tip, rounded shapes and soft shadow; tap/drag pose variants.",
                  "cream #F3EAD8, copper #C97B4A, amber #F2B65A, ink #141B24", "Hand and arrow centered on 192x192 transparent canvas, pointing up-left toward target; 24 px clear margin."))
ASSETS.append(AST("AST-UI-042", "Tutorial highlight ring", "UI", "Tutorial target highlight ring and wrong-input cross nudge.", "ui", "PNG with alpha", "192x192 px", "center", UI_IMPORT,
                  ["ring", "cross"], ORIGINAL, "AST tutorial art", "Ring uses double outline + dashed amber band, not colour alone; cross variant has small rounded badge; readable over any background; no text.",
                  "SCR-GAME-01 tutorial overlays, SCR-HINT-01",
                  "A double outlined circular ring with a dashed amber band and small corner ticks; cross variant adds a small cream badge with a rounded cross.",
                  "gold #F2B65A, cream #F3EAD8, deep #121A27, ink #141B24", "Circular ring centered with 128 px diameter on 192x192 transparent canvas; cross badge at lower-right."))
ASSETS.append(AST("AST-UI-045", "Direction arrow marker", "UI", "Strike Post lane arrow marker left/right and valid/invalid state.", "ui", "PNG with alpha", "128x128 px", "center", UI_IMPORT,
                  ["left", "right", "valid", "invalid"], ORIGINAL, "AST marker art", "Arrow direction clear without colour; valid adds check badge, invalid adds cross badge; 4 px ink outline; transparent background.",
                  "SCR-GAME-01, ANM-GP-012-post-idle",
                  "A small copper arrow plate with rounded arrowhead, pointing left or right; valid check and invalid cross variants.",
                  "copper #C97B4A, amber #F2B65A, green #6FCB8F, rust #D46A5E, cream #F3EAD8, ink #141B24", "Arrow centered on 128x128 transparent canvas, 12 px margin."))
ASSETS.append(AST("AST-UI-046", "Focus reticle and cursor", "UI", "Gamepad/keyboard focus reticle and mouse cursor ring.", "ui", "PNG with alpha", "128x128 px", "top-left", UI_IMPORT,
                  ["default", "valid", "invalid"], ORIGINAL, "AST reticle art", "Pointer tip at top-left pivot; reticle ring 64 px; valid adds small check, invalid adds small cross; high contrast over world; no text.",
                  "SCR-GAME-01",
                  "A slim cream-and-copper focus reticle ring with four outward ticks and small pointer tip at upper-left; valid/invalid badge variants.",
                  "cream #F3EAD8, copper #C97B4A, green #6FCB8F, rust #D46A5E, ink #141B24", "Reticle ring centered, pointer tip at top-left 8 px margin on 128x128 transparent canvas."))

ECHO_DATA = [
    ("AST-ECHO-001", "Echo 1 — The Quiet Bench", "LVL-01-06 optional Echo", "A quiet workshop bench bathed in a single warm amber lamp, a tiny brass sphere resting on a folded cloth, dust hanging in still air.", "amber #F2B65A, copper #C97B4A, cream #F3EAD8, indigo #223247"),
    ("AST-ECHO-002", "Echo 2 — The Slow Shell", "LVL-02-02 optional Echo", "A green leaf tucked beneath a mossy brass turtle shell, a single drop of dew catching pale morning light, small teal flower nearby.", "moss #6B9B7A, jade #4F9D9A, cream #F3EAD8, copper #C97B4A"),
    ("AST-ECHO-003", "Echo 3 — The Hushed Orchard", "LVL-02-05 optional Echo", "A frozen wind-chime in a mossy orchard, one brass bell glowing softly at its heart, pale petals suspended mid-air.", "moss #6B9B7A, amber #F2B65A, cream #F3EAD8, copper #C97B4A"),
    ("AST-ECHO-004", "Echo 4 — The Sifting Shaft", "LVL-03-03 optional Echo", "A brass bead caught mid-fall in a shaft of pale light, leaving a thin dotted trajectory behind it, gears softly lit along the walls.", "indigo #223247, copper #C97B4A, amber #F2B65A, cream #F3EAD8"),
    ("AST-ECHO-005", "Echo 5 — The Echo Chamber", "LVL-03-04 optional Echo", "Two jade resonator jars facing each other, their amber rings forming a single figure-eight of light, tiny dust motes floating between them.", "jade #4F9D9A, amber #F2B65A, indigo #223247, cream #F3EAD8"),
    ("AST-ECHO-006", "Echo 6 — The Quiet Between", "LVL-03-05 optional Echo", "A quiet side gallery in the Long Ring, a single bell hanging still with a soft gold halo, a bench and a folded cream scarf beneath.", "indigo #223247, gold #F2B65A, cream #F3EAD8, copper #C97B4A"),
    ("AST-ECHO-007", "Echo 7 — The Endless Reaction", "LVL-03-06 optional Echo", "A memory vignette of a long row of brass spheres in a grand hall, one small glowing pulse gently curling back instead of crashing onward.", "indigo #223247, copper #C97B4A, amber #F2B65A, rose #D95A6A"),
    ("AST-ECHO-008", "Echo 8 — The Open Gate", "LVL-04-01 optional Echo", "A double-sided copper gate open both ways on a floating platform, two paths merging into one sunlit bridge, pale dawn clouds below.", "copper #C97B4A, amber #F2B65A, cream #F3EAD8, rose #E6A27C"),
    ("AST-ECHO-009", "Echo 9 — The Double Cradle", "LVL-04-02 optional Echo", "A tiny glass wing and a captured three-note bell motif hovering between two linked copper resonators, warm light in both jars.", "jade #4F9D9A, amber #F2B65A, copper #C97B4A, cream #F3EAD8"),
    ("AST-ECHO-010", "Echo 10 — The Lifting Choir", "LVL-04-03 optional Echo", "A brass bird, a mossy turtle and a stone giant standing in a gentle row, three small amber pulses rising from them into one shared ring.", "moss #6B9B7A, stone #6C7C84, amber #F2B65A, copper #C97B4A"),
    ("AST-ECHO-011", "Echo 11 — The Still Orchard", "LVL-04-04 optional Echo", "A petal suspended mid-fall above a mossy stone bench on a cloud-top terrace, dawn rose and gold sky reflected in a dew drop.", "rose #E6A27C, jade #4F9D9A, cream #F3EAD8, gold #F2B65A"),
    ("AST-ECHO-012", "Echo 12 — The Cartographer's Cadence", "LVL-04-05 optional Echo", "An observatory map table seen from above, four floating regions linked by a golden pulse thread, twelve tiny glowing Echo markers, a brass compass resting at the corner.", "indigo #223247, gold #F2B65A, copper #C97B4A, cream #F3EAD8"),
]
for id, name, purpose, desc, pal in ECHO_DATA:
    ASSETS.append(AST(id, name, "Echo Archive", purpose, "background", "PNG", "480x270 px", "center", UI_IMPORT,
                      ["master"], ORIGINAL, "AST Echo vignette", "Readable at 240x135; warm Echo vignette with no readable text; calm and age-appropriate; top-left light; 4 px ink outline on main objects; fits 16:9 card.",
                      "SCR-ECHO-ARCHIVE-01", desc, pal, "16:9 illustrative vignette, single focal moment, soft edges and warm rim light; no text."))

FONTS = [
    ("AST-FONT-001", "Space Grotesk", "Display sans for titles, headings, numbers", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF weights 500/700; Latin Extended coverage", "Titles, headings, numbers, logo typesetting source", "Source only - no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "Body sans for UI, story and captions", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF regular 400 and bold 700; Latin Extended and punctuation", "Body, captions, buttons, numbers, subtitles", "Source only - no prompt"),
]

STORE = []
def ST(id, name, spec, purpose, desc, pal, comp, acc, negative="No text baked in; text/captions are composited from final store copy. No fake gameplay, no extra characters, no watermark."):
    return {"id": id, "name": name, "category": "Store", "spec": spec, "purpose": purpose, "desc": desc, "palette": pal, "composition": comp, "acceptance": acc, "negative": negative, "used_in": "Store/launch assets (release-legal.md §3)"}

STORE += [
    ST("STORE-001", "Header capsule 920x430", "920x430 px PNG, sRGB, no alpha, 16-bit source", "Primary store header image", "A wide hero composition: tiny Nomi standing on a copper catwalk before a glowing amber sphere, suspended spheres and pulse ribbons arcing across a dawn workshop hall, floating clockwork regions in the distance.", BRAND_PAL + ", dawn rose #E6A27C", "Side-view wide composition, Nomi slightly left of centre, spheres arcing right, title lockup area top-left 38% clear; logo added separately from AST-LOGO-001.", "Readable at 460x215; gameplay elements truthful (spheres, Nomi, workshop, floating world); logo safe area; no text baked in."),
    ST("STORE-002", "Small capsule 462x174", "462x174 px PNG, sRGB", "Small store capsule/thumbnail", "Tight emblem-like crop of a copper three-sphere cradle with one amber-glowing sphere and tiny Nomi silhouette against indigo and copper gradients.", BRAND_PAL, "Centered cradle emblem, subjects large and simple, no tiny details; readable at 231x87.", "Readable at 231x87 and 462x174; unique silhouette; no text baked in."),
    ST("STORE-003", "Main capsule 1232x706", "1232x706 px PNG, sRGB", "Store main capsule", "Cinematic key art: Nomi on a copper rail looking toward a waking mechanical world, giant suspended spheres and golden pulse ribbons linking four floating regions, Vesper small with tuning-fork staff in mid-ground, dawn clouds below; space top-left for logo.", BRAND_PAL + ", dawn rose #E6A27C, sky #8EC5FF", "Wide cinematic, strong diagonal rail from lower-left to upper-right, warm pulse ribbons linking regions, logo area top-left; no text.", "Readable at 616x353; matches game palette and 2.5D look; no misleading genre elements (no combat); no text baked in."),
    ST("STORE-004", "Library capsule 600x900", "600x900 px PNG, sRGB", "Vertical store library capsule", "Vertical portrait key art: Nomi standing on a suspended copper sphere, holding a small pulse ribbon, giant cradle rings above, floating regions below, dawn sky.", BRAND_PAL + ", dawn rose #E6A27C", "Vertical 2:3 composition, Nomi mid-frame, cradle rings framing top, logo space bottom or top; no text baked in.", "Readable at 300x450; focal character and cradle clear; no text baked in."),
    ST("STORE-005", "Library hero 3840x1240", "3840x1240 px PNG, sRGB", "Store library hero banner", "Ultra-wide dawn panorama of Resonance: four regions from left to right (Quiet Workshop, Mossbell Reach, Long Ring, First Cradle), linked by golden pulse ribbons and suspended spheres, Nomi and Tik tiny in foreground at centre-right, clouds below.", BRAND_PAL + ", dawn rose #E6A27C, grey-green #4C6B6A, indigo #223247", "Ultra-wide 3840x1240, central focal cluster within safe crop 16:9, region vignettes readable at edges, no logo baked in.", "Smooth at 1920x620 crop; all four regions recognizable; no text baked in."),
    ST("STORE-006", "Screenshot 1 — The first strike", "Background plate 1920x1080 px PNG (composite with real gameplay UI captures)", "Store screenshot 1", "Representative gameplay plate of The Quiet Workshop: Nomi at a Strike Post by a light sphere, one pulse ribbon heading to a gate, clean HUD space for real Power Ring/pulse overlay.", BRAND_PAL, "1600x900 safe gameplay frame inside 1920x1080 for final UI composite; post/sphere/gate readable; no invented UI baked in.", "Composite must use actual in-engine gameplay capture/UI; plate only supplies world art; caption added from store copy; no text baked in plate."),
    ST("STORE-007", "Screenshot 2 — Heavy thoughts", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 2", "Heavy plum-brass sphere swinging at a Strike Post toward a gate marked threshold 6, amber pulse ribbon, clean overlay space for predicted pulse UI.", "plum #B56B8A, copper #C97B4A, amber #F2B65A, indigo #223247", "Heavy sphere centre-left, pulse ribbon to gate right, clear lower-left for Power Ring overlay; no baked text.", "Shows mass/power mechanic honestly; composite with real UI and caption; no text baked in plate."),
    ST("STORE-008", "Screenshot 3 — Tik wakes", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 3", "Mossbell Reach scene: Tik the clockwork bird flaring glass wings on a mossy perch while a jade resonator glows and a frozen garden begins to bloom; clean UI overlay space.", "moss #6B9B7A, jade #4F9D9A, copper #C97B4A, amber #F2B65A, cream #F3EAD8", "Tik and resonator right-centre, garden behind, clear left for node inspector overlay; no text.", "Shows living mechanism and resonance honestly; composite with real UI and caption; no text baked in plate."),
    ST("STORE-009", "Screenshot 4 — The First Cradle", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 4", "Chapter 4 vista: colossal original cradle above a rose-gold cloud sea, giant first sphere held by clamps, four region silhouettes gathering, Nomi and the Warden small at rail, map table glowing with twelve Echoes.", "gold #F2B65A, rose #E6A27C, cream #F3EAD8, indigo #223247", "Wide vista, cradle upper-centre, characters lower-left third, open sky right for caption overlay; no text.", "Awe and scale; details match chapter art; composite caption only; no text baked in plate."),
    ST("STORE-010", "Screenshot 5 — Choose what the Cradle does", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 5", "Dawn Cradle chamber plate for the final choice: three empty ornate card spaces floating above a copper table, golden rings and ivory pulse threads behind, Nomi and Vesper silhouettes at left and right edges, no text; real choice cards composited on top.", "gold #F2B65A, rose #E6A27C, slate #223247, cream #F3EAD8", "Three evenly spaced card recesses across centre, clear bottom for UI stats, characters at edges; no text.", "Shows three dignified choices with no 'best' indication; composite with real choice cards/copy from build; no text baked in plate."),
    ST("STORE-011", "Preview video storyboard sheet", "1920x1080 px PNG, 6 panels (3x2 grid, each 640x360)", "15-30 second store trailer storyboard", "Six panels: (1) frozen workshop/Nomi's core lights, (2) first strike sends pulse ribbon to a gate, (3) heavy sphere and fragile-seal care, (4) Tik wakes and garden blooms, (5) giant/heart chain restores region, (6) First Cradle dawn with three choice cards.", BRAND_PAL + ", coral #F0A58F, dawn rose #E6A27C", "3x2 grid of 640x360 panels on 1920x1080, 12 px cream gutters, no text; each reads as one clear beat.", "All six panels match gameplay truth; no fake combat/action; no text baked in panels; trailer captions/timing in release-legal.md."),
    ST("STORE-012", "Preview video thumbnail", "1280x720 px PNG, sRGB", "Trailer thumbnail", "Iconic frame: Nomi at a Strike Post striking a glowing amber sphere as a pulse ribbon arcs across a dark workshop hall, suspended spheres beginning to swing behind, clear left third for title lockup.", BRAND_PAL + ", gold #F2B65A", "16:9 frame, Nomi and sphere right-of-centre, pulse ribbon diagonal, clear left third for logo; no text baked in.", "Readable at 320x180; core action visible (Nomi + sphere + pulse ribbon); no text baked in; matches palette."),
]

if __name__ == "__main__":
    print(len(ASSETS), "AST assets;", len(STORE), "store assets;", len(FONTS), "fonts")
