# JSM Global Website — Fix Report (branch `security-cleanup`)

**Date:** 2 Dec 2026 · **Repo:** `MoatazMahmoud8/jsmglobal-website` only
**Status:** all fixes committed locally on branch `security-cleanup` (6 commits). **Push failed** — no GitHub credentials in this environment (`could not read Username for 'https://github.com'`). Mo pushes with `git push origin security-cleanup` from his machine.

## Landing-repo safety diff (done before Mo deletes `jsmglobal-landing`)

**Nothing unique exists in the landing repo. Mo can delete it with confidence.**

- `migration-privacy.html` (landing) is a strictly older subset of the website version — every difference is content the website version added (Apple App Store billing/EULA). Nothing exists only in the old copy.
- `index.html` (landing) is an older subset (no Forklift/PharmaPass cards, no EULA button); the website version contains everything it has.
- `ace-privacy.html` / `dkt-privacy.html` (landing) are identical to the website copies except the contact email line, which already read support@jsmglobal.xyz — the website copies now use the same standard address.
- `README.md` is the only file that exists solely in landing. It is stale documentation (describes a two-app site, omits files) with no operational or legal content; it was **not** copied — the website repo received a fresh README instead.
- No fixes, commits, or branch remain in the landing clone; it was left pristine on `main`.

## V1 — Git-history secrets scan (website repo)

gitleaks/trufflehog are not installed here, so a thorough pattern scan was run over **all 17 commits** (full `git log -p` diffs + `git grep` over every revision) covering AWS/GitHub/OpenAI/Stripe/Slack/Google/Telegram token shapes, private-key headers, service-account markers, bearer tokens, and generic `password/secret/api_key/token` assignments.

**Result: clean.** No secrets in any revision; no `.env`/key files were ever committed. The only credential-type item in the tree is the GA4 measurement ID in `get/index.html` (public by design, now documented in the README).

## Commits on `security-cleanup`

| Commit | Summary |
|---|---|
| `9eb97f1` | PharmaPass legal cross-links → real `pharmapass-*` files (3 links, no more /opra-* 404s) |
| `fccc8a7` | Policies: JSM GLOBAL PTY LTD named in ACE/DKT §1 (+ ABN 42 692 719 789); ACE ASIC → Home Affairs; ACE crash reporting aligned to Sentry; standard email everywhere; MigrateAU copies byte-identical |
| `5dbbff8` | Contact: EmailJS placeholder form/SDK/handler removed → mailto CTA to support@jsmglobal.xyz; FAQ rewritten to match; dead social badges removed; footer repaired |
| `c36a5b3` | Index: support.html nav 404 fixed; apps-grid nesting fixed (MigrateAU card inside grid); ACE Download → /get/; DKT dead Download button removed; MigrateAU "Coming to Google Play" button removed; Forklift/PharmaPass GitHub buttons → policy pages; footer backslash hrefs un-escaped |
| `05871e6` | Index claims: DKT "FREE - No ads" → "FREE - With ads"; ACE "FREE - No ads" → "One-time purchase"; og:description "Free" dropped; ACE count → 496; Forklift "90 draft" → "90" |
| `c2e59d7` | Hygiene: .gitignore + README added; get/ — 519 → 496 (×2), JSM GLOBAL PTY LTD, static store hrefs, QRCode.js SRI (sha512, computed from the served cdnjs file) |

## ACE question count → 496 (per Mo's decision)

Changed in exactly three places: `index.html` ACE card ("500+ citizenship questions" → "496 citizenship questions"), `get/index.html` og:description and page blurb ("519 exam-style questions" → "496 …"). The "25 mock exams" claim was left untouched (exam count, not question count). No other app's counts were changed.

## Verification (all green)

- Grep for `YOUR_`, `opra-`, `href="#"`, Gmail address, `support.html`, "FREE - No ads", "Coming to Google Play", "draft practice", "ASIC official" → **zero hits**.
- Internal-link crawler over all 11 HTML files: every internal href resolves to an existing file; every `#anchor` target exists → **OK**.
- Tag-balance parse of all 11 files → **OK** (grid fix verified structurally).
- `migration-privacy.html` ≡ `australia-migration-guide-privacy.html` (byte-identical, footer points at the canonical `/migration-privacy.html`).
- support@jsmglobal.xyz is now the only contact email in the repo.

## Flagged for Mo (not changed — could not verify from the repos)

1. **DKT policy data claims** (§2 "Expo Analytics", §6 AWS hosting, §9 "Hosted on secure AWS infrastructure") read as the same boilerplate flagged in ACE. ACE's crash claim was aligned to Sentry because the ACE app audit verified Sentry in that app; no equivalent evidence exists here for DKT — Mo should confirm DKT's real stack and have the text corrected to match.
2. **ACE policy residual claims** left in place for the same reason: AWS hosting (§5/§8/§10), "Google Analytics: Optional usage analytics" (§5), and the cloud-sync account wording (§2, §7) — unverified either way.
3. **Store URLs missing**: no store links exist anywhere in the repo for DKT, Forklift, PharmaPass, or MigrateAU, so their dead download buttons were removed rather than pointed at invented URLs. Supplying the four store URLs restores proper Download buttons.
4. **Inert tracker placeholders** (`META_PIXEL_ID`, `APPLE_PROVIDER_TOKEN`, `GA_MEASUREMENT_ID` guard strings) remain in `get/index.html` by design — the page's own code checks for them before loading any tracker; documented in the README.
5. GitHub-side only: push the branch, and delete the `jsmglobal-landing` repo.
