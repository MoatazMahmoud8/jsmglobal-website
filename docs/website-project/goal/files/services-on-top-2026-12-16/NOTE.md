# Services on top — published live 16 Dec 2026

**Commit:** `878226e6ff0941feb8b6a8f05aa21afaf8bed33b` on `MoatazMahmoud8/jsmglobal-website` main (parent `f5b5ec6`, tonight's services launch). GitHub Pages build: **built**. 6 files changed.

## What changed
- **Homepage order:** Hero → **Services** → Our Apps → Our Standards → About. The `#services` section ("Services for Australian businesses") was moved directly under the hero, content unchanged. The `padding-top:0` spacing treatment moved from `#services` to `#apps` so stacked spacing is identical to before.
- **Nav order:** "Services" is now the FIRST link in `.nav-links` (immediately after the brand) on all 6 standard-nav pages: index (`#services`), contact, cyber-security, bundles, digital-products, ndis-budget-tracker (`/#services`). All hrefs unchanged; all links preserved (pre-existing duplicate "Our Apps" entries on some inner pages were left as-is — not part of this task).

## Verification (on live-served bytes)
- All 6 published files re-fetched from jsmglobal.xyz — **md5-identical** to the published versions.
- DOM order on live homepage confirmed by render: hero, services, apps, standards, about. Nav order confirmed: Services, Our Apps, Digital Products, Cyber Security, Our Standards, About, Contact, Get a Quote.
- Overflow scan (clientWidth reference) on homepage + cyber-security at 360/390/412/430: `scrollWidth == clientWidth` everywhere; only flagged elements are the cyber page's off-screen-left anti-spam honeypot (by design). Header with "Get a Quote" fits at 360px.
- Anchor check: `#services` landing puts the section heading at 176px (desktop) / 140px (mobile) from viewport top — clear of the sticky bar; tonight's `scroll-padding-top: 84px` untouched.
- Screenshots rendered from the md5-verified live bytes (VM Chromium cannot tunnel to the live site through the egress proxy — same caveat as today's earlier releases; all HTML/md5 checks ran against the live site directly).
- Privacy/Terms content and URLs untouched (not in the change set). No personal name in the change set.

## Screenshots
- `live-home-desktop-hero-services.png` — desktop: nav starts with Services; hero directly followed by the Services section
- `live-home-360-top.png` — homepage at 360px (header fit)
- `live-home-360-services.png` — Services section at 360px after the anchor jump (heading clear of the sticky bar)
- `pre-*` — identical pre-publish renders; `live-checks.json` / `pre-checks.json` — scan data
