# PharmaPass Privacy Policy Fix — Report (7 Dec 2026)

**Page:** https://jsmglobal.xyz/pharmapass-privacy.html (§4 only — no other file or content touched; URL unchanged)
**Defect:** §4 described full access as a "one-off non-consumable purchase" while the app sells auto-renewing subscriptions (flagged during the 7 Dec Google Play production submission).
**Deploy:** GitHub repo `MoatazMahmoud8/jsmglobal-website`, Git Data API (blob → tree → commit → ref update on `main`), per the established path (see PRIVACY-FIX-REPORT-2026-12-05.md). Commit `4ab141599effa67ec01d3e902356f250961a9768` on parent `63e467a`. Compare API: exactly one file changed, +1/−1 lines. GitHub Pages build for 4ab1415: status `built`, no error.

## Old wording (§4, verbatim)
"Full access is a one-off non-consumable purchase processed by Google Play or the Apple App Store through RevenueCat. JSM Global does not receive your full payment-card details. Store accounts, receipts, tax records, and payment processing are governed by the relevant store and RevenueCat privacy terms."

## New wording (§4, verbatim)
"Full access is provided through auto-renewing subscriptions — Premium Monthly (billed monthly) and Exam Pass (billed every 3 months) — processed by Google Play or the Apple App Store through RevenueCat. Your subscription renews automatically unless cancelled, and renewals, cancellations, and refunds are managed through your Google Play or Apple App Store account. JSM Global does not receive your full payment-card details. Store accounts, receipts, tax records, and payment processing are governed by the relevant store and RevenueCat privacy terms."

## Whole-document check
The old §4 sentence was the only purchase-model description in the policy (grep: one-off / non-consumable / lifetime / purchase / subscription / renew). §2's "A cached indication that full access was unlocked" describes local cached state, not the purchase model — left unchanged.

## Live verification
Fresh crawl of the live URL (cache-busting query, crawled 2026-12-07 10:25 UTC, after the deploy) serves the new §4 wording; "one-off non-consumable" is absent; all other sections render unchanged. (The plain-URL fetch initially returned the fetcher's pre-deploy cached crawl — the same caveat recorded on 5 Dec; the fresh crawl closes the loop.)

## ⚠️ Flagged, not touched (outside this task's scope)
`pharmapass-terms.html` §5 ("Full Access Purchase") on `main` carries the SAME false wording: "The app offers a one-off non-consumable full-access purchase displayed as a fixed price (currently indicated in the …". It needs the same correction — parent/Mo to commission.
