# Logo audit — JSM Global website + apps (13 Dec 2026, internal only, nothing published)

## Headline finding
The live website (repo snapshot `~/workspace/jsm-website/qa-website/index.html`) has **no image logo at all**:
- JSM brand mark = a CSS teal-gradient square with the text "JSM" (`.brand-mark`, index.html lines 59–65, used at lines 1382/1606) + text "JSM Global / APP STUDIO · AUSTRALIA".
- Every app "icon" on the homepage is a CSS letter tile, not the app's real icon: ACE → green tile "ACE" (`.icon-ace`), PharmaPass → dark tile "Rx", Forklift → amber tile "LF", AMG → navy tile "AU".
- **No favicon** on index.html or contact.html (0 matches).
- Bandello, DentReady and Five Stars Mate have **no app card/logo on the homepage at all** (Bandello/DentReady exist only as store-less smart-link pages per the 13 Dec audit).
- A real JSM logo file exists but is only used as a social avatar: `~/workspace/jsm-avatar.png` (1024×1024, navy circle, gold "JSM" + white "GLOBAL") — not used on the website.

## Audit table

| App | Website asset | Current store / approved icon | Match? | Proposed action |
|---|---|---|---|---|
| JSM Global (master) | CSS teal square "JSM" text tile; no favicon | Social avatar `~/workspace/jsm-avatar.png` (gold/navy roundel, 1024²) | ✗ inconsistent | Pick 1 of 3 new concepts (below), then swap header mark + add favicon + align social avatar |
| ACE | CSS green tile "ACE" | Shipped store icon = gold compass (`~/workspace/ace-app-build/assets/icon.png`, 1024²). Chosen replacement = Concept 3 gold Australia map + navy tick cut-out (`~/workspace/ace/logo-redesign-2026-12-08/concept-3-australia-tick/icon-1024.png`) — NOT yet shipped; old compass still live, final approval of finished render pending | ✗ | Website-ready files prepared for BOTH: current compass (truth today) + Concept 3 (use only when it ships). Do not show Concept 3 on the site before the store swap |
| PharmaPass | CSS dark tile "Rx" | Shipped icon = white Rx on ink with teal/amber X — but the shipped letter has defects (broken R, reported twice by Mo). Redrawn clean master ready 13 Dec: `~/workspace/pharmapass/store-assets/icon/fixed-2026-12-13/icon.png` (swap plan in same folder) | ✗ (tile ≠ icon; store icon itself defective) | Website-ready file prepared from the FIXED master. Store swap itself is a separate approved task |
| AMG / MigrateAU | CSS navy tile "AU" (site also still calls it "MigrateAU / In development") | Gold kangaroo + star on navy (`~/workspace/migrate-au/app-repo/assets/icon.png`, 1024²; identical copy in `logo-work/`) | ✗ | Website-ready file prepared from the real icon |
| Bandello | Not on homepage | Rising Steps icon — purple steps + gold star on dark navy (`~/workspace/selectpath-app/store-assets/bandello-icon-1024.png` = `assets/icon.png`, md5-identical), retained per Mo | n/a (absent) | Website-ready file prepared; add a Bandello card with this icon when Mo approves site updates |
| Forklift | CSS amber tile "LF" | Shipped icon = orange forklift illustration on navy — source assets folder is LOST locally; icon recovered from the shipped v8 AAB (`base/res/mipmap-xxxhdpi-v4/ic_launcher.webp`, only 192×192) | ✗ | Website-ready file prepared (192→512 upscale, soft). Proper fix: re-export a 512+ master from the rebuild project before any print/large use |
| DentReady | Not on homepage | **No real icon exists**: `~/workspace/dentpass/app/assets/images/icon.png` is byte-identical (md5 186d54f6…) to PharmaPass's OLD icon — a placeholder copy of the Rx logo | ✗✗ | No corrected asset can be prepared — DentReady needs its own icon designed (proposal below). Do NOT put the Rx copy anywhere |
| Five Stars Mate | Not on website | Web SaaS brand: navy rounded square + gold star (`~/workspace/five-stars-meet/repo/static/favicon.svg`); a prior dashboard audit already flagged a bad logo render (`dashboard-audit-shots/after/flow-logo-bad.png`) | n/a (absent) | Separate proposal only — not an app-store icon; add to site only if Mo wants FSM listed |

## New JSM Global master-logo concepts (renders verified letter-by-letter: "JSM Global" / "JSM GLOBAL" correct in all three)
Folder: `files/logos/jsm-concepts/`
- **Concept A — Monogram (navy/teal):** interlocked J-S-M geometric monogram, white+teal on deep navy, "JSM Global" wordmark. `concept-a-monogram-navy-teal.png` (+ avatar crop `-avatar-512.png`). Closest to the website's current teal/navy palette — lowest-friction swap.
- **Concept B — Steps & Globe (light):** ascending steps inside a globe swoosh, navy→teal on white, "JSM GLOBAL". `concept-b-steps-globe-light.png` (+ avatar crop). Light-background direction; echoes Bandello's Rising Steps.
- **Concept C — Gold Emblem (premium dark):** gold circular emblem (J + pin + rising arrow) on charcoal-navy, "JSM Global" gold/white. `concept-c-gold-emblem-dark.png` (+ avatar crop). Evolves the current gold/navy social avatar — most premium, best for documents/cyber-security credibility.
Note: renders are AI-generated raster masters; whichever Mo picks should be re-drawn as clean vector (SVG) before production use — same process as the PharmaPass fixed master.

## Website-ready corrected app icons (prepared, NOT deployed)
Folder: `files/logos/app-icons-website-ready/` — all 512×512 PNG, sourced from the real icon files above:
ace-current-store-compass-512.png · ace-concept3-approved-direction-512.png · pharmapass-fixed-master-512.png · amg-migrateau-store-512.png · bandello-rising-steps-store-512.png · forklift-from-aab-192-upscaled-512.png

## Prioritised swap list (all need Mo's approval + testing gate before any live change)
1. **P0** Replace the 4 CSS letter tiles on the homepage with the real icons (ACE compass, PharmaPass fixed master, AMG kangaroo, Forklift) — the site currently shows invented logos for every app.
2. **P0** Add a favicon (from the chosen JSM mark) — site has none.
3. **P1** Pick the new JSM master logo (A/B/C), vectorise it, swap header mark + social avatars (replacing `jsm-avatar.png` consistently).
4. **P1** DentReady: commission its own icon design before launch marketing (23 Jan 2027) — current app icon file is a copy of PharmaPass's Rx.
5. **P2** Forklift: re-export a full-res icon master from the rebuild (only a 192px copy survives, inside the AAB).
6. **P2** Add Bandello (and DentReady, once its icon exists) cards to the homepage with real icons; Five Stars Mate listing only if Mo wants the SaaS on the site.
7. ACE Concept 3 stays a store decision first — website follows the store, never leads it.
