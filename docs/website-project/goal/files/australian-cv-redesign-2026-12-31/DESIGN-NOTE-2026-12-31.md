# Australian CV Rewrite page — Redesign note (31 Dec 2026)

**Trigger:** Mo saw the launched page and said the design was totally bad («الديزاين سئ تماما»).
**Scope:** visual design only. Copy, prices (A$99 / A$179 incl. GST), both live Stripe links, the Zoho form embed + fallback link, flow order, honest-expectations line, JSON-LD, OG/meta, header/footer — all frozen and verified unchanged after the redesign.
**Published:** commit `1b2fb1ce52e94833644af5d6d2eaf983c59a8d5a` on `MoatazMahmoud8/jsmglobal-website` main (single file: australian-cv.html). Live md5 matches the built file: `b9cba512b97d571730568b2afef0f56b`.

## Process — Mo's standing UI rule (≥5 teams, iterative cross-review)

### Loop 1 — five concepts (`teams/loop1-*.md`)
- T1 Editorial — "The Typeset Document"; T2 Product — "Quiet Ledger"; T3 Brand — "The JSM Ledger"; T4 Mobile — "One Thumb, Three Answers"; T5 Type — "The Typeset Tariff".

### Loop 2 — cross-review (`teams/loop2-*.md`, scores /250)
- **Winner: T1 Editorial, 207** (votes from T1/T2/T4); runner-up T2, 206; T3 195; T5 191; T4 167.
- Merged into `FINAL-SPEC.md`. Killed by consensus and NOT reintroduced: specimen CV sheet (fake-CV risk), T4 sticky mobile bar (reads as ad banner), dotted leader lines, turquoise package/FAQ markers, dark hero, centred price block, weights above 700, #7186A0 text, scroll-reveal JS.

### The built design — "The Typeset Document"
All-light body (paper #F6F9FB / white alternating; navy only in nav/footer, ink, rules, buttons). Folio section heads `01–05` with a 40×3px turquoise segment; double rule exactly twice (under hero, above footer); packages as one ledger block with a 2px #081F4C top rule and baseline-aligned buy buttons; honest expectations as a footnote block; steps as a numbered index; price as a tariff (label left, tabular figure right, "incl. GST" caption under the figure, 2px ink closing rule); FAQ as an unboxed hairline list with native `<details>`; form in a 2px-top-rule frame. Body turquoise rationed to folio segments + focus outlines; text links on light are #065F4D (verified in CSS — Loop 3's "teal drift" query resolved: contents numerals, FAQ glyphs and kicker all use #065F4D, not #00C4A7).

### Loop 3 — visual re-review of the built draft (`teams/loop3-*.md`)
All three reviewers returned **fix-first**. Defects found, fixed, and re-measured:
1. Desktop §03 Price / §04 FAQ / §05 Form sat in a ~62% column with a dead right void → all sections now one measure (measured: ledger, tariff, FAQ, form, steps all 1132px at the same left edge).
2. Package buy buttons not on a shared baseline (desktop) and mismatched on mobile → desktop buttons measured at identical top/bottom; mobile buttons identical size (hero 358×52, ledger 316×52 at 390px; 328×52 / 286×68 at 360px).
3. Steps body pushed past mid-page → columns tightened to 96px numeral / 260px title / body (body now starts at x=478 of 1132).
4. Stray short rule above "Last updated" (a third rule motif) → deleted.
5. Mobile price: "incl. GST" inline beside the figure and rows stacked → tariff row kept at mobile widths (label left, figure right), caption under the figure.
6. Form fallback link was a plain inline link → now a 48px tap block.
7. "See how it works" link orphaned its last word → `white-space: nowrap`.

## Verification (live bytes, after publish)
- https://jsmglobal.xyz/australian-cv.html returns 200; md5 of live bytes = md5 of built file.
- Zero horizontal overflow at 360 / 390 / 412 / 430px; first buy button at 560px scroll on a 390×844 phone; H1 = 2 lines on mobile.
- Stripe links present ×3 each in the DOM; both live links return 200; Zoho form URL returns 200; iframe src byte-identical to the pre-redesign embed.
- Text diff vs the old page: only the kicker's CSS uppercase, the contents-index lines, folio numbers, step numerals (1→01) and the price block re-set as the tariff using the JSON-LD offer names — every other word identical.
- Screenshots rendered from live bytes: `shots/live-mobile-390.png`, `shots/live-desktop.png`, `shots/live-desktop-hero.png`.
- Caveat: the sandbox headless browser cannot egress, so in the screenshots the Zoho iframe renders empty and the webfont falls back — the iframe tag is byte-identical to the working live one and the form URL itself returns 200. No real payment was made as part of this redesign.
