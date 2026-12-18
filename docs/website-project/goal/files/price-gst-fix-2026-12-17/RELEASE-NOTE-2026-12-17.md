# AI Visibility Audit price — GST wording fix, published live 17 Dec 2026

**Mo's decision (17 Dec 2026):** the audit price is A$590 **plus** GST, displayed everywhere as **A$649 incl. GST**.

**Commit:** `92f6c0b7a479ffb998fefb564f2e1d962d332d30` on `MoatazMahmoud8/jsmglobal-website` main (parent `ddd188d`). GitHub Pages build: **built**. 3 files changed, 11 price mentions updated. No other prices touched. Privacy/Terms content and URLs untouched.

## Exact changes

### index.html (1)
- L1536 — Services card price: `A$590 one-off — no subscription` → `A$649 one-off (incl. GST) — no subscription`

### contact.html (1)
- L231 — enquiry-category description: `the A$590 audit of how AI platforms describe your business` → `the A$649 (incl. GST) audit of how AI platforms describe your business`

### ai-visibility-audit.html (9)
- L8 — meta description: `One-off audit, A$590, written report…` → `One-off audit, A$649 incl. GST, written report…`
- L10 — og:description: same change
- L21 — twitter:description: same change
- L385 — JSON-LD Offer: `"price": "590"` → `"price": "649"`
- L447 — hero price line: `A$590 one-off. No subscription. No lock-in.…` → `A$649 one-off (incl. GST). No subscription. No lock-in.…`
- L461 — `what the A$590 covers` → `what the A$649 covers`
- L539 — pricing section: `<strong>A$590 one-off.</strong>` → `<strong>A$649 one-off (incl. GST).</strong>`
- L563 — FAQ answer: `one-off fee of A$590.` → `one-off fee of A$649 incl. GST.`
- L594 — closing CTA band: `A$590 one-off, no subscription.` → `A$649 one-off (incl. GST), no subscription.`

## Staged split check
Searched the whole repo for the staged split (A$190 + A$400) and any stage/staged pricing: **no such split exists anywhere on the site** — the price only ever appeared as the single A$590 figure. Nothing to update there.

## Verification (on live-served bytes)
- All 3 changed pages re-fetched from jsmglobal.xyz — **md5-identical** to the published versions.
- `590` count on the live index / audit / contact pages: **0 / 0 / 0** (repo-wide text search also 0).
- New price text confirmed present on live pages (hero line, services card, meta/OG/Twitter descriptions, JSON-LD).
- Overflow scan (clientWidth method) on all 3 changed pages at 360/390/412/430: `scrollWidth == clientWidth`, zero off-screen elements everywhere.
- Screenshots rendered from the md5-verified live bytes (same VM-render caveat as the 16 Dec releases: fallback sans font, layout/colours/content are the site's own):
  - `live-home-services-card.png` — homepage Services cards; AI Visibility Audit card shows "A$649 one-off (incl. GST) — no subscription"
  - `live-audit-hero-price.png` — audit page hero: "A$649 one-off (incl. GST). No subscription. No lock-in."
