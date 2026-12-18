# Feasibility Study — Cloud Waste Fix Sprint (برا الصندوق)
Date: 17 Dec 2026 · Team: Brainstorming · Status: IDEA ONLY — no external contact, no build, no spend authorised

## The offer
Fixed-price **A$1,999 incl. GST** sprint for Australian businesses spending roughly A$3,000–A$20,000/month on AWS or Azure:
1. Read-only review of one cloud account/organisation (Cost Explorer / Azure Cost Management exports, tagging, idle and orphaned resources, rightsizing candidates, Savings Plans / Reserved Instances gaps). Note (added after the 17 Dec four-team technical review): billing-only access (AWSBillingReadOnlyAccess / Cost Management Reader) supports the spend headline only — confirming resource-level findings (attachment state, idleness, rightsizing) needs a second, still read-only, revocable resource/metrics permission set, asked for in writing only if the client proceeds after the headline result. The headline is therefore worded as likely waste + an estimated range, with confirmed findings separated from suspects.
2. A plain-English savings report: every finding priced in A$/month, ordered by saving vs risk.
3. Implementation of the agreed *safe* quick wins only (delete orphaned volumes/snapshots, schedule non-production off-hours, rightsize clearly oversized instances, storage tiering) — no architecture redesign, no migration.
4. A 30-day after-check: did the bill actually fall? Report the measured delta.

Positioning: "We find the cloud spend you're paying for and not using — and we fix the safe part, for one fixed fee." NOT a free audit (free audits are the competitors' lead magnet; a paid, fixed, smaller-ticket version filters for buyers and pays from day one).

## Why now / demand evidence (real, sourced)
- Flexera 2025 State of the Cloud: organisations estimate **27% of cloud spend is wasted** (stable 27–32% since 2019), and **84% say managing cloud spend is their top cloud challenge**. Source: Flexera 2025 report summary, https://info.flexera.com/CM-REPORT-State-of-the-Cloud-2025-Thanks and synthesis at https://spendark.com/blog/state-of-cloud-waste-2026/
- AU mid-market reviews report recoverable savings of **20–30%** on a first independent review. Source: https://www.behindthesla.com.au/resources/guides/cloud-cost-30-percent-waste
- Worked example (estimate, labelled as such): a firm spending A$5,000/mo wasting 20% = A$1,000/mo = A$12,000/yr. A A$1,999 fee that recovers even half of that pays back in ~4 months. This is the sales maths, stated to the client with *their* numbers, never promised in advance.

## Competitors with real prices (checked 17 Dec 2026)
| Competitor | Offer | Price |
|---|---|---|
| Sorami (AU) | Cloud cost review, one org, 4 working days | From **A$5,500 ex GST** — https://sorami.com.au/cloud/ |
| Nano Solutions (Perth) | Cloud cost audit, single-account | From **A$3,000**; optimisation engagements from A$4,000 — https://nanosolutions.io/services/cloud-maintenance |
| LDelight (Sydney) | Fixed-fee 5-day AWS/Azure cost audit | From **USD 6,500** — https://ldelight.com/services/cloud-cost-optimisation/sydney |
| SaveMoreClouds | Fixed-fee AWS cost audit, 10 business days, built for $20K+/mo teams | **$2,500–$7,500** by complexity — https://www.savemoreclouds.com/ |
| Ortem | Audit free; implementation $8,000–$25,000; FinOps retainer $2,500–$6,000/mo | https://ortemtech.com/services/cloud-cost-optimisation/ |

Gap: everyone above prices for mid/large spenders (SaveMoreClouds explicitly targets $20K+/mo) or gives the audit away to sell a $8k+ implementation. Nobody in this set owns "under-A$20k/mo AU business, paid fixed A$1,999, audit + safe fixes included". That smaller segment is exactly where JSM's existing AWS Solutions Architect – Associate + general AWS Cloud Solutions menu (already live on jsmglobal.xyz) fits, with no new licence issue: this is ordinary IT/cloud consulting, not security advice/design.

## Economics (estimates — labelled)
Assumptions: delivery **14–20 hours typical per sprint** (re-baselined after the 17 Dec four-team technical review; 10–14 hours only on a small single-cloud account with cost/resource data already enabled — data wrangling, client classification answers, per-fix approval cycles and separate fix windows are the blow-out points), using native cost tools only, A$0 tooling cost. Fee A$1,999 incl. GST ≈ A$1,817 ex GST. The price still works at ~18 hours; at 25+ hours it is thin, so the scope guards on the service page (one org / one subscription or one management group; larger estates quoted on the check call) are load-bearing.
- Conservative (6 months): 2 sprints = A$3,998 gross, ~28–40 hrs work.
- Base: 6 sprints = A$11,994 gross, ~84–120 hrs.
- Optimistic: 12 sprints + 2 clients convert to a A$499/mo quarterly-check retainer = A$23,988 + ~A$5,988 retainer.
Startup cost: A$0 cash (existing certs, existing website, Stripe link after enquiry — same pattern as AI Visibility Audit). Time to set up: ~6–8 hrs (landing section + intake form + report template).
Time to first dollar: 2–4 weeks (estimate) — depends entirely on distribution, see risks.

## Risks
1. **Distribution is the real risk, not delivery** (JSM's standing lesson: no credible cold-outreach executor). Mitigation: sell where buyers already look — LinkedIn company page (already live), Clutch profile (created as 16 Dec channel experiment), and the Airtasker test in today's report is NOT for this offer (wrong audience). No cold outreach without Mo naming recipients.
2. **Savings may be small** on a well-run account → reputational risk if the report finds < fee value. Mitigation: pre-qualify with a free 15-minute bill screenshot check; decline (politely, no charge) if monthly spend < A$3,000 or the account was reviewed in the last 6 months. Kill honesty is the brand.
3. **Change risk**: a "safe fix" that breaks production. Mitigation (corrected after the 17 Dec four-team technical review — deletions are NOT reversible, so "reversible-only" is not the control): client approves each fix in writing from a fix list stating risk and rollback per item; deletions are never same-day — tag-and-quarantine for at least 7 days, then a safety snapshot/copy retained 30 days before the item is deleted, with the safety copy itself deleted only on written OK; running-system fixes are done in agreed windows with same-day post-fix verification; the incident path (restore first, tell the client straight away) is published on the service page; no Reserved Instance / Savings Plan purchases in the client's name without their own payment action.
4. Scope creep into migration/architecture — excluded in writing; quoted separately if asked.

## Validation test + kill rule
- Test (14 days, A$0): add the offer to jsmglobal.xyz services + LinkedIn company page, one LinkedIn post, mention in the JSM Facebook Page daily post rotation. Success = ≥1 paid sprint OR ≥3 genuine bill-check requests.
- Kill rule: if after 30 days and both surfaces live there are **zero** bill-check requests, kill the offer (do not discount it — the segment isn't reachable through our channels) and fold the report template into the existing AWS Cloud Solutions menu as a quote add-on.
- Scale rule: ≥3 paid sprints → build the A$499/mo retainer and a referral ask to each client's accountant/bookkeeper (with the client's permission only).

## What it needs from Mo
Nothing to validate. Before the first *paid* job: confirm the work sits under the existing "general AWS Cloud Solutions" website wording (it does on the current menu) — no new page claims, no Mo recording, no external contact by the team.

## Probability of profit
**55%** — Reasoning: delivery is proven skill + zero tooling cost, and competitor prices (A$3,000–A$5,500+) leave real headroom at A$1,999; the discount is distribution — our B2B surfaces are new and unproven. Key assumption: at least 1 in 3 bill-check conversations converts because the payback maths is visible on the client's own bill.
