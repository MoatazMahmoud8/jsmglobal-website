# Loop 3 — Team 4 (Mobile UX & Conversion) visual re-review

## 1. Verdict
**Fix-first** — mobile flow, hero budget (first buy at 560px) and zero overflow all pass, but one button defect breaks the grafted identical-buttons rule; it's a CSS-only fix.

## 2. Remaining mobile defects
- **§01 Packages — buttons not identical/full-width on mobile:** the A$99 column's button is content-width (~⅔ of the card, single line) while the A$179 button is near-full-width and wraps to two lines — different widths and heights in the same block, smaller tap target on the cheaper package. Fix: at ≤430px make both package buttons `display:block; width:100%` (same as hero/price buttons), min-height ≥48px.
- **§05 Form — fallback link not visibly a ≥48px tap area:** "Open the upload form" renders as a plain inline text link wrapping across two lines at the frame's foot, not a padded block. Fix: `display:inline-block; min-height:48px; padding:14px 0` on the fallback link. (Empty frame itself ignored — sandbox Zoho/proxy failure, per brief.)

## 3. Drift from final spec
- **§03 Price tariff stacks on mobile:** label sits above the figure (figure left, below) instead of the spec's label-left / tabular-figure-right ledger row; desktop honours it, mobile doesn't, and stacking doubles the section's height. Fix: keep the row layout at 390px (label flex-left, figure right) — both labels fit beside A$99/A$179 at this width.
- Everything else matches: folio heads identical ×5, double rule exactly twice, no sticky bar, no specimen sheet, contents index hidden on mobile, steps' numeral column intact, FAQ rows full-width tappable, form frame padding tight.
