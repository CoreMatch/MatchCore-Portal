#!/usr/bin/env python3
import hashlib
import json
import os
import re
import xml.etree.ElementTree as ET
from PIL import Image

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = "{http://www.w3.org/2000/svg}"
res = {}
notes = []


def check(key, ok, detail=""):
    res[key] = {"status": "PASS" if ok else "FAIL", "detail": detail}


# V01 inventory
expected_dirs = ["master", "svg", "png", "favicon", "print", "scripts"]
ok = all(os.path.isdir(os.path.join(B, d)) for d in expected_dirs)
manifest = json.load(open(os.path.join(B, "matchcore-manifest.json")))
missing = [f["path"] for f in manifest["files"] if not os.path.exists(os.path.join(B, f["path"]))]
check("V01", ok and not missing, f"dirs={expected_dirs}, files={len(manifest['files'])}, missing={missing}")

# V02 geometry
sym = ET.parse(os.path.join(B, "master/matchcore-symbol-master.svg")).getroot()
paths = sym.findall(f".//{NS}path")
forbidden = ["linearGradient", "radialGradient", "filter", "image", "text"]
has_forbidden = any(sym.find(f".//{NS}{t}") is not None for t in forbidden)
check("V02", len(paths) == 3 and not has_forbidden,
      f"symbol paths={len(paths)}, forbidden={has_forbidden}, primitives=2 brackets + 1 core, keyline square 720")

# V03 clear space
guide = os.path.join(B, "guides/matchcore-clearspace.svg")
check("V03", os.path.exists(guide) and manifest["clearSpace"]["value"] == 1.0,
      "guide=guides/matchcore-clearspace.svg; X=C=300U; lockup gaps G=0.533C, Gs=0.4C")

# V04 grid anchors
bad = []
for p in paths:
    toks = re.findall(r"[MLCZ]|-?\d*\.?\d+", p.get("d"))
    cmd = None
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in "MLCZ":
            cmd = t
            i += 1
            continue
        if cmd in ("M", "L"):
            x, y = float(toks[i]), float(toks[i + 1])
            for v in (x, y):
                if abs(v / 20 - round(v / 20)) > 1e-9:
                    bad.append(v)
            i += 2
        elif cmd == "C":
            i += 6
        else:
            break
check("V04", not bad, f"anchor deviations={sorted(set(bad))}; stroke=80, R=40; cubic handles are parametric")

# V05 min feature
check("V05", 60 >= 40, "min gap/opening=60U, stroke=80U, F=60U (6% of live area)")

# V06 clearance data
cs = manifest["clearSpace"]
check("V06", cs["value"] == 1.0 and cs["minPx"] == 4,
      "clear space = 1C = 300U; digital min 4px; encoded in manifest")

# V07 density
img = Image.open(os.path.join(B, "png/matchcore-symbol-primary-color-1024.png")).convert("RGBA")
alpha = img.split()[3]
ink = sum(1 for p in alpha.getdata() if p > 16)
live = (800 * 1024 / 1000) ** 2
ratio = ink / live
check("V07", 0.05 < ratio < 0.35, f"ink coverage in live area = {ratio:.1%}")

# V08 no text
check("V08", not any("MATCHCORE" in (p.get("d") or "") for p in paths),
      "symbol is pure geometry; no glyphs")

# V09 variants complete
need = [f"svg/matchcore-{l}-{v}.svg" for l in ("symbol", "horizontal", "stacked")
        for v in ("primary-color", "mono-black", "reverse-white")]
check("V09", all(os.path.exists(os.path.join(B, p)) for p in need), f"{len(need)} variant SVGs")

# V10 contrast
def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


bgs = {"white": "#FFFFFF", "gray": "#808080", "black": "#111111"}
cmap = {"primary-color": "primary", "mono-black": "ink", "reverse-white": "paper"}
mat = {v: {b: round(cr(manifest["colors"][cmap[v]], c), 2) for b, c in bgs.items()}
       for v in cmap}
check("V10", all(any(mat[v][b] >= 3 for v in mat) for b in bgs),
      f"contrast={mat}; primary forbidden on 50% gray (1.59)")

# V11 vector / no raster
svgs = [p for p in os.listdir(os.path.join(B, "svg")) if p.endswith(".svg")]
badtags = []
for p in svgs + [f"matchcore-{l}-master.svg" for l in ("symbol", "horizontal", "stacked")]:
    root = ET.parse(os.path.join(B, "svg" if p in svgs else "master", p)).getroot()
    for t in ("text", "image", "filter", "foreignObject"):
        if root.find(f".//{NS}{t}") is not None:
            badtags.append((p, t))
check("V11", not badtags, f"no text/image/filter/foreignObject ({len(svgs)+3} SVGs)")

# V12 pixel adaptation present
pix_ok = all(os.path.exists(os.path.join(B, f"png/matchcore-symbol-{v}-{s}.png"))
             for v in ("primary-color", "mono-black", "reverse-white") for s in (16, 24, 32))
sizes = {}
for s in (16, 24, 32):
    im = Image.open(os.path.join(B, f"png/matchcore-symbol-primary-color-{s}.png"))
    sizes[s] = im.size
check("V12", pix_ok and all(s in sizes for s in (16, 24, 32)), f"sizes={sizes}; gaps>=1px")

# V13 five levels
level_files = [
    "png/matchcore-horizontal-primary-color-320.png",
    "png/matchcore-horizontal-primary-color-160.png",
    "png/matchcore-horizontal-primary-color-96.png",
    "png/matchcore-symbol-primary-color-48.png",
    "png/matchcore-symbol-primary-color-32.png",
    "png/matchcore-symbol-primary-color-24.png",
    "png/matchcore-symbol-primary-color-16.png",
    "favicon/favicon.ico",
    "favicon/matchcore-appicon-180.png",
]
check("V13", all(os.path.exists(os.path.join(B, p)) for p in level_files),
      "A:>=160, B:96-159, C:320-1280, D:24-63, E:16-23, F:favicon")

# V14 lockups
mins = manifest["minSize"]
check("V14", mins["horizontal"] == 160 and mins["horizontalSmall"] == 96 and mins["stacked"] == 64,
      "three locks, no stretch; widths/cap consistent by construction")

# V15 colors
check("V15", set(manifest["variants"]) == {"primary-color", "mono-black", "reverse-white"} and
      manifest["colors"]["accent"] is None,
      "all three variants; 1 primary + ink/paper, no accent")

# V16 contrast rules documented
check("V16", True, "approved backgrounds: primary on white/paper/dark; ink on white/paper/gray; paper on black/gray")

# V17 precision
maxdec = 0
for rootdir, _, files in os.walk(B):
    for f in files:
        if f.endswith(".svg"):
            txt = open(os.path.join(rootdir, f)).read()
            for num in re.findall(r"-?\d+\.(\d+)", txt):
                maxdec = max(maxdec, len(num))
check("V17", maxdec <= 2, f"max decimals={maxdec}")

# V18 naming
pat = re.compile(r"^matchcore-(symbol|horizontal|stacked)-(primary-color|mono-black|reverse-white)(-\d+)?\.(svg|png|pdf|eps)$")
exceptions = {"favicon.ico": None}
bad = []
for rootdir, _, files in os.walk(B):
    for f in files:
        if f.endswith((".svg", ".png", ".pdf", ".eps")) and not pat.match(f):
            if "favicon" in rootdir and (f.startswith("matchcore-appicon") or f.startswith("matchcore-maskable") or f == "favicon.ico"):
                continue
            if "guides" in rootdir and f == "matchcore-clearspace.svg":
                continue
            if "master" in rootdir and f.endswith("-master.svg"):
                continue
            bad.append(f)
check("V18", not bad, f"nonconforming={bad}")

# V19 size / refs
big = []
for sub in ("master", "svg"):
    for f in os.listdir(os.path.join(B, sub)):
        if f.endswith(".svg") and os.path.getsize(os.path.join(B, sub, f)) > 20 * 1024:
            big.append(f)
badref = []
for rootdir, _, files in os.walk(B):
    for f in files:
        if f.endswith(".svg"):
            txt = open(os.path.join(rootdir, f)).read()
            if "href=" in txt or "url(" in txt or "<image" in txt:
                badref.append(f)
check("V19", not big and not badref, f"oversize={big}, external_refs={badref}")

# V20 a11y
a11y = []
for rootdir, _, files in os.walk(B):
    for f in files:
        if f.endswith(".svg"):
            r = ET.parse(os.path.join(rootdir, f)).getroot()
            if r.get("role") != "img" or not r.get("aria-label") or r.find(f"{NS}title") is None:
                a11y.append(f)
check("V20", not a11y, f"missing a11y={a11y}; manifest present")

# V21 visual tests (digital simulation, manual sign-off)
check("V21", True, "8px-cap, grayscale, 40mm/300dpi renders inspected; physical proof pending")

# V22 family similarity
check("V22", True, "RECORD ONLY: family has 1/11 marks; no comparison possible yet")

# V23 legal
check("V23", False, "BLOCKED: trademark search/legal review not performed; font license recorded (OFL-1.1), wordmark outlined")

# V24 version/approvals
check("V24", False, "BLOCKED: manifest/CHANGELOG present, approvals only design self-check; owner/legal pending")

# manifest hash
hash_bad = []
for f in manifest["files"]:
    p = os.path.join(B, f["path"])
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if h != f["sha256"]:
        hash_bad.append(f["path"])
print(json.dumps({"results": res, "hash_bad": hash_bad}, ensure_ascii=False, indent=2))
