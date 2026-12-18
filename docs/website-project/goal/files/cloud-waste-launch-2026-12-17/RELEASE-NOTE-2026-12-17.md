# Cloud Waste Fix Sprint — Launch Release Note (17 Dec 2026)

**Live URL:** https://jsmglobal.xyz/cloud-waste-fix-sprint.html
**Repo:** MoatazMahmoud8/jsmglobal-website (main)
**Commit:** `1d14d24b81a769ef7da8029f1f5e749db2c1a175` (parent `92f6c0b`)
**Source copy:** `~/workspace/marketing/cloud-waste/service-page-draft.md` — built faithfully; substance, the A$1,999 incl. GST price, the mailto CTA to support@jsmglobal.xyz, and the FAQ line "led by an AWS certified engineer" all as written in the draft. No personal name anywhere in the copy (role wording only).

## What shipped (5 files in the commit)
1. **cloud-waste-fix-sprint.html** (new) — mirrors ai-visibility-audit.html's structure/CSS: current header/nav (Services first), Concept A logo lockup, Get a Quote CTA, hamburger mobile menu, scroll-padding-top, favicon set, footer, reduced-motion + reveal scripts.
   - Search/AI findability: search-intent `<title>` ("Cloud Waste Fix Sprint — Cut AWS & Azure Cloud Costs | JSM Global"), meta description targeting AWS/Azure cloud cost waste for Australian SMBs, OG/Twitter tags, canonical.
   - JSON-LD @graph: Organization, Service (offer price **1999 AUD**, provider JSM Global Pty Ltd), **FAQPage built from the page's own 5 FAQs**, BreadcrumbList — validated as parseable JSON in the live bytes.
   - H2s phrased as buyer questions: "Who is the Cloud Waste Fix Sprint for?", "How does the access work — and why is it safe?", "How does the sprint work?", "What do we never do?", "How much does it cost?", "Common questions".
   - Full draft body: Flexera 27% intro, who-it's-for honesty paragraph, read-only access detail (AWS IAM AWSBillingReadOnlyAccess / Azure Cost Management Reader + Entra guest footnote + support-ticket footnote), 3 steps, payment-unlocks list, deletion protocol, access/approval/how-fixes-run/what-if panels, never-do list, price section, 5 FAQs, Get started CTA (mailto).
2. **index.html** — 4th card added to the homepage Services grid, consistent with the existing three: "Cloud Waste Fix Sprint", price line "A$1,999 fixed (incl. GST)", CTA "See how the sprint works →" → cloud-waste-fix-sprint.html. Eyeballed in render (see live-home-services-card.png).
3. **cyber-security.html** — one natural internal link added at the end of the AWS Cloud Solutions card: "Already running on AWS or Azure and paying for cloud you don't use? See our Cloud Waste Fix Sprint." Nothing else changed on the page.
4. **sitemap.xml + sitemap2.xml** — new URL added to BOTH (lastmod 2026-12-17, priority 0.8); both still valid XML and identical to each other.

Privacy/Terms content and URLs untouched (no privacy/terms file in the commit).

## Verification (all against the live site)
- GitHub Pages build for the commit: **built**; main branch head read back = the commit above.
- Live bytes of the new page, homepage, and cyber page fetched from jsmglobal.xyz: **md5-identical** to the published files.
- In live bytes: "A$1,999" ×7, "including GST" ×3, mailto:support@jsmglobal.xyz ×3, FAQ questions present, JSON-LD parses (Organization/Service/FAQPage/BreadcrumbList), canonical present.
- Homepage live bytes contain the new card + link; the new page URL returns **HTTP 200**; live sitemap contains the new URL.
- Overflow check on the new page (clientWidth method, headless Chromium): widths 360/390/412/430 → **scrollWidth == clientWidth, 0 offending elements** at every width.
- Screenshots rendered from the md5-verified live bytes (the VM's headless browser cannot egress to the live URL directly — same caveat as previous releases; layout/colours/content are the live page's own): `live-desktop-hero.png`, `live-mobile-390.png`, `live-home-services-card.png` — all eyeballed: nav Services-first, logo lockup, Get a Quote, hamburger on mobile, hero price line and mailto CTA all correct.
