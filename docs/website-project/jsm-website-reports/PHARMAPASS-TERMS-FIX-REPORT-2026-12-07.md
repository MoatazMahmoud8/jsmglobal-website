# PharmaPass Terms Fix — Report (7 Dec 2026)

**Page:** https://jsmglobal.xyz/pharmapass-terms.html (§5 only — no other file or content touched; URL unchanged)
**Defect:** §5 "Full Access Purchase" described a "one-off non-consumable full-access purchase" — the same false wording the privacy-policy fix (same day) flagged. The app sells auto-renewing subscriptions.
**Deploy:** GitHub repo `MoatazMahmoud8/jsmglobal-website`, Git Data API (blob → tree → commit → ref update on `main`), same proven path as the privacy fix. Commit `336981fbe4d3bf8b6dfe52d0c6a19f4ea0884842` on parent `4ab1415` (the privacy-fix commit). Compare API: exactly one file changed, +1/−1 lines. GitHub Pages build for 336981f: status `built`, no error. Repo content at `main` verified byte-identical to the fixed file (blob `29b08aad08513fa0b24eebcb64fb02eab362104b`).

## Old wording (§5, verbatim)
Heading: "5. Full Access Purchase"
"The app offers a one-off non-consumable full-access purchase displayed as a fixed price (currently indicated in the app). Payment is processed by Google Play or Apple App Store through the applicable store and RevenueCat. Store-specific purchase, cancellation, refund, tax, and consumer rules apply."
"Restore Purchase is available where supported. A purchase is associated with the relevant store account and may require the same account to restore."

## New wording (§5, verbatim)
Heading: "5. Full Access Subscriptions"
"Full access is provided through auto-renewing subscriptions — Premium Monthly (billed monthly) and Exam Pass (billed every 3 months). Prices are displayed in the app and may vary by store and region. Your subscription renews automatically unless cancelled, and renewals, cancellations, and refunds are managed through your Google Play or Apple App Store account. Payment is processed by Google Play or the Apple App Store through RevenueCat. Store-specific purchase, cancellation, refund, tax, and consumer rules apply."
"Restore Purchase is available where supported. A subscription is associated with the relevant store account and may require the same account to restore."

(Mirrors the new privacy-policy §4 language; the only other change is "A purchase" → "A subscription" in the restore paragraph, part of the same correction.)

## Whole-document check
The §5 passage was the only purchase-model description in the terms (grep: one-off / non-consumable / lifetime / fixed price — §5 only). §4's "bypass purchase controls" and §7's "store purchases … require connectivity" describe controls/connectivity, not the purchase model — left unchanged.

## Live verification
Fresh cache-busted crawl of the live URL (crawled 2026-12-07 10:27 UTC, after the Pages build) serves the new §5 wording and heading; "one-off non-consumable" and "fixed price" are absent; all other sections render unchanged.
