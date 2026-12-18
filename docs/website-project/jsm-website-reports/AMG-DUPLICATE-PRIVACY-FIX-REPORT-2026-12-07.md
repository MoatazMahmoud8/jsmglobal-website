# AMG Duplicate Privacy Page Fix — Report (7 Dec 2026)

**Page:** https://jsmglobal.xyz/australia-migration-guide-privacy.html (duplicate of the MigrateAU/AMG privacy policy; URL unchanged, no other file touched)
**Defect:** the duplicate still carried the OLD, pre-fix privacy text, while the canonical page https://jsmglobal.xyz/migration-privacy.html was corrected on 5 Dec 2026 (commit eaa3954). Both repo files were first confirmed byte-identical to their live pages, so the repo copy was a safe edit base.
**Deploy:** GitHub repo `MoatazMahmoud8/jsmglobal-website`, Git Data API (blob → tree → commit → ref update on `main`). Commit `68c2f1525028be10def95ab38cc818a25050672d` on parent `336981f`. Compare API: exactly one file changed, +18/−16 lines. GitHub Pages build for 68c2f15: status `built`, no error.

## What contradicted (old duplicate wording, verbatim extracts)
- §1 "Account information: Email address and display name when you create an account via Firebase Authentication (email/password or Google Sign-In)."
- §1 "Profile data: Your ANZSCO occupation code and subscription status, stored to personalise your experience."
- §1 Points calculator inputs "…not stored on our servers unless you save your profile."
- §1 "Usage analytics: Aggregated, anonymised usage data (e.g. screen views, feature usage) via Firebase Analytics…"
- §1 "Crash reports: Anonymised crash and performance data via Firebase Crashlytics."
- §2 Aria "your messages are sent to Google's Gemini API" (no server pass-through, no question cache disclosure) and "To improve app features through anonymised analytics."
- §3 Google Firebase "(Auth, Firestore, FCM, Analytics, Crashlytics)" — and no Sentry entry at all.
- §4 "Your data is stored in Google Firebase servers… encryption in transit (TLS) and at rest… each user can only access their own data." plus a bare "We do not sell, trade, or rent…" with no no-tracking / not-linked statements.
- §8 "Request deletion of your account and associated data." and "Opt out of analytics collection (via device settings)."
- §9 "We retain your account data for as long as your account is active… Anonymised analytics data may be retained for up to 26 months per Google's Analytics data retention policy."
- §10 notification of changes "via an in-app notice or email"; header "Last updated: 27 April 2026".

## What changed
Eight in-place block replacements bringing the duplicate's statements into line with the canonical corrected page (same wording): anonymous identifiers (Firebase Auth + RevenueCat, not linked to identity); on-device-only profile and points-calculator data; FCM token stored with the anonymous identifier plus topic subscriptions; Watchlist and subscription (purchase-history) records held on servers under the anonymous RevenueCat identifier; usage counters only, with the explicit statement "The app does not use Firebase Analytics"; Sentry named as the crash/performance diagnostics provider; §2 Aria messages and conversation sent through our servers to Google's Gemini API plus the anonymised server-side question cache, and free-tier limits operated from the usage counters; §3 processor list corrected (Firebase = anonymous authentication, Firestore, FCM; Sentry added); §4 storage statement plus "We do not collect your location, contacts, photos or advertising ID… the app contains no advertising or tracking technology"; §8 deletion right reworded to install data; §9 replaced with the canonical no-accounts deletion process (server records tied to the install's anonymous identifiers deleted from Firestore within 30 days of a request; Aria cache holds no asker identity); §10 "via an in-app notice"; header "Last updated: 5 December 2026" to match the canonical page.
After the edits the duplicate is byte-identical to the canonical page except its own footer self-link (`/australia-migration-guide-privacy.html` vs `/migration-privacy.html`), which is structural and was deliberately left in place.

## Live verification
Fresh cache-busted fetch of https://jsmglobal.xyz/australia-migration-guide-privacy.html after the Pages build completed: byte-identical to the deployed file (12,832 bytes). All ten checked false-claim strings are absent; all thirteen checked corrected statements are present.
