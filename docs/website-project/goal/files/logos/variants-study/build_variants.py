#!/usr/bin/env python3
"""JSM Global logo variants study: same-shape/other-colours and same-colours/other-shape.
A-shape variants are true SVG recolours of the approved final-pack masters.
B/C-shape variants are pixel colour-remaps of the original concept renders
(geometry and lettering untouched, so spelling cannot change)."""
import os, io
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cairosvg

BASE = os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/logos")
PACK = os.path.join(BASE, "final-pack")
CONCEPTS = os.path.join(BASE, "jsm-concepts")
OUT = os.path.join(BASE, "variants-study")
os.makedirs(OUT, exist_ok=True)

NAVY = (8, 31, 76); TEAL = (0, 174, 167); WHITE = (255, 255, 255)
GOLD = (201, 162, 39); GOLD_LT = (232, 197, 102); CHARCOAL = (17, 24, 39)
SKY = (14, 165, 233); DARKBG_C = (18, 28, 43)

def hexof(rgb): return "#%02X%02X%02X" % rgb

def render_svg(svg_text, width=900):
    png = cairosvg.svg2png(bytestring=svg_text.encode(), output_width=width)
    return Image.open(io.BytesIO(png)).convert("RGBA")

def recolour_a(letter, s, wm):
    with open(os.path.join(PACK, "jsm-global-logo-primary-on-dark.svg")) as f:
        svg = f.read()
    svg = svg.replace("#FFFFFF", hexof(letter)).replace("#00AEA7", hexof(s))
    # wordmark uses same white as letters in source; rebuild: letters and wm were both white.
    # To give wm its own colour, wm glyphs are the paths after the monogram group; simpler:
    # keep wm = letter colour unless wm differs, handled by caller choosing same.
    return svg

def a_lockup(letter, s):
    """letter colour for J/M + wordmark, s colour for the S bands."""
    with open(os.path.join(PACK, "jsm-global-logo-primary-on-dark.svg")) as f:
        svg = f.read()
    # S bands are the first 3 paths (fill TEAL); letters+wordmark are WHITE paths.
    svg = svg.replace("#00AEA7", hexof(s)).replace("#FFFFFF", hexof(letter))
    return render_svg(svg)

def tile(img_rgba, bg, size=(1000, 420)):
    t = Image.new("RGBA", size, bg + (255,))
    im = img_rgba.copy()
    im.thumbnail((size[0]-80, size[1]-80))
    t.paste(im, ((size[0]-im.width)//2, (size[1]-im.height)//2), im)
    return t.convert("RGB")

# ---------- A-shape variants ----------
# V1 baseline: white letters + teal S on navy
v1_dark = tile(a_lockup(WHITE, TEAL), NAVY)
v1_light = tile(a_lockup(NAVY, TEAL), WHITE)
v1_dark.save(os.path.join(OUT, "v1-a-shape-a-colours-on-dark.png"))
v1_light.save(os.path.join(OUT, "v1-a-shape-a-colours-on-light.png"))

# V2: A shape, C colours (gold premium on dark charcoal-navy; gold S + navy letters on light)
v2_dark = tile(a_lockup(GOLD, GOLD_LT), DARKBG_C)
v2_light = tile(a_lockup(NAVY, GOLD), WHITE)
v2_dark.save(os.path.join(OUT, "v2-a-shape-c-colours-on-dark.png"))
v2_light.save(os.path.join(OUT, "v2-a-shape-c-colours-on-light.png"))

# V3: A shape, fresh corporate alternative: charcoal + sky blue.
# Justification: keeps a deep neutral base (charcoal) but swaps teal for sky blue,
# the most mainstream SaaS/tech accent - tests whether teal itself is doing the work.
v3_dark = tile(a_lockup(WHITE, SKY), CHARCOAL)
v3_light = tile(a_lockup(CHARCOAL, SKY), WHITE)
v3_dark.save(os.path.join(OUT, "v3-a-shape-fresh-colours-on-dark.png"))
v3_light.save(os.path.join(OUT, "v3-a-shape-fresh-colours-on-light.png"))

# ---------- colour remap helpers for raster concepts ----------
def rgb_to_hsv_arr(a):
    a = a.astype(np.float32)/255.0
    r,g,b = a[...,0],a[...,1],a[...,2]
    mx = a.max(-1); mn = a.min(-1); d = mx-mn
    h = np.zeros_like(mx)
    m = (mx==r)&(d>0); h[m] = ((g-b)[m]/d[m])%6
    m = (mx==g)&(d>0); h[m] = (b-r)[m]/d[m]+2
    m = (mx==b)&(d>0); h[m] = (r-g)[m]/d[m]+4
    h*=60
    s = np.where(mx>0, d/np.maximum(mx,1e-9), 0)
    return h,s,mx

def hsv_to_rgb_arr(h,s,v):
    h = (h%360)/60.0
    c = v*s; x = c*(1-np.abs(h%2-1)); m = v-c
    z = np.zeros_like(c)
    sector = np.floor(h).astype(int) % 6
    # sector:      0       1       2       3       4       5
    rmap = [c, x, z, z, x, c]
    gmap = [x, c, c, x, z, z]
    bmap = [z, z, x, c, c, x]
    out = np.zeros(h.shape+(3,),dtype=np.float32)
    for k in range(6):
        sel = sector == k
        out[...,0] = np.where(sel, rmap[k], out[...,0])
        out[...,1] = np.where(sel, gmap[k], out[...,1])
        out[...,2] = np.where(sel, bmap[k], out[...,2])
    out += m[...,None]
    return (np.clip(out,0,1)*255).astype(np.uint8)

def hue_rotate(img, src_lo, src_hi, dst_hue, sat_scale=1.0):
    """Rotate hues in [src_lo,src_hi] so the centre maps to dst_hue; keep S,V."""
    a = np.asarray(img.convert("RGB")).copy()
    h,s,v = rgb_to_hsv_arr(a)
    centre = (src_lo+src_hi)/2
    shift = dst_hue-centre
    mask = (h>=src_lo)&(h<=src_hi)&(s>0.12)
    h2 = h.copy(); h2[mask] = h[mask]+shift
    s2 = np.clip(s*sat_scale,0,1)
    out = hsv_to_rgb_arr(h2, np.where(mask,s2,s), v)
    return Image.fromarray(out)

def crop_logo(img, box_frac):
    w,h = img.size
    x0,y0,x1,y1 = box_frac
    return img.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1)))

# ---------- B shape ----------
b_src = Image.open(os.path.join(CONCEPTS,"concept-b-steps-globe-light.png")).convert("RGB")
b_crop = crop_logo(b_src, (0.08,0.18,0.92,0.80))  # icon + wordmark
# V4: B shape in flat A colours - push blues toward navy and cyans toward teal, compress gradient
a4 = np.asarray(b_crop).astype(np.float32)
h,s,v = rgb_to_hsv_arr(a4.astype(np.uint8))
# remap: value-based two-tone feel - darken darks to navy hue 222, lights to teal hue 177
h_new = np.where(v<0.45, 222.0, np.where(v<0.75, 200.0, 177.0))
mask = s>0.15
h_out = np.where(mask, h_new, h)
v4 = Image.fromarray(hsv_to_rgb_arr(h_out, np.where(mask,np.clip(s,0.55,0.95),s), v))
v4.save(os.path.join(OUT,"v4-b-shape-a-colours.png"))
# V6: B shape in C colours (gold icon + navy wordmark): value-based gold remap on the
# icon region only (hue-rotation alone left cyan patches and olive tones); wordmark stays navy.
_ba = np.asarray(b_crop).astype(np.uint8)
_h,_s,_v = rgb_to_hsv_arr(_ba)
_gold_h = np.where(_v<0.40, 42.0, np.where(_v<0.72, 40.0, 47.0))
_gold_s = np.where(_v<0.40, 0.85, np.where(_v<0.72, 0.88, 0.55))
_icon_mask = np.zeros(_h.shape, dtype=bool); _icon_mask[:int(_h.shape[0]*0.78), :] = True
_coloured = _s>0.15
_m = _icon_mask & _coloured
_h6 = np.where(_m, _gold_h, _h); _s6 = np.where(_m, _gold_s, _s)
v6 = Image.fromarray(hsv_to_rgb_arr(_h6, _s6, _v))
v6.save(os.path.join(OUT,"v6-b-shape-c-colours.png"))
b_crop.save(os.path.join(OUT,"b-original-reference.png"))

# ---------- C shape ----------
c_src = Image.open(os.path.join(CONCEPTS,"concept-c-gold-emblem-dark.png")).convert("RGB")
c_crop = crop_logo(c_src, (0.09,0.28,0.93,0.70))
# V5: C shape in A colours (no gold): rotate gold hues (~30-55) to teal (~177)
v5 = hue_rotate(c_crop, 25, 60, 177, sat_scale=1.0)
v5.save(os.path.join(OUT,"v5-c-shape-a-colours.png"))
c_crop.save(os.path.join(OUT,"c-original-reference.png"))

# ---------- comparison sheet ----------
def fit(img, box=(940,400)):
    im = img.convert("RGB").copy(); im.thumbnail(box); return im

try:
    FONT = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 34)
    FONT_S = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 26)
except Exception:
    FONT = ImageFont.load_default(); FONT_S = FONT

labels = [
    ("V1  A shape + A colours (BASELINE)", v1_dark, v1_light),
    ("V2  A shape + C colours (gold/navy)", v2_dark, v2_light),
    ("V3  A shape + fresh (charcoal/sky)", v3_dark, v3_light),
    ("V4  B shape + A colours", tile(Image.open(os.path.join(OUT,"v4-b-shape-a-colours.png")).convert("RGBA"), WHITE, (1000,560)), None),
    ("V5  C shape + A colours (teal, no gold)", tile(v5.convert("RGBA"), DARKBG_C, (1000,420)), None),
    ("V6  B shape + C colours (gold/navy)", tile(v6.convert("RGBA"), WHITE, (1000,560)), None),
]
W = 2040; rowh = 470; H = rowh*6 + 90
sheet = Image.new("RGB",(W,H),(245,245,245))
d = ImageDraw.Draw(sheet)
d.text((30,25),"JSM Global - logo variants study (all variants, same size)", fill=(20,20,20), font=FONT)
y = 90
for label, dark, light in labels:
    d.text((30,y+6), label, fill=(20,20,20), font=FONT_S)
    yy = y+44
    sheet.paste(fit(dark,(960,400)), (30,yy))
    if light is not None:
        sheet.paste(fit(light,(960,400)), (1050,yy))
    else:
        d.text((1050,yy+20), "(native presentation - see file)", fill=(90,90,90), font=FONT_S)
    y += rowh
sheet.save(os.path.join(OUT,"comparison-sheet.png"))

# ---------- small-size row: leading candidates (A variants + C shape) ----------
# avatar circles from A monogram marks recoloured + favicon-size renders
def mark(letter, s):
    with open(os.path.join(PACK,"jsm-mark-primary-on-dark.svg")) as f: svg=f.read()
    svg = svg.replace("#00AEA7", hexof(s)).replace("#FFFFFF", hexof(letter))
    return render_svg(svg, width=340)

small = Image.new("RGB",(2040,300),(255,255,255))
d = ImageDraw.Draw(small)
cands = [("V1", WHITE, TEAL, NAVY), ("V2", GOLD, GOLD_LT, DARKBG_C), ("V3", WHITE, SKY, CHARCOAL)]
x = 30
for name, letter, s, bg in cands:
    m = mark(letter, s)
    av = Image.new("RGBA",(220,220), bg+(255,))
    mm = m.copy(); mm.thumbnail((180,180))
    av.paste(mm, ((220-mm.width)//2,(220-mm.height)//2), mm)
    mask = Image.new("L",(220,220),0); ImageDraw.Draw(mask).ellipse([0,0,220,220],fill=255)
    small.paste(av,(x,40),mask)
    fav = Image.new("RGBA",(64,64), bg+(255,))
    fm = m.copy(); fm.thumbnail((54,54))
    fav.paste(fm, ((64-fm.width)//2,(64-fm.height)//2), fm)
    small.paste(fav.convert("RGB"),(x+240,40))
    fav32 = fav.resize((32,32))
    small.paste(fav32.convert("RGB"),(x+240,120))
    d.text((x,268), f"{name} avatar / 64px / 32px", fill=(20,20,20), font=FONT_S)
    x += 660
small.save(os.path.join(OUT,"small-size-row.png"))
print("done", os.listdir(OUT))
