# JSM Global — Logo Pack Brand Note (Concept A, adopted 13 Dec 2026)

Production pack built from the adopted Concept A monogram (navy/teal). Internal preparation only — not yet published to the website, social accounts or stores. The swap happens as one approved batch after Mo reviews this pack.

## Colours (sampled from the approved concept render)

| Colour | Hex | RGB | Use |
|---|---|---|---|
| JSM Navy | `#081F4C` | 8, 31, 76 | Primary brand colour, dark backgrounds, on-light letters |
| JSM Teal | `#00AEA7` | 0, 174, 167 | The S sweep / accent only |
| White | `#FFFFFF` | 255, 255, 255 | Letters on dark, all-white variant |
| Black | `#000000` | 0, 0, 0 | Pure-black one-colour variant only |

Measured contrast: white wordmark on navy **16.0:1**; navy wordmark on white **16.0:1**; black on white **21:1** — all well above the 4.5:1 target. Teal on navy is 5.8:1 (passes as a graphic/large element). Teal on white is 2.8:1 — the teal S is a decorative shape, never text; on light backgrounds the wordmark and J/M carry legibility in navy.

## Which variant to use

| File stem | Use it for |
|---|---|
| `jsm-global-logo-primary-on-dark` | Website header and any dark background — white letters, teal S, transparent background |
| `jsm-global-logo-on-light` | Invoices, quotations, white paper, light web pages — navy letters, teal S |
| `jsm-global-logo-all-white` | Over photos / dark images, single-colour white reproduction — letters AND S all white, transparent seams keep the S readable |
| `jsm-global-logo-all-navy` | Single-colour navy print, stamps, embossing |
| `jsm-global-logo-all-black` | Fax, B&W print, photocopies |
| `jsm-mark-*` (same five colourways) | Monogram only, no wordmark — social avatars, favicons, app-related branding, anywhere space is tight |
| `jsm-avatar-navy-1024/512.png` | Ready-made social avatar: primary mark centred on a navy square |
| `favicon-16/32/48/180.png`, `favicon.ico` | Browser/app icons — monogram on a navy rounded square |

Every variant ships as SVG (vector master) + PNG at 1024 and 512 + WebP. The wordmark in the SVGs is converted to vector paths (Liberation Sans outlines), so no font is needed to render it. `build_pack.py` regenerates the whole pack.

## Rules

- **Clear space:** keep at least the height of the "J" of the monogram clear on all sides.
- **Minimum size:** full lockup — never below 88px wide digital / 25mm print. Monogram alone — never below 16px (favicon size, proven legible at 32px in `proof-sheet.png`).
- **Avatars / circular crops:** use the monogram alone, centred with padding (as in `jsm-avatar-navy-*`); never crop the full lockup into a circle — the wordmark would clip.
- **Don't** recolour the S anything but teal/white/navy/black per variant, stretch, add shadows/gradients, or place the primary (white) version on a light background or the on-light (navy) version on a dark one.
- One-colour variants have fine transparent seams between the S bands and the letters — this is deliberate, it keeps the interlocked S readable in a single colour. Don't "fix" it.

## Honest notes vs the AI concept render

- The vector master is a clean geometric redraw in the concept's design language (white/navy J and M, teal three-band S sweeping diagonally between them, JSM bold + Global regular wordmark). It is not a pixel-identical trace: the S bands and the M's proportions are slightly more regular/geometric than the AI render, which is what makes it reproduce cleanly at 16px and in one colour.
- A formal trademark search/clearance was NOT part of this pack (the IP team's earlier desktop assessment stands: protection rests on the drawn interlock, and a formal search is required before any registration).

## Inventory (59 files in this folder)

- 5 lockup SVGs + 5 monogram SVGs (vector masters)
- Per variant: PNG 1024 + 512 and WebP 1024 + 512 for both lockup and mark (40 files)
- `jsm-avatar-navy-1024.png`, `jsm-avatar-navy-512.png`
- `favicon-16.png`, `favicon-32.png`, `favicon-48.png`, `favicon-180.png`, `favicon.ico`
- `proof-sheet.png` — every variant on its intended background, large + small sizes
- `BRAND-NOTE.md` (this file), `build_pack.py` (generator script)
