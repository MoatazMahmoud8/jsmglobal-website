# FINAL BUILD SPEC — australian-cv.html redesign (consensus of 5 teams, 2 loops)

## Loop results
- Loop 1: five concepts — T1 Editorial "The Typeset Document", T2 Product "Quiet Ledger", T3 Brand "The JSM Ledger", T4 Mobile "One Thumb, Three Answers", T5 Type "The Typeset Tariff".
- Loop 2 winner votes: **T1 Editorial — 3 votes** (reviewers T1, T2, T4); T2 — 2 votes (reviewers T3, T5).
- Aggregate scores /250: T1 = 207, T2 = 206, T3 = 195, T5 = 191, T4 = 167. Near-tie at the top → winner is T1's system with T2/T5's discipline grafted in (closed scales, 700 weight cap, tariff closing rule).

## The built design — "The Typeset Document", as amended by cross-review
- **All-light body** (T1): paper #F6F9FB / white alternating sections; navy lives in the fixed nav/footer and in ink, rules and buttons. No dark panels, no gradients, no glows, no shadows, no pills, no centred text anywhere between nav and footer.
- **Folio section heads** (T1, renumbered per T1-review kill): hairline + 40×3px turquoise segment + folio label (`01 — WHAT YOU GET` … `05 — START HERE`, existing eyebrow words) + H2. Identical in all five sections.
- **Hero** (white, left-aligned): plain-text kicker (no pill), H1 44px/700 with NO highlighted word, sub, delivery line, two identical navy buttons, trust line. Desktop right column: a ruled **contents index** (01–05, the sections' own H2 wordings, anchor links) — the document motif without any invented copy. Mobile: contents hidden, buttons full-width stacked.
- **Double rule** (T1 signature): real 7px block (3px #081F4C bar + 3px gap + 1px bar), exactly twice — under the hero and above the footer.
- **Packages** (T1 ledger + kills applied): one white block, 1px border, **2px #081F4C brand top rule** (T3 device, grafted by T1/T4 reviews), two columns split by a hairline; feature lists are solid-hairline ruled rows — dotted leaders KILLED (3 reviews), checkmarks gone, NO turquoise marker on the A$179 column (killed by 2 reviews — packages treated identically). Honest expectations: footnote block under a 2px #081F4C rule, label column + text column (T1 + T5 graft).
- **Steps**: numbered index rows (96px numeral column / title / body), numerals 30px/700 navy tabular — no circles.
- **Price**: tariff ledger (T5/T3 graft): label left, tabular figure right (32px/700), "incl. GST" caption under each figure in #52677F, **2px ink closing rule** under the rows (T5 signature), then the fixed paragraph + both buttons.
- **FAQ**: unboxed hairline list, native <details>, +/− glyph only — turquoise open-state border KILLED (2 reviews). Answers 16px (T3 compliance kill of 14px).
- **Form**: white frame, 2px #081F4C top rule, tight mobile padding (16px/12px, T4 graft), ≥48px fallback-link tap area, exact Zoho iframe untouched. In-frame invented folio line KILLED (T1-review).
- **Specimen CV sheet: KILLED entirely** (T2-review kill #1, T3 fatal flaw, T1-review kills on its shadow + fake text, T4 kill-switch). No placeholder content anywhere.
- **Sticky mobile bar: KILLED** (fatal in 3 reviews: JS-dependent, reads as ad/cookie banner). T4's *rules* survive instead: viewport budget for the hero, button always last in its block, identical buttons everywhere.
- **Type discipline** (T2/T5 grafts): weights capped at **700** (winner's 800s killed by 2 reviews); closed size list 12/14/15/16/17/18/19/20/24/25/30/32/33/44; closed spacing list 4/8/12/14/16/20/24/28/32/36/40/48/56/64/96; body 16px everywhere.
- **Colour discipline** (T3 token lock): turquoise #00C4A7 (the site's existing hex — T3-review killed the second teal #00AEA7) appears ONLY as the folio segment (once per section) and focus outlines; links/accents on light are #065F4D; #7186A0 BANNED (captions use #52677F, ≥4.6:1); amber deleted; buttons are navy #0E2242 fill on light — never turquoise.
- **JS**: scroll-reveal and hero fadeUp animations DELETED (content simply present, print-like); only the fixed nav-toggle script remains.
- Header, footer, head/meta, JSON-LD, all copy, prices, Stripe hrefs and the Zoho embed are byte-preserved from the live page.
