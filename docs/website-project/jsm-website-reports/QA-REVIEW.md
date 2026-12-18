# QA / Security Review — JSM Global website repos (independent tester)

**Scope:** `MoatazMahmoud8/jsmglobal-website` (cloned to `qa-website/`) and `MoatazMahmoud8/jsmglobal-landing` (cloned to `qa-landing/`). Read-only review of the full working tree of both repos (16 HTML files + CNAME + README), read as a visitor and as a security reviewer. No code was edited.

**Scope limitation (important):** a git-history secrets scan could **not** be performed in this environment (the cloned content failed an execution-risk check, so no git commands were run inside it). The working-tree scan below is complete; the history scan is item V1 in the verification checklist and still owed.

**Headline:** No secrets in either working tree — the serious stuff is clean. The real problems are a **contact form that cannot work**, a **broken top-nav link**, **two repos publishing the same domain with drifting content**, and **privacy policies that contradict the homepage and each other**.

---

## 🔴 Critical

### C1. Contact form is guaranteed to fail — EmailJS is wired to placeholder keys
`qa-website/contact.html` loads the EmailJS SDK and then initialises it with literal placeholders: `emailjs.init('YOUR_PUBLIC_KEY')` and `emailjs.sendForm('YOUR_SERVICE_ID', 'YOUR_TEMPLATE_ID', '#contactForm')`. Every visitor submission ends in the error branch ("Failed to send message"). The site's only interactive contact channel is dead while presenting as live.
*Fix direction:* real EmailJS keys (public key is by-design client-side) or replace with a mailto/Formspark-style endpoint; add bot protection (see S3) before it goes live.

### C2. Homepage top navigation links to a page that does not exist
`qa-website/index.html` nav contains `Support Us → support.html`. There is no `support.html` in the repo (full tree: index, contact, get/, 9 legal pages, CNAME). Result: 404 from the main nav of the live homepage.

### C3. Two repos, one domain, drifting content — the MigrateAU policy exists in 3 copies / 2 versions
- `qa-website` holds the CNAME (`jsmglobal.xyz`) and is the fuller, newer site.
- `qa-landing` is an older snapshot of the same site (2 app cards, no contact page, no `get/`, no Forklift/PharmaPass), yet its README still describes it as the production site for the same domain, "production-ready… deploy immediately".
- The MigrateAU privacy policy exists at **three URLs**: `qa-website/migration-privacy.html`, `qa-website/australia-migration-guide-privacy.html` (these two are content-identical duplicates of the newer, both-stores version), and `qa-landing/migration-privacy.html` (an **older, Android-only version**: §2/§6 say subscriptions are handled by Google Play Billing only; §3 omits Apple; §6 omits the Apple EULA paragraph the newer version has).
- Cross-links are inconsistent: the two identical website copies link to *different* canonical URLs in their own footers, and `index.html` links MigrateAU's policy to the `australia-migration-guide-` URL while `contact.html`'s footer does the same but the MigrateAU footers disagree with each other.
*Risk:* whichever copy a store listing or the app points at is the legally operative one; an iOS user landing on the older copy gets a policy that never mentions Apple. One repo and one URL per policy must win.

---

## 🟠 Should-fix

### U1. Homepage contradicts the privacy policies and the stores
- `index.html` (both repos) markets Aussie DKT and ACE as **"FREE - No ads"**, and the meta/OG descriptions say "Free".
- `dkt-privacy.html` §4 is an Advertising section describing Google AdMob, use of the Advertising ID, and ad data collection. Both cannot be true: either the homepage claim is misleading, or the policy overstates collection.
- ACE is a paid app on both stores, so "FREE" is wrong for ACE regardless of ads.
- ACE/DKT "Download App" buttons are `href="#"` (dead) even though live store listings exist — ACE even has a working smart-link page at `get/` in the same repo that the homepage never links to. MigrateAU's button is `href="#"` labelled "Coming to Google Play", while its own privacy policy (effective 27 Apr 2026) describes live subscriptions on both stores — stale status, dead button.

### U2. PharmaPass legal pages link to files that don't exist
`pharmapass-privacy.html` footer links Terms to `/opra-terms.html`; `pharmapass-terms.html` §9 and its footer link the Privacy Policy to `/opra-privacy.html`. Neither `opra-*.html` exists (the files are `pharmapass-*.html`). The legal pages 404 each other.

### U3. ACE and DKT privacy policies never identify the legal entity — and contain template claims that don't match the apps
- Neither policy names **JSM GLOBAL PTY LTD** or the ABN anywhere; §1 "Who We Are" is generic ("independent, community-created study app"). The MigrateAU, Forklift and PharmaPass policies all name the entity (ABN stated in the MigrateAU policy) — two generations of template, inconsistently applied.
- Both claim data practices that read as boilerplate: AWS-hosted servers "in Australian region", user accounts for cloud sync, "Expo Analytics", and (DKT) "Approximate location (State/City only)". Neither mentions Sentry, which the newer Forklift/PharmaPass policies do. Store data-safety declarations must match the policy; the fix team should diff each policy against the app's actual SDK/data list and delete every claim that isn't real.
- Factual error in `ace-privacy.html`'s top disclaimer box: "For official information, visit the **ASIC** official website" — ASIC is the companies regulator and has nothing to do with citizenship; §13 of the same page correctly names the Department of Home Affairs. The box contradicts the page itself.

### U4. Malformed footer links and invalid page structure on the homepage
- `qa-website/index.html` footer Legal column contains backslash-escaped hrefs (`href=\"/forklift-privacy.html\"` etc. on 3 links) — malformed attribute syntax that browsers handle unpredictably.
- In both repos' `index.html`, the apps grid `<div>` is closed before the MigrateAU card, the card sits outside the grid, and a stray extra `</div>` follows it — invalid nesting (renders by browser tolerance, breaks predictably under edits).
- Footer "About JSM Global / Our Mission / Support Us / Privacy / Terms" links are `href="#"` throughout both sites — the footer Privacy/Terms links on a company site go nowhere.
- `qa-landing/index.html` nav "Contact" points to `#contact`; no element with that id exists on the page (dead anchor). Social badges on `contact.html` (Twitter/X, LinkedIn, GitHub) are all `href="#"`.

### S1. Third-party scripts: pinned loosely, no integrity protection
Complete inventory (both repos): Google Fonts CSS (every page); EmailJS SDK from jsDelivr (contact page); Google Tag Manager `gtag.js` and Meta Pixel `fbevents.js` (get/ page); QRCode.js from cdnjs (get/ page).
- EmailJS is referenced as `@emailjs/browser@4` — a floating major-version range, no SRI hash. QRCode.js is version-pinned (1.0.0) but also has no SRI. If either CDN path is compromised, the pages execute it as-is. Pin exact versions and add SRI where the host supports it.
- No `package.json`/lockfile exists in either repo (pure static HTML) — no npm dependency exposure. GitHub Pages hosting means security headers (CSP etc.) can't be set by the repos; noted, not scored.

### S2. Tracking identifiers present in the tree (types only)
- `qa-website/get/index.html` contains a **real GA4 measurement ID** (type: Google Analytics 4 property identifier) — public-by-design for a client-side tag, not a secret, but it should be a deliberate, documented inclusion.
- The Meta Pixel ID and Apple provider token in the same file are still **placeholders** (inert — the code checks for the placeholder strings before loading anything). No tracking harm; also no Meta/Apple campaign attribution until filled in.
- No API keys, access tokens, passwords, private keys, `.env` files, or service-account/config JSON were found anywhere in either working tree. EmailJS values are placeholders, not real keys (see C1).

### S3. Contact form will be bot-bait once C1 is fixed
The form has no CAPTCHA or honeypot. The moment real EmailJS keys land, the public key + service/template IDs in page source let anyone burn the EmailJS quota with scripted submissions. Add EmailJS's supported reCAPTCHA option or an equivalent before launch.

---

## 🟡 Polish

- **Company identity is rendered four different ways:** "JSM Global" (most footers/nav), "JSM GLOBAL PTY LTD" (MigrateAU/Forklift/PharmaPass legal pages), "JSM Global Pty Ltd" (`get/` disclaimer), "JSM GLOBAL" (MigrateAU nav). © lines likewise alternate between "© 2026 JSM Global" and the full legal name with ABN. Pick one legal form for legal contexts and one brand form elsewhere.
- **Two support inboxes in parallel:** the ACE/DKT/MigrateAU policies give a Gmail address (`JSMglobalAU@gmail.com`); the contact page, Forklift and PharmaPass pages give `support@jsmglobal.xyz`. Privacy-request handling should funnel to one monitored address.
- **Amateur-look drivers:** app "icons" are raw emoji (🚗 🇦🇺 🚜 💊 🛂) at 56px; the Forklift homepage card advertises "**90 draft practice questions**" — the word *draft* on a public sales page; Forklift and PharmaPass primary buttons link to their **GitHub repos** ("Project") instead of stores, which reads as unfinished to a consumer; hero badge "🚀 Study Apps for Success".
- **Numeric drift:** `get/` and store copy say "519 questions, 25 mock exams" for ACE; the homepage says "500+"; the ACE QA review counted 522 questions and 27 exams in the bank. Align all public numbers to one source of truth.
- **`qa-landing/README.md` is stale:** its structure section omits `migration-privacy.html` (present in the repo), describes a two-app site, and lists "update download buttons" as a next step — still undone. `qa-website` has **no README and no .gitignore at all**.
- `contact.html` FAQ ("How do you handle my personal data?") says "see our privacy policies" but links none of them.
- Nav menus differ between pages of the same site (website index has "Support Us", contact page doesn't; landing index has an in-page Contact anchor, website index links a contact page).

## Verified strengths (don't break these)
- `get/index.html` is genuinely well built: correct ACE store IDs, UTM/referrer capture, beacon transport, in-app-browser fallback, placeholder-guarded trackers, no unsafe injection of query parameters (values are URL-encoded; nothing is written via innerHTML).
- The Forklift and PharmaPass legal pages are the good template: legal entity named, offline-accurate data description, Sentry disclosed, consumer-guarantee carve-out in the Terms.
- The MigrateAU policy (newer version) is complete and specific: Firebase/Gemini/RevenueCat named with links, retention periods stated, rights section present.
- Secrets hygiene in the working tree is clean (S2).

---

## Verification checklist — for the fix team's `security-cleanup` branches
Re-check each item on the branch, in **both** repos unless noted:

- [ ] **V1 (owed from this review):** run a secrets scan over full git **history** of both repos (e.g. gitleaks/trufflehog), not just the working tree; report any hit by file + key type only.
- [ ] **V2:** contact form submits successfully end-to-end with production keys (website repo), and a bot control (reCAPTCHA/honeypot) is present; no placeholder strings (`YOUR_`, `META_PIXEL_ID`, `APPLE_PROVIDER_TOKEN`, `GA_MEASUREMENT_ID`) remain anywhere — grep the tree.
- [ ] **V3:** every nav/footer/card link on every page resolves to an existing file or live external URL — zero `href="#"`, zero backslash-escaped hrefs, `support.html` either exists or the link is gone; PharmaPass pages cross-link to `pharmapass-*.html`, not `opra-*.html`.
- [ ] **V4:** exactly one canonical MigrateAU privacy URL survives; the duplicate file redirects or is removed; all internal links and both repos agree on it; the surviving text is the both-stores version.
- [ ] **V5:** one repo is declared the source of truth for jsmglobal.xyz; the other is archived or clearly marked non-production in its README; no page exists in both repos with different content.
- [ ] **V6:** homepage claims match reality per app: price model (no "FREE" for paid ACE), ads claim matches the DKT policy's AdMob section (one of them corrected), store buttons link to live listings (ACE via `/get/`), MigrateAU status/button updated from "Coming to Google Play".
- [ ] **V7:** ACE and DKT policies name JSM GLOBAL PTY LTD (+ ABN) in "Who We Are"/contact; every data-practice claim (hosting, accounts, analytics, location) verified against the app's actual SDK list; the "ASIC" line in the ACE disclaimer is corrected to Home Affairs; one support email is used consistently across all pages.
- [ ] **V8:** third-party scripts pinned to exact versions with SRI where supported; the GA4 ID's presence is intentional and noted in the README.
- [ ] **V9:** HTML validates structurally — apps-grid nesting fixed, no stray closing tags; nav menus identical across pages of the site.
- [ ] **V10:** public numbers (question counts, exam counts, prices in Terms) match the current app/store source of truth; the word "draft" is gone from the Forklift card; README exists in the website repo and the landing README matches its tree.
