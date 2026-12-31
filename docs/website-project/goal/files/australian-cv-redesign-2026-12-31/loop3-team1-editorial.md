# Loop 3 — Team 1 Editorial / Print: visual re-review of built "The Typeset Document"

## 1. Verdict
**Fix-first** — the typeset system survives the build intact, but the desktop grid collapses in the back half and Mo will read it as unfinished.

## 2. Defects that would make Mo reject it
1. **Desktop §03 Price / §04 FAQ / §05 Form — broken measure:** all three blocks sit in a narrow (~62%) left column with a large empty right void, while §01 Packages and §02 Steps run full width. Fix: extend Price ledger, FAQ list and Form frame to the same full content width as §01/§02 (or set every section to one consistent measure) — no section may end mid-page.
2. **Desktop §01 Packages — buttons not on a shared baseline:** the A$99 column's Buy button sits visibly higher than the A$179 column's, with dead space under the left column's copy. Fix: equal-height columns with buttons pinned to the bottom edge so both buttons align on one line.
3. **Desktop §02 Steps — dead middle column:** numeral / title / body are spread so far apart the body starts past mid-page, leaving a wide empty gutter between title and text. Fix: tighten to spec columns (96px numeral, title ~260px, body filling the remainder) so each row reads as one line of a document.

## 3. Drift from FINAL-SPEC
- **Extra rule above "Last updated" (§05, both viewports):** a short ~32px black rule sits above the date line, in addition to the two sanctioned double rules (under hero, above footer). Spec allows the double rule exactly twice and no other rule motif — delete the stray rule.
- **Mobile §03 Price:** "incl. GST" renders inline beside the figure ("A$99 incl. GST" on one line); spec requires the caption *under* each figure in #52677F, as desktop correctly does. Stack it under on mobile too.
- Otherwise faithful: folios correctly 01–05, dotted leaders / specimen sheet / sticky bar / turquoise package & FAQ markers all absent, weights visibly ≤700, #081F4C 2px top rules present on Packages, Price closing rule and Form, captions in muted slate not banned #7186A0, contents index (desktop only) uses the sections' own H2 wordings.

_Ignored per brief: fallback font rendering and the empty Zoho iframe (sandbox proxy failure)._
