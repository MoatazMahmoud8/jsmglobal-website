# JSM Global Website Repos — Security & Cleanup Report

**Date:** 2 Dec 2026
**Repos audited:**
- `MoatazMahmoud8/jsmglobal-website` → cloned to `~/workspace/jsm-website/website-repo`
- `MoatazMahmoud8/jsmglobal-landing` → cloned to `~/workspace/jsm-website/landing-repo`

## ⚠️ Status: audit complete — fixes NOT applied (approval needed)

The cloned content failed an automated execution-risk check on arrival. Under that restriction I could read the files (plain viewing) but was **not permitted to run git commands inside the clones, edit their files, create the `security-cleanup` branches, or commit**. So:

- ✅ Full read-only audit of every file in both working trees — done (below).
- ❌ Git **history** secrets scan — **not done** (needs git access inside the repos).
- ❌ Branch creation, file fixes, README/.gitignore additions, commits — **not done**.

**Mo's call needed:** explicitly approve working inside these two clones (editing files + git operations). Once approved, every fix listed in §5 can be applied exactly as specified. Note that pushing would still need Mo's GitHub credentials — none exist in this environment — so branches would be committed locally for Mo to push.

---

## 1. Security findings

### Exposed secrets — working tree
**None found.** Every file in both repos was read in full. The only credential-type items present are:

| File | Item | Type | Assessment |
|---|---|---|---|
| `website-repo/get/index.html` | Google Analytics 4 ID (real value, in client-side JS) | GA4 measurement ID | Public-by-design identifier, not a secret. Informational only. |
| `website-repo/get/index.html` | `META_PIXEL_ID`, `APPLE_PROVIDER_TOKEN` | Placeholder strings (unset) | No exposure; Meta Pixel tracking is simply inactive. |
| `website-repo/contact.html` | EmailJS `YOUR_PUBLIC_KEY` / `YOUR_SERVICE_ID` / `YOUR_TEMPLATE_ID` | Placeholder strings (unset) | No exposure — but see finding M4: the form is wired to placeholders and cannot work. |

⚠️ **Git history was not scanned.** A secret committed and later deleted would not appear in the working tree. A history scan (e.g. gitleaks over full history) is still owed once git access is approved.

### Findings by severity

**High:** none.

**Medium**

- **M1 — Dead legal links (PharmaPass).** `pharmapass-privacy.html` (footer) links to `/opra-terms.html`, and `pharmapass-terms.html` (§9 + footer) links to `/opra-privacy.html`. **Neither file exists** — the actual files are `pharmapass-privacy.html` / `pharmapass-terms.html`. Anyone (or a store reviewer) following the Terms↔Privacy cross-links hits a 404.
- **M2 — ACE privacy policy names no operator and cites the wrong authority (both repos, identical copies).** `ace-privacy.html` never names **JSM GLOBAL PTY LTD** as the operator/data controller and carries no ABN — unlike the migration/forklift/pharmapass policies, which do. Its disclaimer also tells users to "visit the **ASIC** official website" for official citizenship-test information — wrong body; it should be the Department of Home Affairs (which the same page correctly names later in §13).
- **M3 — Three conflicting MigrateAU privacy policies.** website-repo contains **two byte-equivalent copies** (`migration-privacy.html` and `australia-migration-guide-privacy.html`) whose footers point at *different* canonical URLs, and landing-repo holds a **third, older variant** of `migration-privacy.html` (subscriptions described as Google Play only; no Apple App Store / EULA content). If any store listing points at the stale copy, its statements no longer match the app.
- **M4 — Contact form cannot work + third-party script without integrity check.** `contact.html` loads the EmailJS SDK from the jsDelivr CDN (no Subresource Integrity hash) and initialises it with placeholder IDs, so every submission fails with an error message. Until real IDs are supplied the form silently collects nothing — but if Mo later pastes a real EmailJS public key in, submissions will flow to that third-party service, which should be a conscious decision.
- **M5 — Two repos, one website (drift risk).** `jsmglobal-landing` is a stale fork of the same site: it lacks the Forklift and PharmaPass cards/pages entirely, its nav "Contact" link points to a `#contact` anchor that doesn't exist on the page, and its README doesn't mention `migration-privacy.html` (which is in the repo). Only website-repo has the `CNAME` (`jsmglobal.xyz`), suggesting website-repo is the live GitHub Pages source — Mo should confirm, and consider archiving the landing repo so legal pages can't drift apart.

**Low**

- **L1 — Placeholder/dead links everywhere.** "Download App" buttons are `href="#"` on both index pages; footer "Privacy"/"Terms" links are `#`; contact-page social badges (Twitter/X, LinkedIn, GitHub) are `#`; website-repo `index.html` nav links to **`support.html`, which does not exist** in the repo.
- **L2 — Broken hrefs in website-repo footer.** The Forklift and MigrateAU legal links in `website-repo/index.html`'s footer contain literal `\"` characters inside the `href` attribute values, so those two links are malformed.
- **L3 — "FREE – No ads" claim contradicts the DKT privacy policy.** Both index pages advertise Aussie DKT as "FREE - No ads", while `dkt-privacy.html` §4 describes AdMob advertising and Advertising-ID use in detail. One of the two is wrong; if the app shows ads, the website claim is a compliance problem.
- **L4 — Third-party JS without SRI.** `get/index.html` loads the QRCode library from cdnjs with no integrity hash (same class of issue as M4's EmailJS script).
- **L5 — No `.gitignore` in either repo; no README in website-repo.** Landing-repo has a README but it's stale (see M5).
- **L6 — Static-site security basics.** All external references are HTTPS (no mixed content found ✅). GitHub Pages sites can't set custom response headers, so no CSP/HSTS configuration exists to audit — noted for completeness, nothing to fix in-repo.
- **L7 — Possibly inaccurate stack claims in ACE/DKT policies.** Both policies claim AWS hosting and collection via "Expo Analytics" and Google Analytics. The newer forklift/pharmapass policies describe an offline-first app with Sentry crash reporting instead. If ACE/DKT actually use Sentry/Firebase, the published policies misstate the data practices — a real risk during store privacy review. Mo needs to confirm the actual stack (see §6).

## 2. Content check — privacy pages

| Page | Exists | Names JSM GLOBAL PTY LTD | Verdict |
|---|---|---|---|
| website `migration-privacy.html` | ✅ | ✅ + ABN 42 692 719 789 | Good — but duplicated (M3) |
| website `australia-migration-guide-privacy.html` | ✅ | ✅ + ABN | Good content; duplicate URL of the above |
| website `forklift-privacy.html` / `forklift-terms.html` | ✅ | ✅ | Good; contact support@jsmglobal.xyz |
| website `pharmapass-privacy.html` / `pharmapass-terms.html` | ✅ | ✅ | Good content; cross-links dead (M1) |
| website `ace-privacy.html` | ✅ | ❌ no company name/ABN | Needs work (M2, L7) |
| website `dkt-privacy.html` | ✅ | ❌ no company name/ABN | Needs work (L3, L7); contact email differs |
| landing `ace-privacy.html` | ✅ | ❌ | Identical copy of website version — same issues |
| landing `dkt-privacy.html` | ✅ | ❌ | Same template/issues as website version |
| landing `migration-privacy.html` | ✅ | ✅ + ABN | **Stale variant** (M3) |

**Contact-detail inconsistency (both repos):** ACE and DKT policies list a Gmail address (`JSMglobalAU@gmail.com`) for privacy contact, while the newer forklift/pharmapass policies and the site footers use `support@jsmglobal.xyz`. One standard should win.

**Company-name inconsistency:** pages variously say "JSM Global", "JSM GLOBAL PTY LTD", "JSM Global PTY LTD" (migration footer) and "JSM Global Pty Ltd" (`get/index.html` disclaimer). Legal pages should use **JSM GLOBAL PTY LTD** uniformly.

**Not placeholder text:** all policies are substantive, dated (Mar–Oct 2026) and app-specific — no lorem ipsum or template filler found anywhere. The `get/index.html` smart-link page is functional (correct ACE store IDs) apart from the unset tracking placeholders noted above.

## 3. What was fixed

**Nothing — see the status note at the top.** No branches were created and no commits exist. The complete, ready-to-apply fix list is in §5; it needs Mo's explicit go-ahead to work inside the clones (and his GitHub login to push afterwards).

## 4. Branch / push status

- Branches `security-cleanup`: **not created** (blocked, above).
- Commits: **none**.
- Push: not attempted; would fail regardless — no GitHub credentials in this environment.

## 5. Fix list — ready to apply on approval (branch `security-cleanup` in each repo)

**website-repo**
1. `pharmapass-privacy.html` + `pharmapass-terms.html`: point cross-links to `/pharmapass-terms.html` / `/pharmapass-privacy.html` (fixes M1).
2. `ace-privacy.html` + `dkt-privacy.html`: add JSM GLOBAL PTY LTD (+ ABN) as operator in §1 and footer; fix "ASIC" → Department of Home Affairs in the ACE disclaimer; standardise privacy contact email (fixes M2, part of L7 pending Mo's stack confirmation).
3. Pick ONE canonical MigrateAU policy URL; make the other a redirect/stub or delete it, and align all footers/nav links to the canonical one (fixes M3 within this repo).
4. `index.html`: remove or repair the `support.html` nav link; fix the two malformed footer hrefs; replace `#` Download buttons with the real store links (ACE links already exist in `get/index.html`) or the `/get/` smart link (fixes L1, L2).
5. `index.html` + DKT copy: resolve the "No ads" vs AdMob contradiction per Mo's confirmation (L3).
6. `contact.html`: either wire real EmailJS IDs (Mo supplies) with an SRI-pinned CDN URL, or replace the form with a plain mailto contact block; add SRI to the script tag (M4).
7. `get/index.html`: add SRI hash to the cdnjs QRCode script (L4); fix "JSM Global Pty Ltd" → "JSM GLOBAL PTY LTD".
8. Add `.gitignore` (OS/editor junk) and a short professional README describing the site, page inventory and which repo is canonical.

**landing-repo**
9. Sync `migration-privacy.html` to the current website-repo version, or — if Mo confirms website-repo is the live site — archive this repo on GitHub and add a README note pointing to the canonical repo (M3, M5).
10. Update README to match actual contents; add `.gitignore`.
11. Same ACE/DKT policy fixes as item 2 if the repo stays alive.

## 6. Only Mo can do these

1. **Approve editing/git work inside the two clones** (execution-risk hold), then **push** the resulting branches — no GitHub credentials exist here.
2. **Confirm which repo serves jsmglobal.xyz** (GitHub Pages settings) and whether `jsmglobal-landing` should be archived.
3. **Confirm the real ACE/DKT data stack** (Sentry? Firebase? AWS? AdMob in DKT — yes/no) so the privacy text can be made accurate (L3, L7).
4. **Pick the single public contact email** (support@jsmglobal.xyz vs the Gmail) for all legal pages.
5. **Supply real EmailJS IDs** or approve replacing the contact form with mailto.
6. **Run/commission a git-history secrets scan** once git access is approved — the working tree is clean, history is unverified.
