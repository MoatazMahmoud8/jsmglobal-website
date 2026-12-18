# Independent Audit — JSM Global website redesign

- **Site:** https://jsmglobal.xyz (repo `MoatazMahmoud8/jsmglobal-website`, main branch)
- **Audited:** Fri 4 Dec 2026, ~13:28–13:35 AWST (live pages crawled 05:27–05:28 UTC)
- **Auditor:** independent subagent — did not build the redesign
- **Method:** live text fetch (`browser.open`) of `/`, `/contact.html`, `/get/`; live HTTP status via curl for every linked target; link/claim extraction from `build/` copies after proving they are byte-identical to what is deployed (git blob SHAs of `build/index.html`, `build/contact.html`, `build/get/index.html` match the live repo tree exactly — see §2); frozen-file check via GitHub API blob SHAs (not text extraction).

## Overall verdict: **PASS** (with 3 minor observations, §6)

---

## 1. Live pages serve the NEW design — PASS

| Page | Live HTTP | Evidence of new design |
|---|---|---|
| https://jsmglobal.xyz/ | 200 | Title "JSM Global \| Australian App Studio" (old: "JSM Global \| Australian Study Apps"); new copy live: "Four products, one standard: accuracy first", "496 practice questions", ACE "Live now", PharmaPass "Launching soon", MigrateAU "In development", ABN 42 692 719 789 block, navy/teal corporate design tokens (`--navy-950 #060D1A`, `--teal #00C4A7`) in source. |
| https://jsmglobal.xyz/contact.html | 200 | New copy live: "Get in touch" hero, mailto-form note ("Pressing Send opens your email app with the message addressed to support@jsmglobal.xyz"), new FAQ set, no old "Follow Us" block (§2). |
| https://jsmglobal.xyz/get/ | 200 | Serves the ACE smart link with corrected copy: "496 exam-style questions, 25 mock exams, 100% offline" — the old "519 questions" og copy is gone. Store IDs in source: Apple `6767216706`, Play `xyz.jsmglobal.ace`. |

Deployed-source identity check: git blob SHA of `build/index.html` = `4bda0e24c6…`, `build/contact.html` = `1785242292…`, `build/get/index.html` = `745ae39d4e…` — all three identical to the blobs in the live repo tree on `main`, so the `build/` files audited below are exactly what is live.

## 2. Every link — PASS

All hrefs extracted from the live homepage and contact page (identical in `build/` and deployed source, per §1):

**Internal pages — all live HTTP 200:** `/`, `contact.html`, `/get/`, `/ace-privacy.html`, `/pharmapass-privacy.html`, `/pharmapass-terms.html`, `/forklift-privacy.html`, `/forklift-terms.html`, `/australia-migration-guide-privacy.html`, `/migration-privacy.html` (200, though not linked from the new pages — see §6).

**Anchors — all targets present on the homepage:** `#apps`, `#standards`, `#about`, `#migrate` — homepage source contains `id="apps"`, `id="standards"`, `id="about"`, `id="migrate"`. Contact page links to the same anchors as `/#apps`, `/#standards`, `/#about`, `/#migrate` — all valid.

**External — all live HTTP 200:**
- App Store: `https://apps.apple.com/au/app/id6767216706` — 200 ✓ (correct ACE id)
- Google Play: `https://play.google.com/store/apps/details?id=xyz.jsmglobal.ace` — 200 ✓ (correct package)
- Apple standard EULA: `https://www.apple.com/legal/internet-services/itunes/dev/stdeula/` — 200 ✓
- `mailto:support@jsmglobal.xyz` — present on both pages (homepage ×1, contact ×3) ✓

**Old defects — all confirmed gone from homepage + contact:**
- `href="#"`: **0 occurrences** on either page (old: 7 on index, 8 on contact).
- `support.html`: **no link anywhere**; the URL itself returns 404 live, confirming the dead page was removed from the link graph rather than left dangling.
- GitHub-repo product buttons: **none** (old index linked `github.com/MoatazMahmoud8/australian-forklift-licence-app` and `…/opra-exam-prep-app`; Forklift and PharmaPass now have no store/repo buttons at all, consistent with their not-launched status).
- Backslash-mangled hrefs: **none** — no `href=\…` and no literal backslashes in either file (old forklift/migration privacy hrefs were malformed).
- Dead "Follow Us" badges on contact: **gone** — old contact.html line 453 had a "🔗 Follow Us" block with Twitter/X and LinkedIn badges pointing at `href="#"`; the new contact page contains no social badges and no "Follow Us" text.

*Note on `/get/` (outside the homepage/contact link scope):* its two store buttons still carry `href="#"` in raw HTML, but this is the pattern the claims ledger (item 9) records as functional — the page's script overwrites both hrefs on load with the real store URLs built from `APPLE_ID 6767216706` / `PLAY_ID xyz.jsmglobal.ace` (verified in source) and auto-redirects phones. Not a defect.

## 3. Frozen legal pages — PASS (all seven UNCHANGED)

Checked via the GitHub API (`GET /repos/MoatazMahmoud8/jsmglobal-website/git/trees/main?recursive=1`), comparing each file's current blob SHA against the before-redesign SHA recorded for this audit. The `before/` copies' SHA256 hashes also match `frozen-hashes-before.txt` exactly, so the baseline itself is sound.

| File | Expected SHA (first 10) | Live repo SHA (first 10) | Live URL |
|---|---|---|---|
| ace-privacy.html | 18be487cdf | 18be487cdf | 200 |
| australia-migration-guide-privacy.html | a91d5bce5f | a91d5bce5f | 200 |
| forklift-privacy.html | 914ac5f5e9 | 914ac5f5e9 | 200 |
| forklift-terms.html | e2c7f2c2ef | e2c7f2c2ef | 200 |
| migration-privacy.html | 7ab73ca744 | 7ab73ca744 | 200 |
| pharmapass-privacy.html | 1efbf324e9 | 1efbf324e9 | 200 |
| pharmapass-terms.html | 822c30f3b6 | 822c30f3b6 | 200 |

**Result: 7/7 blob SHAs identical — no legal file was modified by the redesign, and every legal URL returns HTTP 200.**

## 4. Claims vs ledger — PASS (no banned claim found; 2 traceability notes in §6)

Scanned the full visible copy of the new homepage, contact page and `/get/` against `claims-ledger.md`:

- **Banned items — all absent:** no star ratings, no review counts, no testimonials, no "loved by users", no "guaranteed pass", no ACE "500+"/"519", no ACE "FREE" (ACE is shown as paid, A$9.99), no PharmaPass "120 questions" as a bank size, no government-affiliation implication.
- **Affiliation disclaimers — present where required:** ACE card carries "not affiliated with or endorsed by the Australian Government or the Department of Home Affairs"; PharmaPass carries the OPRA® acknowledgement ("OPRA® is a registered trade mark of the Australian Pharmacy Council Ltd (APC)… not affiliated with or endorsed by the APC or the Pharmacy Board of Australia"); MigrateAU carries "general information only… not a registered migration agent"; footer repeats "Independent apps — not affiliated with the Australian Government"; `/get/` carries the same independence line.
- **Numbers — traced to the ledger:**
  - ACE **496** questions ✓ (ledger: live Play listing, 496)
  - ACE **25** mock exams ✓ (ledger: 25)
  - ACE **A$9.99** ✓ (ledger: A$9.99 both stores)
  - PharmaPass **422** questions, "clinically audited in December 2026" ✓ (ledger: 422, 422/422 audited Dec 2026)
  - PharmaPass **A$19.99/month · A$44.99 for 3 months** ✓ (ledger: pricing approved by Mo 4 Dec 2026)
  - Forklift: no question count, no price, no rating, "Coming soon" ✓ (ledger: unverified count must not be quoted)
  - MigrateAU: "In development", no store buttons, subclass numbers 189/190/491 and "8 states & territories" are factual product descriptions, not performance claims ✓
- Contact page contains no product claims or numbers beyond response-time wording ("1–2 business days").

## 5. Contact form — PASS

- **No EmailJS remnants:** grep of the new contact page (and homepage/`/get/`) finds no `emailjs`, no `YOUR_PUBLIC_KEY`, no `YOUR_SERVICE_ID`, no `YOUR_TEMPLATE_ID` (the old form was wired to all three placeholders and could never send).
- **Submit path is the mailto compose:** the form's submit handler builds `mailto:support@jsmglobal.xyz?subject=[Category] <subject>&body=…` from the visitor's fields and navigates to it; the page copy states this plainly ("Pressing Send opens your email app with the message addressed to support@jsmglobal.xyz, ready to send") and also offers the direct mailto link. No third-party form service is referenced.

## 6. Minor observations (not failures)

1. **Two numbers are not explicitly in the ledger text:** PharmaPass "Timed **120-question** mock exams" and "Free to start — **50 questions** included". Neither is a banned claim — the ledger bans "120 questions" as PharmaPass's *bank size* (the new copy correctly uses 422 for the bank; 120 is presented as the mock-exam size), and the ledger's only "50" is ACE's "50+ downloads". If the 120-question mock format and the 50-question free tier are real product facts, the ledger should be updated to record them; the site copy itself contradicts nothing in the ledger.
2. **Standards heading:** "Why people choose JSM apps" is social-proof-flavoured phrasing, but it is followed by three factual process pillars (audit, official sources, independence) — no testimonial, rating or user claim is made under it. Within the ledger's bans as written.
3. **migration-privacy.html is unlinked:** it is live (200) and unchanged, but neither new page links to it — the MigrateAU card and footer link only `australia-migration-guide-privacy.html`. This matches the old site's link graph (the old index didn't link it either), so it is not a redesign regression; flagging only so the orphan page is a conscious choice.

---

**Frozen-file result (one line):** All seven frozen legal files are UNCHANGED — live GitHub blob SHAs match the before-redesign SHAs on all 7, and all 7 live URLs return HTTP 200.
