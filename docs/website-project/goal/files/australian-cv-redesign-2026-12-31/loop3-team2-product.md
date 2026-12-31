# Loop 3 — Team 2 (Premium Product / SaaS restraint): visual re-review

**Verdict: FIX-FIRST** — the system holds (folio heads, double rules, ruled rows, no specimen/sticky bar), but the price block and three polish defects break the ledger neatness Mo will judge it by.

## Defects (fix before ship)

1. **§03 Price — tariff ledger collapses on mobile + shrinks on desktop.** Mobile 390: figures sit left, stacked under their labels, with "incl. GST" inline beside them — not label-left / figure-right tabular, caption not under the figure as spec'd. Desktop: the ledger box, FAQ and form all stop at ~60% width while Packages/Steps run full width, leaving a dead right void and a ragged container edge. Fix: keep figure right-aligned on one row at 390 too, caption under it right-aligned; make Price/FAQ/Form the same container width as Packages/Steps (or narrow all sections to one measure — one only).
2. **§01 Packages (desktop) — buy buttons not on a shared baseline.** The A$99 column's button follows its shorter copy and floats above the A$179 button. Fix: columns as flex columns, `margin-top:auto` on both buttons so both sit on the block's bottom padding line (on-scale 32px).
3. **§05 Form — stray rule above "Last updated".** A short ~40px black segment sits alone above the date line on both viewports — reads as a leftover hr / broken folio segment, and it is a third rule device the spec never called for (double rule = exactly twice: under hero, above footer). Fix: delete it; date line in #52677F with plain 16px space above.
4. **Hero — buttons not identical, trust line orphans.** Mobile: the A$179 button wraps to two centred lines and stands taller than the one-line A$99 button; desktop + mobile: "See how it works." breaks with "works." alone on line two. Fix: equal fixed button height, label set to fit one line at 390 (shorten to the price section's own "Buy the A$179 package" wording pattern if needed); put a no-break on the trust-line link so it wraps as one unit.

## Spec drift / scale audit

- **Turquoise lock — verify in CSS:** contents-index numerals (01–05), FAQ + glyphs and the hero kicker all render teal-green. If any is #00C4A7 it breaches the lock (turquoise = folio segment + focus only); they must be #065F4D. Visually indistinguishable in fallback type — check the source, don't ship on the screenshot.
- **Off-scale spots visible:** mobile price figure-to-label gap and the loose space below the pre-footer double rule look off the closed 4/8/12/14/16/20/24/28/32/36/40/48/56/64/96 spacing scale (form/date gap especially); no off-scale type size is visible — H1, step numerals (30) and price figures (32) read on-scale, weights read ≤700.
- Everything else conforms: no centred body text, no pills/shadows/gradients in the body, dotted leaders and turquoise package marker absent, FAQ answers' glyph-only +/−, honest-expectations label/text columns intact. Font and empty Zoho frame not judged (sandbox proxy).
