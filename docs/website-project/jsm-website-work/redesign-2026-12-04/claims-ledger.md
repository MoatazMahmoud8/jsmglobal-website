# JSM Global website redesign — claims evidence ledger (checked Fri 4 Dec 2026)

## Verified today
- ACE Google Play (live page fetched 4 Dec 2026): live, paid; description states 496 practice
  questions, 25 mock exams, based on "Our Common Bond", not government-affiliated.
- ACE Google Play rating: NONE. AppBrain (package xyz.jsmglobal.ace): "The app has no
  ratings yet", 0 reviews, 50+ downloads. → No star figure may be quoted.
- ACE App Store AU (live page fetched 4 Dec 2026): live, A$9.99, seller JSM GLOBAL PTY LTD;
  Ratings & Reviews section: "This app hasn't received enough ratings or reviews to display
  an overview." → No rating exists to quote.
- ACE AU price A$9.99 on both stores (App Store page today; Play Console read 3 Dec 2026).
- PharmaPass AU: 422 questions, 422/422 clinically audited Dec 2026 (workspace audit record);
  pricing approved by Mo 4 Dec 2026: A$19.99/month, A$44.99/3 months; internal testing only,
  NOT publicly launched → no store buttons, no rating.
- Forklift: finished app, never launched, no store listing, $0 sales (team verdict 4 Dec 2026)
  → "Coming soon", no store buttons, no rating, no question count quoted (unverified).
- MigrateAU: no live store listing found (search 4 Dec 2026); being rebuilt per Mo's order
  4 Dec 2026 around an aggregated migration database with government-change alerts
  → "In development", no store buttons, no rating. Must carry general-information /
  not-a-migration-agent framing.

## Banned from copy (would be false or unverifiable)
- Any star rating, review count, testimonial, "loved by users" claim for any product.
- ACE "500+ questions" (old site) → use 496. ACE "FREE" (old site) → it is a paid app.
- PharmaPass "120 questions" (old site) → use 422.
- Any "guaranteed pass" wording (banned by Mo, 3 Dec 2026).
- Any government affiliation implication. OPRA® acknowledgement line required near PharmaPass.

## Broken links / functions found on the old site (4 Dec 2026 crawl)
1. index: ACE "Download App" button href="#" (dead main CTA).
2. index: nav "Support Us" → support.html (404, page does not exist).
3. index: footer About/Mission/Support + bottom Privacy/Terms href="#" ×7.
4. index: footer Forklift Privacy/Terms + MigrateAU Privacy hrefs contain literal
   backslashes (malformed: href=\"/forklift-privacy.html\") → broken.
5. index: Forklift & PharmaPass primary buttons link to GitHub repos (one private → 404;
   unprofessional for a corporate site).
6. index: MigrateAU button href="#" dressed as a store button.
7. contact: 8 × href="#" (About, Mission, FAQ, bottom Privacy/Terms).
8. contact: form wired to EmailJS placeholders YOUR_PUBLIC_KEY / YOUR_SERVICE_ID /
   YOUR_TEMPLATE_ID — the form could never send a message.
9. get/: href="#" placeholders are JS-wired to real store URLs (functional); og copy said
   "519 questions" → corrected to 496 to match the audited bank and the live Play listing.

## Post-audit additions (4 Dec 2026, closing the audit's traceability flags)
- PharmaPass "timed 120-question mock exams": source — approved ANDROID-LISTING-DRAFT.md
  ("Full mock exams: timed 120-question papers in the real exam format"); the OPRA exam
  itself is 120 questions per the APC Exam Guide.
- PharmaPass "Free to start — 50 questions included": source — PRICING-PROPOSAL.md as
  approved by Mo 4 Dec 2026 ("Free tier: keep exactly as built — 50 free questions,
  372 locked").
- Independent audit (separate agent, live checks): OVERALL PASS — see AUDIT.md in this folder.
- Note: migration-privacy.html remains live and unchanged but unlinked from the new pages,
  exactly as on the old site (the footer links australia-migration-guide-privacy.html).
  Both MigrateAU privacy URLs stay reachable for whichever app build references them.
