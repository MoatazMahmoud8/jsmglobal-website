# Live logo swap — published 16 Dec 2026

**Commit:** `a6ddeb1a23b09f02649370d172ecdff967006965` on `MoatazMahmoud8/jsmglobal-website` main (parent `2180301`). GitHub Pages build: **built**, no error. 44 files changed (32 HTML modified, 12 assets added).

## What changed per surface
- **Header + footer brand (8 pages):** index, contact, cyber-security, bundles, dentready, digital-products, ndis-budget-tracker, review-replies-waitlist — CSS "JSM" text tile replaced with the approved Concept A logo mark (`/images/jsm-mark-primary-on-dark-512.png`, + SVG masters in `/images/`), brand sub-line now the slogan **APPS. CLOUD. SECURITY.** (dentready: 1 lockup — nav only; others: nav + footer).
- **Favicon (all 32 HTML pages):** favicon.ico + 16/32/48 PNG + apple-touch-icon links added; files live at site root. Privacy/Terms pages changed by exactly +4 lines (favicon links) — **zero content changes, URLs untouched** (verified by diff).
- **Homepage product cards:** CSS letter tiles replaced with real icons — ACE (current shipped compass, NOT Concept 3), PharmaPass (fixed master), AMG (gold kangaroo), Forklift (recovered from AAB). Icons downscaled to 256px for web weight.
- **Homepage facts:** PharmaPass "Launching soon" → **Live now**; AMG "In development" → **Live now** (+ "currently being rebuilt" wording removed); Forklift "Coming soon" → **Live on Google Play**, price note now "A$19.99 — live on Google Play · iOS in review"; ACE **496 → 546** questions (homepage ×4, /ace ×2, digital-products ×2).

## Live verification (16 Dec 2026, after Pages build "built")
- HTTP 200 for every changed page, every new asset, privacy/terms spot checks, and both homepage store links (App Store + Google Play).
- Live HTML probes per branded page: logo img present (nav+footer), slogan present, old CSS tile gone (0 matches).
- Render check on the exact live-served bytes (Chromium, desktop 1440 + mobile 390): logo renders 40×40 nav/footer, all 4 app icons render 62×62 (natural 256), **zero broken images**, slogan visible, no horizontal overflow on mobile.
- Caveat: the VM's headless Chromium cannot tunnel out through the egress proxy (ERR_TUNNEL_CONNECTION_FAILED), so screenshots were rendered from a byte-identical local mirror of the live responses (md5-verified against the uploaded assets); all content/status checks above were run against the live site directly. Google Fonts (Inter) may fall back to a system sans in the mirror renders only — the live site serves the same HTML/CSS to real visitors as before.

## Screenshots (this folder)
live-homepage-desktop.png · live-homepage-apps-desktop.png · live-homepage-cards2-desktop.png · live-homepage-amg-desktop.png · live-homepage-footer-desktop.png · live-homepage-mobile.png · live-homepage-apps-mobile.png · render-checks.json

## NOT published (per instructions)
AI Visibility Audit page (launch decisions still pending — only its Stripe payment route was chosen). No store listings or in-store app icons changed. No personal name anywhere in the change set.
