# MigrateAU Privacy Policy Fix — Report (5 Dec 2026)

**Page:** https://jsmglobal.xyz/migration-privacy.html (`migration-privacy.html` only — no other site file touched)
**Source of truth:** `~/workspace/migrate-au/P3-DATA-PRACTICES-SUMMARY.md` (G1–G6) + `PRIVACY-DECLARATIONS-PACK.md`
**Deploy:** Git Data API (git transport fails with this token, per the GitHub connector doc) — blob → tree → commit → ref update on `main`.
**Deploy commit:** `eaa395492a5d885959fa88643f9a488e7543f803` (parent `03483bcd747bd1325af3a7a247ef5220e6c09eb5`)
**GitHub Pages build:** status `built` for commit eaa3954, no error. Repo content at `main` verified byte-identical to the fixed file (blob `990923df90a07e02ee6e42ad6c0c46e2363a6035`).

## ⚠️ Race with a parallel fix — read this
While this task ran, another process pushed commit `03483bc` to `main` with the same title/purpose ("Fix MigrateAU privacy policy … P3 gaps G1-G6"). The two versions were diffed item-by-item after deployment:

- Both versions fix G1–G6 correctly in substance; nothing in the parallel version contradicts the P3 table.
- The deployed version (eaa3954) additionally declares, per the declarations pack: FCM topic subscriptions, no location/contacts/photos/advertising ID, no sharing with third parties for advertising, and no advertising or tracking technology — statements the parallel version did not include.
- The parallel version had two extra details not carried over: a §8 bullet about disabling push notifications (already covered by the page's §5) and a §9 sentence that cached Aria Q&As "may be retained as general reference content" (the deployed §2 discloses the cache and that it records no asker identity). Neither omission makes the deployed page false.

## Changes per G-item (deployed version)
- **G1 (§1):** "Account information: email/display name via Firebase Auth (email/password or Google Sign-In)" deleted. Replaced with "Anonymous identifiers": no user accounts; no name/email/phone collected; anonymous Firebase + RevenueCat IDs created automatically, not linked to identity.
- **G2 (§1, §2, §3):** "Usage analytics via Firebase Analytics" replaced with "Usage counters" (monthly counts of points calculations, Aria messages, PDF exports, ANZSCO searches; counts only, content not stored; page states the app does not use Firebase Analytics). §2 analytics line replaced with free-tier-limits line. §3 Firebase list now reads "(anonymous authentication, Firestore database, Firebase Cloud Messaging)".
- **G3 (§1, §3):** Crashlytics removed everywhere; crash/performance reporting is **Sentry** (configured to not include personal data; device/OS/app-version context), with Sentry added to §3 with its privacy link (https://sentry.io/privacy/).
- **G4 (§1):** Profile (occupation, states, journey stage) + journey-tracker entries + points-calculator inputs are now stated as stored **only on the device**, never sent to servers — saved profile included; the old "unless you save your profile" implication is gone.
- **G5 (§2):** Aria bullet now discloses the server-side cache: questions kept in simplified text form (lowercased, punctuation removed) with their answers so repeat questions answer instantly; the cache does not record who asked.
- **G6 (§9):** "Delete your account … removed within 30 days" + the 26-month Google Analytics retention line replaced: no accounts exist; on email request (via §8 contact) server records tied to the install's anonymous IDs are deleted from Firestore within 30 days.
- **G7 (§7/§8):** Kept in substance; §8 "account" wording corrected to "data held in connection with your app install"; the "opt out of analytics" bullet removed (no analytics exists).
- **Also declared (per pack):** FCM push token stored server-side with the anonymous Firebase ID + FCM topic subscriptions (§1); Firestore watchlist/preferences (§1); RevenueCat anonymous ID + subscription state (plan/trial/renewal), no card details (§1); §4 now states no location/contacts/photos/advertising ID, nothing shared for advertising, no advertising or tracking technology. §10 "or email" notification wording removed (no email channel exists). "Last updated" set to 5 December 2026. Structure, URL, contact email (JSMglobalAU@gmail.com — matches pack §2 deletion contact) and boilerplate unchanged.

## Verification
- Deployed file greps clean for: Crashlytics, Google Sign-In, email/password, "26 months", "delete your account", "unless you save your profile", "Opt out of analytics" → **zero hits**. Sentry present in §1 + §3. HTML tag balance OK.
- Compare API for eaa3954: exactly **one file changed** (`migration-privacy.html`, +16/−18 vs parent).
- Live-fetch caveat: the text fetcher (`browser.open`) kept returning its cached crawl timestamped 2026-12-05 14:46 UTC — **before** the deploy (Pages build updated 14:51:51 UTC) — across four attempts over ~15 minutes. The Pages build record + byte-identical repo content confirm what is served; a fresh live-browser load is still worth one glance to close the loop.

## Flagged, not touched (per task rules — other files frozen)
- `australia-migration-guide-privacy.html` on `main` carries the **same old, false text** as the pre-fix migration page (differs from it only in its footer self-link). Store listings point at `/migration-privacy.html`, but the duplicate URL still contradicts the shipped app. It was left untouched under the "do not touch other files" rule — Mo/parent should decide whether to apply the same fix there.
- The local clone `~/workspace/jsm-website/website-repo` is still on the stale `security-cleanup` branch; it was NOT used as the edit base (remote `main` was). The live page's base also still uses JSMglobalAU@gmail.com (not the local branch's support@jsmglobal.xyz) — left as-is, consistent with the declarations pack.
