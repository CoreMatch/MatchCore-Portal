#!/usr/bin/env python3
"""Generate the MatchCore (org) logo asset set per LOGO-SPEC-20261202.

Requires: fontTools, ImageMagick (librsvg), Pillow.
Wordmark: Noto Sans Condensed Black (OFL-1.1) outlined, with a custom squared O.
"""
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import tempfile

from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

BRAND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.environ.get(
    "MATCHCORE_FONT",
    "/usr/share/fonts/google-noto/NotoSans-CondensedBlack.ttf",
)
FONT_NAME = "Noto Sans Condensed Black"
FONT_LICENSE = "SIL Open Font License 1.1"

CANVAS = 1000
GRID = 20
LIVE = 800
K = 0.5522847498

COLORS = {
    "primary": "#4F46E5",
    "ink": "#121826",
    "paper": "#F5F7FA",
}
VARIANTS = ["primary-color", "mono-black", "reverse-white"]

# ---------------------------------------------------------------- geometry

def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def rounded_path(verts, radii):
    """Rounded polygon, coordinates y-down, 90-degree corners."""
    n = len(verts)
    units = []
    for i in range(n):
        px, py = verts[(i - 1) % n]
        vx, vy = verts[i]
        nx, ny = verts[(i + 1) % n]
        up = (px - vx, py - vy)
        un = (nx - vx, ny - vy)
        lp = math.hypot(*up) or 1.0
        ln = math.hypot(*un) or 1.0
        units.append(((up[0] / lp, up[1] / lp), (un[0] / ln, un[1] / ln)))

    d = []
    for i in range(n):
        vx, vy = verts[i]
        r = radii[i]
        up, un = units[i]
        t_in = (vx + r * up[0], vy + r * up[1])
        d.append(("M" if i == 0 else "L") + f" {fmt(t_in[0])} {fmt(t_in[1])}")
        if r:
            t_out = (vx + r * un[0], vy + r * un[1])
            c1 = (t_in[0] - K * r * up[0], t_in[1] - K * r * up[1])
            c2 = (t_out[0] - K * r * un[0], t_out[1] - K * r * un[1])
            d.append("C {} {} {} {} {} {}".format(
                fmt(c1[0]), fmt(c1[1]), fmt(c2[0]), fmt(c2[1]),
                fmt(t_out[0]), fmt(t_out[1])))
    d.append("Z")
    return " ".join(d)


def bracket_path(mirror=False):
    verts = [(140, 160), (340, 160), (340, 240), (220, 240),
             (220, 760), (340, 760), (340, 840), (140, 840)]
    radii = [40, 40, 40, 0, 0, 40, 40, 40]
    if mirror:
        verts = [(1000 - x, y) for x, y in reversed(verts)]
        radii = list(reversed(radii))
    return rounded_path(verts, radii)


def core_path():
    return rounded_path(
        [(400, 400), (600, 400), (600, 600), (400, 600)],
        [40, 40, 40, 40])


SYMBOL_PATHS = [bracket_path(False), bracket_path(True), core_path()]
SYMBOL_W, SYMBOL_H = 720, 680

# --------------------------------------------------------------- wordmark

CAP = 300
GLYPH_TEXT = "MATCHCORE"
O_ADVANCE = 330
O_INK_X = 35
O_W, O_H, O_STROKE, O_R = 280, 300, 76, 40

_tt = TTFont(FONT)
_gs = _tt.getGlyphSet()
_cmap = _tt.getBestCmap()
_cap_units = _tt["OS/2"].sCapHeight
SCALE = CAP / _cap_units
_shaped = json.loads(subprocess.check_output(
    ["hb-shape", "--output-format=json", FONT, GLYPH_TEXT], text=True))

_text = GLYPH_TEXT
_bounds = []
_x = 0.0
for i, item in enumerate(_shaped):
    ch = _text[i]
    if ch == "O":
        bx0, bx1 = O_INK_X, O_INK_X + O_W
        adv = O_ADVANCE
    else:
        pen = BoundsPen(_gs)
        _gs[item["g"]].draw(pen)
        bounds = pen.bounds
        bx0, bx1 = bounds[0] * SCALE, bounds[2] * SCALE
        adv = item["ax"] * SCALE
    _bounds.append((_x, _x + bx0, _x + bx1, adv))
    _x += adv

INK_MIN_X = min(b[1] for b in _bounds)
INK_MAX_X = max(b[2] for b in _bounds)
WORD_INK_W = INK_MAX_X - INK_MIN_X
WORD_W = int(math.ceil(WORD_INK_W / GRID) * GRID)
WORD_LEAD = (WORD_W - WORD_INK_W) / 2

# vertical ink extents (overshoot included)
_ymin, _ymax = 0.0, 0.0
for i, item in enumerate(_shaped):
    if _text[i] == "O":
        continue
    pen = BoundsPen(_gs)
    _gs[item["g"]].draw(pen)
    _ymin = min(_ymin, pen.bounds[1] * SCALE)
    _ymax = max(_ymax, pen.bounds[3] * SCALE)
WORD_TOP = _ymax
WORD_BOTTOM = _ymin  # negative when the glyph overshoots the baseline


def normalize_path(d):
    """Convert SVG path data to absolute M/L/C/Z only."""
    toks = re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:[eE][-+]?\d+)?", d)
    i = 0
    cmd = None
    cx = cy = 0.0
    out = []

    def num():
        nonlocal i
        v = float(toks[i])
        i += 1
        return v

    while i < len(toks):
        t = toks[i]
        if re.match(r"[A-Za-z]", t):
            if t.islower():
                raise ValueError("relative path command: " + t)
            cmd = t
            i += 1
            if cmd == "Z":
                out.append("Z")
                continue
        if cmd == "M":
            x, y = num(), num()
            out.append(f"M {fmt(x)} {fmt(y)}")
            cx, cy = x, y
            cmd = "L"
        elif cmd == "L":
            x, y = num(), num()
            out.append(f"L {fmt(x)} {fmt(y)}")
            cx, cy = x, y
        elif cmd == "H":
            x = num()
            out.append(f"L {fmt(x)} {fmt(cy)}")
            cx = x
        elif cmd == "V":
            y = num()
            out.append(f"L {fmt(cx)} {fmt(y)}")
            cy = y
        elif cmd == "C":
            x1, y1 = num(), num()
            x2, y2 = num(), num()
            x, y = num(), num()
            out.append(f"C {fmt(x1)} {fmt(y1)} {fmt(x2)} {fmt(y2)} {fmt(x)} {fmt(y)}")
            cx, cy = x, y
        else:
            raise ValueError("unexpected path command: " + str(cmd))
    return " ".join(out)


def o_path(ox, baseline):
    outer = rounded_path([(0, 0), (O_W, 0), (O_W, O_H), (0, O_H)], [O_R] * 4)
    inner = f"M {fmt(O_STROKE)} {fmt(O_STROKE)} " \
            f"L {fmt(O_W - O_STROKE)} {fmt(O_STROKE)} " \
            f"L {fmt(O_W - O_STROKE)} {fmt(O_H - O_STROKE)} " \
            f"L {fmt(O_STROKE)} {fmt(O_H - O_STROKE)} Z"

    def offset(d):
        return re.sub(
            r"(-?\d+\.?\d*) (-?\d+\.?\d*)",
            lambda m: f"{fmt(float(m.group(1)) + ox + O_INK_X)} "
                      f"{fmt(baseline - O_H + float(m.group(2)))}",
            d)
    return offset(outer) + " " + offset(inner)


def wordmark_path(origin_x, baseline):
    """Return one evenodd path string, ink starting at origin_x."""
    shift = origin_x + WORD_LEAD - INK_MIN_X
    parts = []
    for i, item in enumerate(_shaped):
        ch = _text[i]
        if ch == "O":
            ox = _bounds[i][0] + shift
            parts.append(o_path(ox, baseline))
        else:
            pen = SVGPathPen(_gs)
            qpen = Qu2CuPen(pen, max_err=0.5, all_cubic=True)
            tpen = TransformPen(qpen, (SCALE, 0, 0, -SCALE,
                                       _bounds[i][0] + shift, baseline))
            _gs[item["g"]].draw(tpen)
            parts.append(normalize_path(pen.getCommands()))
    return normalize_path(" ".join(parts))


# lockup metrics
H_GAP = 160
GS_GAP = 120
H_TOTAL = SYMBOL_H
W_TOTAL = SYMBOL_W + H_GAP + WORD_W
STACK_W = WORD_W
STACK_H = int(math.ceil((SYMBOL_H + GS_GAP + CAP - WORD_BOTTOM) / GRID) * GRID)
H_BASELINE = H_TOTAL + WORD_BOTTOM
S_BASELINE = SYMBOL_H + GS_GAP + CAP
SYMBOL_X_STACK = (STACK_W - SYMBOL_W) // 2

# ---------------------------------------------------------------- svg out

def svg_doc(w, h, body, label="MatchCore"):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
        f'<title>{label}</title>{body}</svg>'
    )


def symbol_body(color, dx=0, dy=0):
    if dx == 0 and dy == 0:
        return "".join(f'<path d="{d}" fill="{color}"/>' for d in SYMBOL_PATHS)
    parts = []
    for d in SYMBOL_PATHS:
        moved = re.sub(
            r"(-?\d+\.?\d*) (-?\d+\.?\d*)",
            lambda m: f"{fmt(float(m.group(1)) + dx)} {fmt(float(m.group(2)) + dy)}",
            d)
        parts.append(f'<path d="{moved}" fill="{color}"/>')
    return "".join(parts)


def lockup_colors(variant):
    if variant == "primary-color":
        return COLORS["primary"], COLORS["ink"]
    if variant == "mono-black":
        return COLORS["ink"], COLORS["ink"]
    return COLORS["paper"], COLORS["paper"]


def make_svgs():
    out = {}
    out["master/matchcore-org-symbol-master.svg"] = svg_doc(
        CANVAS, CANVAS, symbol_body(COLORS["primary"]))
    out["master/matchcore-org-horizontal-master.svg"] = svg_doc(
        W_TOTAL, H_TOTAL,
        symbol_body(COLORS["primary"]) +
        f'<path fill-rule="evenodd" d="{wordmark_path(SYMBOL_W + H_GAP, H_BASELINE)}" fill="{COLORS["ink"]}"/>')
    out["master/matchcore-org-stacked-master.svg"] = svg_doc(
        STACK_W, STACK_H,
        symbol_body(COLORS["primary"], SYMBOL_X_STACK, 0) +
        f'<path fill-rule="evenodd" d="{wordmark_path(0, S_BASELINE)}" fill="{COLORS["ink"]}"/>')
    for variant in VARIANTS:
        sym_c, word_c = lockup_colors(variant)
        out[f"svg/matchcore-org-symbol-{variant}.svg"] = svg_doc(
            CANVAS, CANVAS, symbol_body(sym_c))
        out[f"svg/matchcore-org-horizontal-{variant}.svg"] = svg_doc(
            W_TOTAL, H_TOTAL,
            symbol_body(sym_c) +
            f'<path fill-rule="evenodd" d="{wordmark_path(SYMBOL_W + H_GAP, H_BASELINE)}" fill="{word_c}"/>')
        out[f"svg/matchcore-org-stacked-{variant}.svg"] = svg_doc(
            STACK_W, STACK_H,
            symbol_body(sym_c, SYMBOL_X_STACK, 0) +
            f'<path fill-rule="evenodd" d="{wordmark_path(0, S_BASELINE)}" fill="{word_c}"/>')
    return out

# --------------------------------------------------------------- pixel art

PIXEL = {
    16: dict(bars=[(2, 3, 4, 13), (12, 3, 14, 13)],
             arms=[(2, 3, 5, 5), (2, 11, 5, 13), (11, 3, 14, 5), (11, 11, 14, 13)],
             core=(6, 6, 10, 10)),
    24: dict(bars=[(3, 5, 6, 19), (18, 5, 21, 19)],
             arms=[(3, 5, 8, 8), (3, 16, 8, 19), (16, 5, 21, 8), (16, 16, 21, 19)],
             core=(9, 9, 15, 15)),
    32: dict(bars=[(4, 6, 8, 26), (24, 6, 28, 26)],
             arms=[(4, 6, 10, 10), (4, 22, 10, 26), (22, 6, 28, 10), (22, 22, 28, 26)],
             core=(12, 12, 20, 20)),
}


def pixel_svg(size, color):
    spec = PIXEL[size]
    body = []
    for x0, y0, x1, y1 in spec["bars"] + spec["arms"]:
        body.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{color}"/>')
    x0, y0, x1, y1 = spec["core"]
    body.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{color}"/>')
    return svg_doc(size, size, "".join(body))


def pixel_png(size, color, out):
    """Hard-edged 1:1 pixel export (no resampling)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    spec = PIXEL[size]
    for x0, y0, x1, y1 in spec["bars"] + spec["arms"] + [spec["core"]]:
        d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=color)
    im.save(out)

# --------------------------------------------------------------- rendering

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def render(svg_path, png_path, w, h):
    run(["magick", "-background", "none", "-density", "384", svg_path,
         "-resize", f"{w}x{h}!", png_path])


def make_pngs():
    made = {}
    for variant in VARIANTS:
        for size in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
            path = f"png/matchcore-org-symbol-{variant}-{size}.png"
            if size in PIXEL:
                color = {"primary-color": COLORS["primary"],
                         "mono-black": COLORS["ink"],
                         "reverse-white": COLORS["paper"]}[variant]
                pixel_png(size, color, os.path.join(BRAND, path))
            else:
                render(os.path.join(BRAND, f"svg/matchcore-org-symbol-{variant}.svg"),
                       os.path.join(BRAND, path), size, size)
            made[path] = (size, size)
    for variant in VARIANTS:
        for width in (96, 160, 320, 640, 1280):
            height = round(width * H_TOTAL / W_TOTAL)
            path = f"png/matchcore-org-horizontal-{variant}-{width}.png"
            render(os.path.join(BRAND, f"svg/matchcore-org-horizontal-{variant}.svg"),
                   os.path.join(BRAND, path), width, height)
            made[path] = (width, height)
    for variant in VARIANTS:
        for width in (64, 96, 192, 384, 768):
            height = round(width * STACK_H / STACK_W)
            path = f"png/matchcore-org-stacked-{variant}-{width}.png"
            render(os.path.join(BRAND, f"svg/matchcore-org-stacked-{variant}.svg"),
                   os.path.join(BRAND, path), width, height)
            made[path] = (width, height)
    return made

# --------------------------------------------------------------- favicons

def make_favicons():
    from PIL import Image, ImageDraw

    def tile(size, symbol_png, margin_ratio=0.0, radius_ratio=0.12, out=None):
        bg = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(bg)
        d.rounded_rectangle([0, 0, size - 1, size - 1],
                            radius=round(size * radius_ratio), fill=COLORS["primary"])
        inner = round(size * (1 - 2 * margin_ratio))
        sym = Image.open(symbol_png).convert("RGBA")
        if sym.size != (inner, inner):
            sym = sym.resize((inner, inner), Image.LANCZOS)
        off = (size - inner) // 2
        bg.alpha_composite(sym, (off, off))
        if out:
            bg.save(out)
        return bg

    white = os.path.join(TMP, "sym-white.svg")
    with open(white, "w") as f:
        f.write(svg_doc(CANVAS, CANVAS, symbol_body(COLORS["paper"])))
    sources = {}
    for px in (16, 32, 48, 56, 144, 173, 180, 460):
        p = os.path.join(TMP, f"white-{px}.png")
        render(white, p, px, px)
        sources[px] = p

    white_px = {}
    for size in (16, 32):
        out = os.path.join(TMP, f"white-px-{size}.png")
        pixel_png(size, COLORS["paper"], out)
        white_px[size] = out

    tile(16, white_px[16], 0.0, 0.12, os.path.join(TMP, "fav16.png"))
    tile(32, white_px[32], 0.0, 0.12, os.path.join(TMP, "fav32.png"))
    # 48px frame: same optical ink ratio (~75%) as the 16/32 frames
    bg = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, 47, 47], radius=6, fill=COLORS["primary"])
    sym56 = Image.open(sources[56]).convert("RGBA")
    bg.paste(sym56, (-4, -4), sym56)
    bg.save(os.path.join(TMP, "fav48.png"))
    run(["magick", os.path.join(TMP, "fav16.png"), os.path.join(TMP, "fav32.png"),
         os.path.join(TMP, "fav48.png"), os.path.join(BRAND, "favicon/favicon.ico")])
    tile(180, sources[180], 0.0, 0.0, os.path.join(BRAND, "favicon/matchcore-org-appicon-180.png"))
    tile(192, sources[173], 0.05, 0.0, os.path.join(BRAND, "favicon/matchcore-org-maskable-192.png"))
    tile(512, sources[460], 0.05, 0.0, os.path.join(BRAND, "favicon/matchcore-org-maskable-512.png"))

# --------------------------------------------------------------- print

def rgb_to_cmyk(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    k = 1 - max(r, g, b)
    if k >= 1:
        return (0, 0, 0, 1)
    return (round((1 - r - k) / (1 - k), 4), round((1 - g - k) / (1 - k), 4),
            round((1 - b - k) / (1 - k), 4), round(k, 4))


def pdf_num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".") or "0"


def svg_to_pdf_path(d):
    """SVG (command-first) path -> PDF (operands-first) path."""
    toks = d.split()
    out = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t == "M":
            out.append(f"{toks[i+1]} {toks[i+2]} m")
            i += 3
        elif t == "L":
            out.append(f"{toks[i+1]} {toks[i+2]} l")
            i += 3
        elif t == "C":
            out.append(" ".join(toks[i+1:i+7]) + " c")
            i += 7
        elif t == "Z":
            out.append("h")
            i += 1
        else:
            raise ValueError("unexpected path token: " + t)
    return " ".join(out)


def ops_to_pdf(ops, color):
    c, m, y, k = rgb_to_cmyk(color)
    out = [f"{pdf_num(c)} {pdf_num(m)} {pdf_num(y)} {pdf_num(k)} k"]
    for kind, d in ops:
        out.append(svg_to_pdf_path(d))
        out.append("f*" if kind == "eofill" else "f")
    return "\n".join(out)


def write_pdf(path, w_u, h_u, sym_color, word_color, word_d=None):
    scale = 0.28346
    w_pt, h_pt = w_u * scale, h_u * scale
    content = [f"{pdf_num(scale)} 0 0 {pdf_num(-scale)} 0 {pdf_num(h_pt)} cm"]
    content.append(ops_to_pdf([("fill", d) for d in SYMBOL_PATHS], sym_color))
    if word_d:
        content.append(ops_to_pdf([("eofill", word_d)], word_color))
    stream = "\n".join(content) + "\n"
    stream_bytes = stream.encode("latin1")
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {pdf_num(w_pt)} {pdf_num(h_pt)}] "
        f"/Contents 4 0 R /Resources << >> >>".encode("latin1"),
        b"<< /Length " + str(len(stream_bytes)).encode() + b" >>\nstream\n" +
        stream_bytes + b"endstream",
    ]
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for i, o in enumerate(objs, start=1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode("latin1") + o + b"\nendobj\n"
    xref_pos = len(out)
    out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode("latin1")
    for off in offsets:
        out += f"{off:010d} 00000 n \n".encode("latin1")
    out += (f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n").encode("latin1")
    with open(path, "wb") as f:
        f.write(out)


def ps_path(d):
    d = re.sub(r"([MLCQZ])", r" \1 ", d)
    toks = d.replace(",", " ").split()
    out, nums, cmd = [], [], None

    def flush():
        nonlocal nums, cmd
        if cmd == "M":
            out.append(f"{pdf_num(nums[0])} {pdf_num(nums[1])} moveto")
        elif cmd == "L":
            out.append(f"{pdf_num(nums[0])} {pdf_num(nums[1])} lineto")
        elif cmd == "C":
            out.append(" ".join(pdf_num(v) for v in nums) + " curveto")
        nums = []

    for t in toks:
        if t in "MLCZ":
            if cmd:
                flush()
            cmd = t
            if t == "Z":
                out.append("closepath")
                cmd = None
        else:
            nums.append(float(t))
    if cmd:
        flush()
    return "\n".join(out)


def write_eps(path, w_u, h_u, sym_color, word_color, word_d=None):
    scale = 0.28346
    w_pt, h_pt = w_u * scale, h_u * scale
    c, m, y, k = rgb_to_cmyk(sym_color)
    c2, m2, y2, k2 = rgb_to_cmyk(word_color)
    lines = [
        "%!PS-Adobe-3.0 EPSF-3.0",
        f"%%BoundingBox: 0 0 {math.ceil(w_pt)} {math.ceil(h_pt)}",
        f"%%HiResBoundingBox: 0 0 {pdf_num(w_pt)} {pdf_num(h_pt)}",
        "%%Creator: matchcore brand generator",
        "%%EndComments",
        f"[{pdf_num(scale)} 0 0 {pdf_num(-scale)} 0 {pdf_num(h_pt)}] concat",
        "1 setlinejoin 0 setlinecap",
        f"{pdf_num(c)} {pdf_num(m)} {pdf_num(y)} {pdf_num(k)} setcmykcolor",
    ]
    for d in SYMBOL_PATHS:
        lines += ["newpath", ps_path(d), "fill"]
    if word_d:
        lines += [f"{pdf_num(c2)} {pdf_num(m2)} {pdf_num(y2)} {pdf_num(k2)} setcmykcolor",
                  "newpath", ps_path(word_d), "eofill"]
    lines += ["showpage", "%%EOF"]
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def print_colors(variant):
    """Digital mono uses ink; print mono must be pure black K=100 (spec 9.5.2)."""
    if variant == "mono-black":
        return "#000000", "#000000"
    return lockup_colors(variant)


def make_print():
    for variant in VARIANTS:
        sym_c, word_c = print_colors(variant)
        write_pdf(os.path.join(BRAND, f"print/matchcore-org-symbol-{variant}.pdf"),
                  CANVAS, CANVAS, sym_c, word_c)
        write_pdf(os.path.join(BRAND, f"print/matchcore-org-horizontal-{variant}.pdf"),
                  W_TOTAL, H_TOTAL, sym_c, word_c,
                  wordmark_path(SYMBOL_W + H_GAP, H_BASELINE))
        write_pdf(os.path.join(BRAND, f"print/matchcore-org-stacked-{variant}.pdf"),
                  STACK_W, STACK_H, sym_c, word_c,
                  wordmark_path(0, S_BASELINE))
    for variant in ("primary-color", "mono-black"):
        sym_c, word_c = print_colors(variant)
        write_eps(os.path.join(BRAND, f"print/matchcore-org-symbol-{variant}.eps"),
                  CANVAS, CANVAS, sym_c, word_c)
        write_eps(os.path.join(BRAND, f"print/matchcore-org-horizontal-{variant}.eps"),
                  W_TOTAL, H_TOTAL, sym_c, word_c,
                  wordmark_path(SYMBOL_W + H_GAP, H_BASELINE))

# --------------------------------------------------------------- manifest

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(png_meta):
    files = []

    def add(rel, typ, lockup=None, variant=None, size=None):
        entry = {"path": rel, "type": typ, "sha256": sha256(os.path.join(BRAND, rel))}
        if lockup:
            entry["lockup"] = lockup
        if variant:
            entry["variant"] = variant
        if size:
            entry["size"] = size
        files.append(entry)

    for lock in ("symbol", "horizontal", "stacked"):
        add(f"master/matchcore-org-{lock}-master.svg", "svg", lock, "master")
    for variant in VARIANTS:
        for lock in ("symbol", "horizontal", "stacked"):
            add(f"svg/matchcore-org-{lock}-{variant}.svg", "svg", lock, variant)
    for rel in png_meta:
        variant = next((v for v in VARIANTS if v in rel), None)
        lock = next((l for l in ("horizontal", "stacked", "symbol") if l in rel), None)
        size = int(os.path.splitext(rel)[0].split("-")[-1])
        add(rel, "png", lock, variant, size)
    for rel in ("favicon/favicon.ico", "favicon/matchcore-org-appicon-180.png",
                "favicon/matchcore-org-maskable-192.png", "favicon/matchcore-org-maskable-512.png"):
        add(rel, os.path.splitext(rel)[1].lstrip("."))
    for variant in VARIANTS:
        for lock in ("symbol", "horizontal", "stacked"):
            add(f"print/matchcore-org-{lock}-{variant}.pdf", "pdf", lock, variant)
    for variant in ("primary-color", "mono-black"):
        for lock in ("symbol", "horizontal"):
            add(f"print/matchcore-org-{lock}-{variant}.eps", "eps", lock, variant)

    cmyk = {k: [round(v * 100, 1) for v in rgb_to_cmyk(c)]
            for k, c in COLORS.items()}
    manifest = {
        "id": "matchcore-org",
        "name": "MatchCore",
        "nameLength": 9,
        "version": "1.0.0",
        "updated": "2026-12-02",
        "canonicalPath": "matchcore/MatchCore-Portal/brand/",
        "canvas": CANVAS, "grid": GRID, "liveArea": LIVE,
        "keyline": "square", "stroke": 80, "cornerRadius": 40,
        "symbol": {"height": SYMBOL_H, "width": SYMBOL_W},
        "wordmark": {
            "capHeight": CAP, "tracking": 0.0, "outlined": True,
            "font": FONT_NAME, "fontLicense": FONT_LICENSE,
            "customGlyphs": "O replaced by rounded-square ring (echoes the core)",
        },
        "ratio": {"symbolToCap": round(SYMBOL_H / CAP, 3),
                  "gap": round(H_GAP / CAP, 3)},
        "clearSpace": {"unit": "capHeight", "value": 1.0, "minPx": 4},
        "minSize": {"horizontal": 160, "horizontalSmall": 96, "stacked": 64,
                    "symbol": 24, "favicon": 16},
        "colors": {"primary": COLORS["primary"], "ink": COLORS["ink"],
                   "paper": COLORS["paper"], "accent": None},
        "colorPrint": {"primaryCmyk": cmyk["primary"], "inkCmyk": cmyk["ink"],
                       "paperCmyk": cmyk["paper"],
                       "monoBlackPrint": {"hex": "#000000", "cmyk": [0, 0, 0, 100],
                                          "note": "pure K=100 single-colour print; digital mono stays ink"},
                       "pantone": "not used in 1.0.0; spot edition requires brand owner Pantone selection"},
        "usageRestrictions": {
            "primaryColor": ["MUST NOT be placed on 50% grey #808080 (contrast 1.59:1)"],
            "monoBlackPrint": ["print mono-black is pure black K=100; digital mono-black is ink #121826"],
            "appiconAndMaskable": ["opaque background by platform requirement (spec 9.4.4/9.4.5); not transparent PNG"],
        },
        "brandArchitecture": {
            "role": "mother brand / org identity",
            "child": "MatchCore Arena",
            "wordmarkScope": "MatchCore",
            "note": "Arena carries the ARENA wordmark; side by side the two read as MatchCore Arena.",
        },
        "variants": VARIANTS,
        "files": files,
        "deprecated": False,
        "owners": {"product": "MatchCore (to be assigned)",
                   "design": "design agent (pending brand owner confirmation)",
                   "brand": "to be assigned", "legal": "to be assigned"},
        "approvals": [{"date": "2026-12-02", "role": "design",
                       "result": "self-checked against LOGO-SPEC-20261202; pending owner sign-off"}],
    }
    with open(os.path.join(BRAND, "matchcore-org-manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")


TMP = ""

def main():
    global TMP
    for sub in ("master", "svg", "png", "favicon", "print", "scripts"):
        os.makedirs(os.path.join(BRAND, sub), exist_ok=True)
    TMP = tempfile.mkdtemp(prefix="matchcore-org-logo-")
    try:
        for rel, content in make_svgs().items():
            with open(os.path.join(BRAND, rel), "w") as f:
                f.write(content + "\n")
        png_meta = make_pngs()
        make_favicons()
        make_print()
        build_manifest(png_meta)
        print(json.dumps({
            "wordInk": round(WORD_INK_W, 2), "wordW": WORD_W,
            "W_TOTAL": W_TOTAL, "H_TOTAL": H_TOTAL,
            "STACK": [STACK_W, STACK_H],
            "H/C": round(SYMBOL_H / CAP, 3), "G/C": round(H_GAP / CAP, 3),
            "png": len(png_meta),
        }, ensure_ascii=False))
    finally:
        shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
