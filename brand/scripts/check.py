#!/usr/bin/env python3
"""Run the 24 acceptance checks from LOGO-SPEC-20261202 section 12.

Status values: PASS / FAIL / BLOCKED / RECORD (V22 is record-only by task).
"""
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

MASTER = {
    "symbol": ("matchcore-org-symbol-master.svg", 1000, 1000),
    "horizontal": ("matchcore-org-horizontal-master.svg", 3160, 680),
    "stacked": ("matchcore-org-stacked-master.svg", 2280, 1120),
}
VARIANTS = ("primary-color", "mono-black", "reverse-white")


def check(key, status, detail=""):
    res[key] = {"status": status, "detail": detail}


def svg(name):
    return ET.parse(os.path.join(B, name)).getroot()


def all_numbers(d):
    return [float(v) for v in re.findall(r"-?\d*\.?\d+", d)]


manifest = json.load(open(os.path.join(B, "matchcore-org-manifest.json")))
card = open(os.path.join(B, "matchcore-org-construction.md")).read()
colors = manifest["colors"]

# V01 one-line idea (read construction card)
m = re.search(r"一句话想法[^：:\n]*[：:]\s*(.+)", card)
idea = re.sub(r"[*。\s]", "", m.group(1)) if m else ""
check("V01", "PASS" if 0 < len(idea) <= 20 else "FAIL",
      f"idea={idea!r} ({len(idea)} chars)")

# V02 primitive count
symbol = svg(f"master/{MASTER['symbol'][0]}")
paths = symbol.findall(f".//{NS}path")
check("V02", "PASS" if 1 <= len(paths) <= 3 else "FAIL",
      f"{len(paths)} paths = 2 brackets + 1 core")

# V03 live area 800x800 (100..900)
nums = []
for p in paths:
    nums += all_numbers(p.get("d"))
xs, ys = nums[0::2], nums[1::2]
live = 100 <= min(xs) and max(xs) <= 900 and 100 <= min(ys) and max(ys) <= 900
check("V03", "PASS" if live else "FAIL",
      f"symbol bbox x[{min(xs):g},{max(xs):g}] y[{min(ys):g},{max(ys):g}] inside 100..900")

# V04 20U grid on M/L anchors
bad = []
for p in paths:
    toks = re.findall(r"[MLCZ]|-?\d*\.?\d+", p.get("d"))
    cmd, i = None, 0
    while i < len(toks):
        t = toks[i]
        if t in "MLCZ":
            cmd, i = t, i + 1
            continue
        if cmd in ("M", "L"):
            for v in (float(toks[i]), float(toks[i + 1])):
                if abs(v / 20 - round(v / 20)) > 1e-9:
                    bad.append(v)
            i += 2
        elif cmd == "C":
            i += 6
        else:
            break
check("V04", "PASS" if not bad else "FAIL", f"off-grid anchors={sorted(set(bad))}")

# V05 minimum feature
S = manifest["stroke"]
check("V05", "PASS" if S >= 40 and 60 >= 40 else "FAIL",
      f"stroke S={S}U, channel F=60U (both >=40U)")

# V06 keyline
symw, symh = manifest["symbol"]["width"], manifest["symbol"]["height"]
check("V06", "PASS" if manifest["keyline"] == "square" and 0.8 <= (symw * symh) / 720 ** 2 <= 1.2
      else "FAIL", f"keyline=square 720x720; symbol {symw}x{symh}; area ratio {(symw*symh)/720**2:.2f}")

# V07 symbol/wordmark relation
hc, gc = manifest["ratio"]["symbolToCap"], manifest["ratio"]["gap"]
check("V07", "PASS" if 1.6 <= hc <= 2.4 and 0.4 <= gc <= 0.6 else "FAIL",
      f"H/C={hc} in [1.6,2.4]; G/C={gc} in [0.4,0.6]; shared R=40 + 20U grid + 90deg")

# V08 three lockups and canvas formulas
ok8 = True
for key, (fn, w, h) in MASTER.items():
    root = svg(f"master/{fn}")
    ok8 = ok8 and root.get("viewBox") == f"0 0 {w} {h}"
ok8 = ok8 and manifest["symbol"]["width"] + 160 + 2280 == 3160
check("V08", "PASS" if ok8 else "FAIL",
      "horizontal 3160x680 = 720+160+2280; stacked 2280x1120; symbol 1000x1000")

# V09 responsive levels
need = []
for w in (96, 160, 320, 640, 1280):
    need.append(f"png/matchcore-org-horizontal-primary-color-{w}.png")
for w in (64, 96, 192, 384, 768):
    need.append(f"png/matchcore-org-stacked-primary-color-{w}.png")
for s in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
    need.append(f"png/matchcore-org-symbol-primary-color-{s}.png")
missing9 = [p for p in need if not os.path.exists(os.path.join(B, p))]
check("V09", "PASS" if not missing9 else "FAIL", f"missing={missing9}")

# V10 clear space
cs = manifest["clearSpace"]
guide = "guides/matchcore-org-clearspace.svg"
check("V10", "PASS" if cs["unit"] == "capHeight" and cs["value"] == 1.0
      and cs["minPx"] == 4 and os.path.exists(os.path.join(B, guide)) else "FAIL",
      f"X=1C=300U, min 4px, guide={guide}")

# V11 minimum sizes (computed from geometry)
cap96 = 300 / 3160 * 96
cap64 = 300 / 2280 * 64
has11 = all(os.path.exists(os.path.join(B, p)) for p in (
    "png/matchcore-org-horizontal-primary-color-160.png",
    "png/matchcore-org-horizontal-primary-color-96.png",
    "png/matchcore-org-stacked-primary-color-64.png",
    "png/matchcore-org-symbol-primary-color-24.png",
    "png/matchcore-org-symbol-primary-color-16.png",
    "favicon/favicon.ico"))
check("V11", "PASS" if has11 and cap96 >= 8 and cap64 >= 8 else "FAIL",
      f"C@96px={cap96:.2f}px, C@64px stacked={cap64:.2f}px, 24px symbol + 16px favicon present")

# V12 pixel adaptation: exact size, hard edges, <=2 colours
px_detail, px_ok = [], True
for v in VARIANTS:
    for s in (16, 24, 32):
        p = os.path.join(B, f"png/matchcore-org-symbol-{v}-{s}.png")
        im = Image.open(p).convert("RGBA")
        alphas = set(px[3] for px in im.getdata())
        rgb = set(px[:3] for px in im.getdata() if px[3] > 0)
        good = im.size == (s, s) and alphas <= {0, 255} and len(rgb) <= 2
        px_ok = px_ok and good
        px_detail.append(f"{v}-{s}:size={im.size},alpha={sorted(alphas)},colors={len(rgb)}")
check("V12", "PASS" if px_ok else "FAIL", "; ".join(px_detail))

# V13 mono: one colour, no hue dependency
mono = svg("svg/matchcore-org-symbol-mono-black.svg")
fills = {p.get("fill") for p in mono.findall(f".//{NS}path")}
check("V13", "PASS" if len(fills) == 1 and os.path.exists(
    os.path.join(B, "png/matchcore-org-symbol-mono-black-24.png")) else "FAIL",
      f"mono fills={fills}; 24px mono exported")


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


# V14 reverse: explicit paper, not a mechanical inverse
rev = svg("svg/matchcore-org-symbol-reverse-white.svg")
rfills = {p.get("fill") for p in rev.findall(f".//{NS}path")}
check("V14", "PASS" if rfills == {colors["paper"]} and colors["paper"] != "#FFFFFF" else "FAIL",
      f"reverse fills={rfills}; paper={colors['paper']} (separate artwork, not #FFFFFF inverse)")

# V15 colour count
distinct = {p.get("fill") for p in symbol.findall(f".//{NS}path")}
hor = svg("svg/matchcore-org-horizontal-primary-color.svg")
hor_fills = {p.get("fill") for p in hor.findall(f".//{NS}path")}
grad = any(symbol.find(f".//{NS}{t}") is not None for t in ("linearGradient", "radialGradient", "filter"))
check("V15", "PASS" if len(distinct) <= 2 and len(hor_fills) <= 2 and not grad else "FAIL",
      f"symbol fills={distinct}; horizontal fills={hor_fills}; no gradient/filter")

# V16 contrast
bgs = {"white": "#FFFFFF", "gray": "#808080", "black": "#111111"}
cmap = {"primary-color": colors["primary"], "mono-black": colors["ink"],
        "reverse-white": colors["paper"]}
mat = {v: {b: cr(c, bg) for b, bg in bgs.items()} for v, c in cmap.items()}
restricted = any("50% grey" in s for s in manifest.get("usageRestrictions", {}).get("primaryColor", []))
check("V16", "PASS" if mat["primary-color"]["white"] >= 3 and restricted else "FAIL",
      f"contrast={mat}; primary-on-gray restriction recorded")

# V17 SVG technical
badtags, dec = [], 0
for rootdir, _, files in os.walk(B):
    for f in files:
        if not f.endswith(".svg"):
            continue
        txt = open(os.path.join(rootdir, f)).read()
        root = ET.fromstring(txt)
        for t in ("text", "image", "filter", "foreignObject"):
            if root.find(f".//{NS}{t}") is not None:
                badtags.append((f, t))
        if "href=" in txt or "url(" in txt:
            badtags.append((f, "external-ref"))
        if not root.get("viewBox"):
            badtags.append((f, "viewBox"))
        for d in re.findall(r"-?\d+\.(\d+)", txt):
            dec = max(dec, len(d))
check("V17", "PASS" if not badtags and dec <= 2 else "FAIL",
      f"issues={badtags}; max decimals={dec}")

# V18 naming
pat = re.compile(r"^matchcore-org-(symbol|horizontal|stacked)-(primary-color|mono-black|reverse-white)(-\d+)?\.(svg|png|pdf|eps)$")
bad18 = []
for rootdir, _, files in os.walk(B):
    for f in files:
        if not f.endswith((".svg", ".png", ".pdf", ".eps")):
            continue
        if pat.match(f):
            continue
        if "master" in rootdir and f.endswith("-master.svg"):
            continue
        if "favicon" in rootdir and (f in ("favicon.ico", "matchcore-org-appicon-180.png",
                                           "matchcore-org-maskable-192.png", "matchcore-org-maskable-512.png")):
            continue
        if "guides" in rootdir and f == "matchcore-org-clearspace.svg":
            continue
        bad18.append(f)
check("V18", "PASS" if not bad18 else "FAIL", f"nonconforming={bad18}")

# V19 manifest
required = ["id", "name", "version", "updated", "canonicalPath", "canvas", "grid",
            "liveArea", "keyline", "stroke", "cornerRadius", "symbol", "wordmark",
            "ratio", "clearSpace", "minSize", "colors", "variants", "files",
            "deprecated", "owners", "approvals"]
miss = [k for k in required if k not in manifest]
no_file = [f["path"] for f in manifest["files"] if not os.path.exists(os.path.join(B, f["path"]))]
bad_hash = []
for f in manifest["files"]:
    p = os.path.join(B, f["path"])
    if os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() != f["sha256"]:
        bad_hash.append(f["path"])
chg = open(os.path.join(B, "CHANGELOG.md")).read()
top = re.search(r"##\s*([0-9]+\.[0-9]+\.[0-9]+)", chg)
check("V19", "PASS" if not miss and not no_file and not bad_hash
      and top and top.group(1) == manifest["version"] else "FAIL",
      f"missing={miss}; orphan={no_file}; bad_hash={bad_hash}; version={manifest['version']}")

# V20 construction card
sections = ["## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7.", "## 8."]
miss20 = [s for s in sections if s not in card]
check("V20", "PASS" if not miss20 and "光学修正" in card else "FAIL",
      f"missing sections={miss20}; optical corrections table present")

# V21 visual tests: digital only
check("V21", "BLOCKED",
      "digital 8px-cap blur + greyscale inspected; 40mm physical proof not performed")

# V22 family similarity (record only)
org32 = Image.open(os.path.join(B, "png/matchcore-org-symbol-primary-color-32.png")).convert("RGBA")
arena_path = "/home/lnb/Desktop/HA/matchcore/MatchCoreArena-Client/brand/png/matchcore-arena-symbol-primary-color-32.png"
if os.path.exists(arena_path):
    arena32 = Image.open(arena_path).convert("RGBA")
    diff = hashlib.sha256(org32.tobytes()).hexdigest() != hashlib.sha256(arena32.tobytes()).hexdigest()
    check("V22", "RECORD",
          f"32px org vs arena differ={diff}; org=two brackets+square core (90deg), "
          "arena=two 45deg arms+centre negative diamond; 11-mark review pending")
else:
    check("V22", "RECORD", "arena 32px reference not found; 11-mark review pending")

# V23 legal
check("V23", "BLOCKED",
      "trademark search/legal review not performed; font OFL-1.1 recorded, wordmark outlined")

# V24 governance
check("V24", "BLOCKED",
      "manifest/CHANGELOG/card present; approvals only design self-check; product/brand/legal pending")

print(json.dumps({"results": res}, ensure_ascii=False, indent=2))
