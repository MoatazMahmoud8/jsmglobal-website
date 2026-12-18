# "Tip banner is bad" — investigation & fix, 16 Dec 2026

Mo's words (22:00 AWST, on his phone, right after the mobile-overflow fix): "Tip banner is bad" — no page specified. No element on the site is named "tip" or "banner" (full-text/class search of every live page: zero hits), so every banner-like element was inventoried and rendered from md5-verified live bytes at 360/390px + desktop.

## Candidates checked (all rendered, none clipped/overflowing)
1. **Sticky top bar (nav)** — logo + "JSM Global" + slogan "APPS. CLOUD. SECURITY." + Get ACE CTA, on all 8 branded pages. Fits fully at 360px (brand ends x=192, CTA ends x=346/360). Most likely referent if "Tip" = "Top".
2. **Homepage hero** incl. the "JSM GLOBAL PTY LTD" eyebrow pill — fits, wraps cleanly.
3. **Homepage trust-strip** (✓ Live on the App Store… / Built in Queensland… / Content checked…) — wraps to 3 centred lines on mobile; uneven but not broken.
4. **Cyber-security hero strips** (eyebrow pill wraps to 2 lines, hero-trust, hero-delivery) — fine.
5. **CTA band** ("Preparing for the citizenship test?") and **footer lockup** — full-page element scan at 360/390: zero right-edge offenders anywhere (only the cyber page's off-screen-left anti-spam honeypot, by design).
6. Smart pages (/ace/ /amg/ etc.) — no banners at all; simple cards.

## The one objective defect found — and fixed live
The sticky top bar (72px tall on mobile) **covered section headings after anchor jumps**: pages had NO `scroll-padding-top`, and mobile section padding is only 56px — so tapping "Our Apps" / "Our Standards" / "About" / "MigrateAU" (nav & footer links) landed the section eyebrow at 56px, i.e. hidden behind the 72px bar. Same pattern on cyber-security (#services/#quote) and dentready (#waitlist/#mock/#facts). Desktop unaffected (92px padding > 72px bar) — which is why earlier checks missed it; Mo found it on his phone.

**Fix (CSS-only, one line per page):** `scroll-padding-top: 84px` added to the `html` rule of all 8 branded pages (96px on review-replies-waitlist, whose bar is 82px). Verified geometrically before publishing: after the fix, anchor landings put section eyebrows at 140px and the #migrate card top at 84px — fully clear of the bar (before: 56px, covered).

**Publish:** commit `b7c6effac1d8559555d8c809c9f19ced65db2ee8` on MoatazMahmoud8/jsmglobal-website main (parent 887ae271), Git Data API, same route as the logo swap + mobile fix. Pages build: **built**. All 8 live files re-fetched and **md5-identical** to the fixed versions. Privacy/Terms content & URLs: untouched (privacy pages are not among the 8 branded pages and were not modified).

## Caveats / open question for Mo
- Renders use the VM's headless Chromium, which cannot load Google Fonts through the egress proxy — screenshots use the fallback sans (same method/limitation as the previous two releases). Geometry measurements are font-independent for the fix itself.
- If by "tip banner" Mo meant something else — e.g. he simply dislikes how the top bar LOOKS (tall 72px bar, tiny 9px slogan), or the trust-strip's uneven wrapping — that is a design change, not a defect, and needs his word on what to change. Screenshots of every candidate are in `shots/` for him to point at.
