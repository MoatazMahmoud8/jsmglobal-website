# Services launch — published live 16 Dec 2026

**Commit:** `f5b5ec6047fcb6ac83089df33f067688e5971602` on `MoatazMahmoud8/jsmglobal-website` main (parent `b5aa2a6`, today's header-CTA fix). GitHub Pages build: **built**. 9 files changed/added.

## The gap Mo found (audit)
- Homepage had **no Services section at all** — sections were Our Apps, Our Standards, About. Services existed only as a single "Cyber Security" nav link and one footer link.
- **AWS Cloud Solutions** appeared nowhere on the homepage (only as the 5th card on the cyber-security page).
- **AI Visibility Audit** appeared nowhere on the site.
- Navs on contact/bundles/digital-products/ndis pages didn't even carry the Cyber Security link.

## What was published
- **Homepage `#services` section** ("Services for Australian businesses") between Apps and Standards, 3 cards, each with description, price wording and one CTA:
  1. **Cyber Security Testing** — Penetration Testing, Vulnerability Scanning & Verification, Cloud Penetration Testing, Retest / Fix Verification. "Priced by quotation" → `cyber-security.html`
  2. **AWS Cloud Solutions** — design/build/migration by an AWS Certified Solutions Architect – Associate. "Priced by quotation" → `contact.html`
  3. **AI Visibility Audit** — 20 buying questions × ChatGPT/Google AI/Gemini/Perplexity, competitor comparison, written report, basic fixes included. "A$590 one-off — no subscription" → `ai-visibility-audit.html`
- **Nav:** "Services" entry added on every page carrying the standard site nav — homepage (`#services`), cyber-security, contact, bundles, digital-products, ndis-budget-tracker (`/#services`). Homepage + cyber footers gained "Our Services" and "AI Visibility Audit" links. Deliberately untouched: dentready.html and review-replies-waitlist.html navs (bespoke single-product navs — in-page anchors / brand-only).
- **New page `ai-visibility-audit.html`** built from the approved draft (SERVICE-PAGE-DRAFT.md) on the live cyber-security page chassis: new Concept A logo header, slogan lockup, "Get a Quote" CTA, favicon set, Service JSON-LD (AUD 590 offer). Sections: hero (price line "A$590 one-off. No subscription. No lock-in."), What's included (5 cards), How it works (4 steps), Who it's for / What it costs / **Honest expectations (kept verbatim in substance — no guaranteed outcomes)** / snapshot-not-subscription, full FAQ from the draft, CTA band → `contact.html`. No payment link on the page (payment = Stripe link/invoice after enquiry, per Mo's 16 Dec choice). Delivery timeframe: none stated — "confirmed on enquiry".
- **Sitemaps:** AI Visibility Audit URL added to BOTH `sitemap.xml` and `sitemap2.xml`; homepage lastmod bumped to 2026-12-16 in both.
- NOT listed (not approved): client website/app development, social-media management, Callback. Apps remain products in the Apps section. No personal name anywhere (verified: 0 matches). Privacy/Terms content and URLs untouched (not in the change set).

## Live verification (after Pages build "built")
- All 9 published files re-fetched from jsmglobal.xyz and **md5-identical** to the published versions.
- Link checks (live): `cyber-security.html` 200 · `ai-visibility-audit.html` 200 · `contact.html` 200 · `sitemap.xml` 200 · `sitemap2.xml` 200.
- Live homepage HTML: `id="services"` present, Services nav entry present, 3 service cards present.
- Overflow scan (clientWidth reference method) on the live-served bytes at 1440 / 390 / 360 (homepage) and 1440 / 390 (AI page): **scrollWidth == clientWidth everywhere, zero right-edge offenders**; header (logo + name + slogan + Get a Quote) fits at 360px.
- Screenshots in this folder are rendered from the md5-verified live bytes (VM Chromium cannot tunnel to the live site through the egress proxy — same caveat as today's earlier releases; all HTML/link/md5 checks ran against the live site directly). `pre-*` shots are the identical pre-publish renders.

## Screenshots
- `home-services-desktop.png` — homepage Services section, desktop
- `home-services-mobile-390.png` — homepage Services section, 390px
- `home-mobile-360.png` — homepage at 360px (header fit)
- `ai-audit-mobile-390.png` — AI Visibility Audit page, 390px
- `ai-audit-desktop.png` — AI Visibility Audit page, desktop
