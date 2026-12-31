# Australian CV Rewrite — Launch Release Note (31 Dec 2026)

**Live URL:** https://jsmglobal.xyz/australian-cv.html
**Repo:** MoatazMahmoud8/jsmglobal-website (main)
**Commit:** `b0e365c1624ae00fb7dd088c59edbe92a457cc37` (parent `54048b5` — migration-services English)
**Published via:** GitHub Git Data API (blobs → tree → commit → non-force ref update), calls paced.

## What shipped (4 files in the commit)

1. **australian-cv.html** (new) — the prepared page, re-wired to the FINAL flow (the prepared copy still described the old form-first/email-invoice order; every trace of it was replaced, incl. FAQs and JSON-LD):
   - **Flow:** choose package → **pay online on Stripe** → Stripe redirects to the upload form → **upload or drag & drop** the current CV → **Word + PDF delivered by email from resume@jsmglobal.xyz within 3 business days of payment**.
   - **Buy buttons (LIVE Stripe Payment Links only — no test links anywhere on the site):**
     - A$99 CV only → https://buy.stripe.com/4gM4gygWhdkI572792bo400 (×3 on the page: hero, tier panel, price panel)
     - A$179 CV + Cover Letter + LinkedIn → https://buy.stripe.com/28E6oG35rbcA0QMdxqbo401 (×3 on the page)
   - **Zoho form embedded** in the "Upload your CV — after payment" section (basic iframe, 500px) + a plain fallback link "Open the upload form" to the same public form URL: https://forms.zohopublic.com.au/supportfivest1/form/AustralianCVRewriteRequest/formperma/2FX9n4RVOeFvMhg18nhAjBofKWwQTMj0hWdVqfZI2w4
   - Prices **A$99 / A$179 incl. GST** throughout; **honest-expectations line kept** (CV writing service only — no guarantee of a job, interview, employer sponsorship or visa outcome) in the "What you get" panel and the FAQ.
   - JSON-LD @graph validated as parseable JSON in the published bytes: Organization + Service (offers 99 / 179 AUD) + FAQPage (rewritten to the new flow) + BreadcrumbList.
2. **index.html** — 6th card added to the homepage Services grid, directly after the Battery Quote card, in the existing card pattern: "Australian CV Rewrite", price line "A$99 (incl. GST) — or A$179 with cover letter + LinkedIn", CTA "See how it works →" → australian-cv.html.
3. **sitemap.xml + sitemap2.xml** — https://jsmglobal.xyz/australian-cv.html added to BOTH (lastmod 2026-12-31, priority 0.8); both valid XML and byte-identical to each other.

Privacy/Terms content and URLs untouched — the commit's tree change touched only the 4 files above.

## Verification (all against the live site, visitor view)

- Live bytes fetched from jsmglobal.xyz are **md5-identical** to the published files: australian-cv.html `bfe9e379…`, index.html `8db1248b…`, both sitemaps `d34fed4e…`. New page returns **HTTP 200**.
- In live bytes: both live buy.stripe.com URLs ×3 each; **zero** test-mode links (`buy.stripe.com/test` count = 0 on the page and the homepage); form iframe + fallback link present; resume@jsmglobal.xyz delivery wording present.
- **Form URL opened directly: HTTP 200**, and its page contains all fields incl. "Email you paid with", "Target job / role", "Link to a job ad" and the upload field "Upload or drag & drop your current CV (PDF or Word)".
- Homepage live bytes contain the new card; its link target (australian-cv.html) returns 200.
- **migration-services.html** (unchanged, live md5 `28dc6be1…`): its two "Order this service" buttons point to australian-cv.html — they now land on a live page (200) instead of the previous 404.
- Overflow check (headless Chromium, clientWidth method, rendered from the md5-verified live bytes served locally): widths 360/390/412/430 → **scrollWidth == clientWidth, 0 offending elements** at every width; homepage also clean at 390.
- Scroll-reveal verified per section (price 2/2, FAQ 6/6, apply 2/2, steps 5/5 revealed on scroll) — same reveal behaviour as every other page on the site.
- Screenshots (rendered from the md5-verified live bytes; the VM's headless browser cannot egress to the live URLs directly — same caveat as previous releases; the Zoho iframe therefore renders as an empty panel locally, while the form itself was verified live by direct fetch): `live-mobile-390.png` (hero), `live-mobile-steps.png`, `live-mobile-form-section.png`, `live-desktop-price.png`, `live-desktop-faq.png`, `live-desktop-form-section.png`, `live-home-services-card.png` — all eyeballed: nav Services-first, Concept A lockup, Get a Quote, hamburger on mobile, hero Buy buttons with correct prices, steps in the new order (pay → upload → rewrite → delivered), price panel with both Buy buttons, homepage card correct.

## NOT tested (explicit)

- **No real payment was made** and no live checkout was completed.
- **The Stripe → form redirect was not exercised end-to-end**: it fires only after a real (live) or test payment. The redirect is already set on the Stripe links (per the Stripe setup task); Mo will run the test payment himself on the TEST link to prove the full loop.
- No form submission was sent through the live page in this release check (the form's fields and upload field were verified present on the live form; the submission-to-resume@ email path was verified separately in the Zoho setup task, free-plan route: notification email without attachment, CV retrieved from Zoho Forms entries).

## Archive (Repo + OneDrive rule)

- **GitHub:** this note, the published page copy and the screenshots archived under `docs/website-project/goal/files/australian-cv-launch-2026-12-31/` — docs commit `966e3bd1b43784ddd5ba4a4bb488376336ff2cbd`, read back from GitHub (9 files present). Screenshots are stored there as JPG copies (the Git Data API helper's per-argument limit rejects the larger PNG payloads); the PNG originals are on OneDrive.
- **OneDrive:** same 9 evidence files (PNG originals) in `Business tasks/JSM Global Website/goal/files/australian-cv-launch-2026-12-31/` — verified by `rclone check --one-way`: 9 matching files, 0 differences.
