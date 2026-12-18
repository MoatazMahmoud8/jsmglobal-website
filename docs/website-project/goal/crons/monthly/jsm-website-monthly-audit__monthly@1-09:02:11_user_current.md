---
id: jsm-website-monthly-audit
title: JSM Global website — monthly audit
enabled: true
owner: goal:jsm-global-website-monthly-audit
mode: task
schedule:
  kind: monthly
  timezone: '@user.current'
  time: 09:02:11
  dom: [1]
delivery:
  - chat_id: 26d40ab2-d896-4a26-94cd-c0bf058bc9a7
metadata:
  tags: [cron:timing-window:7200s]
  originating_chat_context_json: '{"chat_id":"7b4bbb0c-758e-4d8b-83d7-03c9fdbbfeb7","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-AU
---
Monthly audit of the JSM Global website (jsmglobal.xyz) — Mo's instructions 13 Dec 2026, expanded same day. First audit runs 13 Dec 2026 (Mo: "ابدأ من النهاردة"), then monthly.

Do a full check and report in this chat (JSM global website), in Egyptian Arabic, with evidence and links for every finding. Do NOT publish/live-edit anything without Mo's approval first — report proposed changes and wait. Convene the virtual teams internally as needed: website team, UI/UX team, links-verification team, security team — virtual/internal only, never contact real external people.

Checklist:
1. Products/apps status: go through every product listed on the site. Anything marked "Coming Soon" — verify against the actual stores (Google Play on the JSM account / App Store Connect) whether it has since launched; if launched, flag it for updating on the site. Check every product's name, description, prices, features, question counts, availability and store links against the live store listings and current app facts.
2. Services: verify the services list is current — flag any service that should be added, removed or edited (including the new cyber-security services: Penetration Testing, Vulnerability Scanning & Verification, Cloud Penetration Testing, Retest/Fix Verification, and general AWS Cloud Solutions — only as already approved in Mo's plan; do not publish unapproved claims).
3. Quotation / freelance enquiry form: verify the site has a working form where a client who needs freelance work, a project, or a quotation (including the pen-testing "Request a quotation" form) can fill in what they need and submit it. Test it end-to-end: submission must actually arrive at support@jsmglobal.xyz (the old placeholder-EmailJS form that could never send is the failure to check for). Fields should be plain-language and guided (dropdowns/tick-boxes with "Not sure — advise me" + free-text boxes, per Mo's pen-testing form design) covering what systems/scope they have. If the form is missing, broken, or does not deliver, flag it as a priority fix with the exact proposed build. Form submissions are followed up in the daily Zoho email check — never treat them as spam.
4. UI/UX and design improvement: Mo said on 13 Dec 2026 that he does NOT like the current look of the website at all ("شكل الموقع حاليا مش عاجبني خالص"). The UI/UX team reviews the whole site each month — layout, readability, mobile experience, navigation, consistency with JSM identity — and each month proposes ONE coherent batch of concrete design improvements (with screenshots/mock descriptions where useful), prioritised so the site visibly improves month by month rather than random patching. No redesign is published without Mo's approval, screenshots shown first, and the testing gate.
5. Logos and brand assets: Mo asked on 13 Dec 2026 for a respectable, professional logo and for the logos of all applications JSM works on / has worked on to be updated. Every month: verify the JSM Global logo on the site is the current approved version, and check every app's logo/icon shown on the site against that app's actual current store icon / approved brand asset — flag any mismatch, outdated, low-resolution or inconsistent logo, and propose the corrected/updated asset. Any NEW logo design or app-icon redesign is prepared as options, shown to Mo as images/screenshots, and published / shipped only after his approval and the testing gate — never swap a live store icon silently.
6. Links: the links team tests EVERY link on the site — internal pages, Privacy/Terms (do not change their URLs — apps embed them), store buttons, smart links (jsmglobal.xyz/<app>), contact/support@jsmglobal.xyz, social links, form links. Report any broken/redirecting/wrong link.
7. Data accuracy: verify all details/data on the site — company name JSM GLOBAL PTY LTD, ABN, contact email, prices (no stale prices like the removed AMG Lifetime), ratings claims (never invent ratings), merchant/structured data.
8. Certificates: verify Mo's and the company's certificates shown on the site are complete, current and presented with official logos (not screenshots): CompTIA PenTest+, CySA+, Security+, SecAI+, AWS Certified Solutions Architect – Associate (Aug 2025). Flag any missing, expired, or newly earned certificate to add, and any that should be removed.
9. Funding opportunities: research whether any government body, grant programme or institution could fund JSM/Mo — what funds/grants are open, eligibility, deadlines — and what projects JSM could propose/build to qualify. Report options with links and deadlines; do NOT apply or contact anyone without Mo's explicit approval. Suggest which fundable projects could be added to the website once Mo approves.
10. Security — site AND repo: check site security — HTTPS, headers, exposed files/secrets in the repo, dependency/vulnerability issues, forms working safely. Verify the website repo itself is SECURED: confirm it is private, who has access (list every collaborator/account), branch protection on the main branch, no secrets/tokens/.env files committed in code or history, secret scanning / Dependabot or equivalent enabled, and 2FA on the owning account. Report any gap as a priority finding with the exact fix.
11. Repo and site cleanup: audit the repo and the site for anything that needs cleaning — unused/dead files and code, old drafts, duplicate assets, outdated pages/content, oversized images, leftover placeholder text or test data. List every cleanup candidate with why it is safe to remove; do NOT delete or publish anything without Mo's approval first.
12. Sentry & monitoring: check whether Sentry is actually installed/wired on the website (look in the website repo and live page source); if not, report that clearly and what adding it would take.
13. Insights/analytics: pull available insights — Google Search Console (sitemap status, indexing, merchant-listings issues), any analytics present, traffic/search performance — and summarise what changed since last month. Known state from 14 Dec 2026, do not re-report as new: merchant listings passed validation 11 Dec (17 valid / 0 invalid); the sitemap.xml entry in Search Console is stuck on "Couldn't fetch" on Google's side despite the live file fetching successfully in Google's own live test, so an identical alias sitemap2.xml was submitted 14 Dec and read successfully (Success, 14 discovered pages), and robots.txt lists both sitemaps. Each audit: verify sitemap.xml and sitemap2.xml are still identical to each other and cover every live page, verify robots.txt still lists both, and report only changes from that known state (e.g. sitemap.xml unsticking, sitemap2.xml failing, counts changing, the two files drifting apart). Any proposed sitemap change must be applied to BOTH files to keep them in sync.
14. Updates needed: list every update the site needs, grouped by urgency, with the exact proposed change for each.

Close by logging the audit outcome as an entry on the tracked item "JSM Global website monthly audit".
