#!/usr/bin/env python3
"""Build the JSM Global Concept A logo pack: hand-built SVG geometry,
wordmark converted to paths with fontTools (Liberation Sans = Arial metrics)."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import cairosvg
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY = "#081F4C"
TEAL = "#00AEA7"
WHITE = "#FFFFFF"
BLACK = "#000000"

# ---------- Monogram geometry (canvas 340 x 240), hand-built polygons ----------
# S: three teal chevron bands, drawn first (letters interlock on top)
S_BANDS = [
    "M186 20 L280 20 L234 53 L190 53 L166 71 L140 45 Z",          # top band
    "M140 92 L246 152 L246 202 L140 146 Z",                        # middle diagonal band
    "M122 222 L228 222 L252 196 L210 196 L190 178 L164 196 L122 196 Z",  # bottom band
]
J_PATH = ("M30 20 L130 20 L130 108 L162 126 L162 148 "
          "C162 196 126 224 82 224 C64 224 48 220 38 214 L64 172 "
          "C72 174 80 173 88 169 C101 162 108 149 108 130 L108 52 L58 52 Z")
M_PATH = ("M205 88 L238 88 L270 52 L302 88 L302 20 L335 20 L335 224 "
          "L302 192 L302 150 L270 112 L238 150 L238 156 L205 132 Z")

S_CENTROIDS = [(210, 45), (193, 147), (187, 199)]

def monogram_group(letter_fill, s_fill, gap=False):
    parts = []
    for d, (cx, cy) in zip(S_BANDS, S_CENTROIDS):
        if gap:  # one-colour: shrink S bands so transparent seams keep the interlock readable
            parts.append(f'<g transform="translate({cx} {cy}) scale(0.92) translate({-cx} {-cy})">'
                         f'<path d="{d}" fill="{s_fill}"/></g>')
        else:
            parts.append(f'<path d="{d}" fill="{s_fill}"/>')
    parts.append(f'<path d="{J_PATH}" fill="{letter_fill}"/>')
    parts.append(f'<path d="{M_PATH}" fill="{letter_fill}"/>')
    return "".join(parts)

# ---------- Wordmark: text -> paths ----------
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FS = 90.0  # font size in SVG units
BASELINE = 150.0

def text_paths(text, font_path, x0, fill):
    font = TTFont(font_path)
    gs = font.getGlyphSet()
    upm = font["head"].unitsPerEm
    scale = FS / upm
    x = x0
    out = []
    for ch in text:
        if ch == " ":
            x += font["hmtx"]["space"][0] * scale
            continue
        gname = font.getBestCmap()[ord(ch)]
        pen = SVGPathPen(gs)
        gs[gname].draw(pen)
        d = pen.getCommands()
        out.append(f'<g transform="translate({x:.2f} {BASELINE}) scale({scale:.5f} {-scale:.5f})">'
                   f'<path d="{d}" fill="{fill}"/></g>')
        x += font["hmtx"][gname][0] * scale
    return "".join(out), x - x0

ONE_COLOUR = {"all-white", "all-navy", "all-black"}

def lockup_svg(letter_fill, s_fill, wm_fill, gap=False):
    jsm, w1 = text_paths("JSM", BOLD, 376, wm_fill)
    glo, w2 = text_paths("Global", REG, 376 + w1 + 26, wm_fill)
    width = int(376 + w1 + 26 + w2 + 6)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 240" '
            f'width="{width}" height="240">'
            + monogram_group(letter_fill, s_fill, gap) + jsm + glo + "</svg>"), width

def mark_svg(letter_fill, s_fill, gap=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 240" '
            f'width="340" height="240">' + monogram_group(letter_fill, s_fill, gap) + "</svg>")

VARIANTS = {
    # name: (letter_fill, s_fill, wordmark_fill)
    "primary-on-dark": (WHITE, TEAL, WHITE),
    "on-light":        (NAVY, TEAL, NAVY),
    "all-white":       (WHITE, WHITE, WHITE),
    "all-navy":        (NAVY, NAVY, NAVY),
    "all-black":       (BLACK, BLACK, BLACK),
}

def save_svg(name, svg):
    p = os.path.join(OUT, name)
    with open(p, "w") as f:
        f.write(svg)
    return p

def render(svg_path, png_path, width):
    cairosvg.svg2png(url=svg_path, write_to=png_path, output_width=width)

inventory = []
for name, (lf, sf, wf) in VARIANTS.items():
    svg, w = lockup_svg(lf, sf, wf, gap=name in ONE_COLOUR)
    sp = save_svg(f"jsm-global-logo-{name}.svg", svg)
    inventory.append(sp)
    for target in (1024, 512):
        pp = os.path.join(OUT, f"jsm-global-logo-{name}-{target}.png")
        render(sp, pp, target)
        inventory.append(pp)
        wp = pp.replace(".png", ".webp")
        Image.open(pp).save(wp, "WEBP", quality=92)
        inventory.append(wp)
    mp = save_svg(f"jsm-mark-{name}.svg", mark_svg(lf, sf, gap=name in ONE_COLOUR))
    inventory.append(mp)
    for target in (1024, 512):
        pp = os.path.join(OUT, f"jsm-mark-{name}-{target}.png")
        render(mp, pp, target)
        inventory.append(pp)
        wp = pp.replace(".png", ".webp")
        Image.open(pp).save(wp, "WEBP", quality=92)
        inventory.append(wp)

# ---------- Social avatar: primary mark on navy square ----------
mark_png = os.path.join(OUT, "jsm-mark-primary-on-dark-1024.png")
for target in (1024, 512):
    av = Image.new("RGB", (target, target), (8, 31, 76))
    m = Image.open(mark_png).resize((int(target * 0.82), int(target * 0.82 * 240 / 340)))
    av.paste(m, ((target - m.width) // 2, (target - m.height) // 2), m)
    pp = os.path.join(OUT, f"jsm-avatar-navy-{target}.png")
    av.save(pp)
    inventory.append(pp)

# ---------- Favicon set: monogram on navy rounded square ----------
base = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
d = ImageDraw.Draw(base)
d.rounded_rectangle([0, 0, 511, 511], radius=96, fill=(8, 31, 76, 255))
m = Image.open(mark_png).resize((420, int(420 * 240 / 340)))
base.paste(m, ((512 - m.width) // 2, (512 - m.height) // 2), m)
fav_sizes = {}
for s in (180, 48, 32, 16):
    pp = os.path.join(OUT, f"favicon-{s}.png")
    base.resize((s, s), Image.LANCZOS).save(pp)
    inventory.append(pp)
ico = os.path.join(OUT, "favicon.ico")
base.save(ico, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
inventory.append(ico)

print("\n".join(sorted(os.path.basename(p) for p in inventory)))
print("TOTAL", len(inventory))
