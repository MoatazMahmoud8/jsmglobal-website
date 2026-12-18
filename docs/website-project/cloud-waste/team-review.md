# Cloud Waste Fix Sprint — Four-Team Technical Review (Consolidated)

**Date:** 17 Dec 2026 · **Ordered by:** Mo, before anything in the pack is published or sent.
**Scope:** `service-page-draft.md`, `linkedin-pack.md`, `access-howto.md`, `target-spec.md`, `first-batch-candidates.md`, and the underlying study `~/workspace/marketing/feasibility/cloud-waste-fix-sprint-2026-12-17.md`.
**Method:** four independent review passes (AWS team, Cloud team — Azure & general, Technical team — delivery, DevOps team — process & safety), each checking claims against current vendor documentation or delivery practice. Findings graded **P0** (wrong/dangerous — must fix before anything ships), **P1** (inaccurate or risky — should fix), **P2** (polish). The four full sections follow this summary, verbatim.

**Nothing in this review was published, posted or sent. The pack remains DRAFT.**

---

## Totals

| Team | P0 | P1 | P2 | Findings |
|---|---|---|---|---|
| 1. AWS | 2 | 5 | 5 | 12 (AWS-1…12) |
| 2. Cloud (Azure & general) | 1 | 4 | 5 | 10 (CLD-1…10) |
| 3. Technical (delivery) | 4 | 7 | 2 | 13 (TEC-1…13) |
| 4. DevOps (process & safety) | 5 | 6 | 1 | 12 (OPS-1…12) |
| **Total** | **12** | **22** | **13** | **47** |

All 12 P0 and all 22 P1 corrections have been **applied to the pack files** (see the corrections register below). The 13 P2 items are recorded in the sections and were **not** applied in this pass, except where a P0/P1 correction already covers the same sentence.

## The four convergent themes (found independently by multiple teams)

1. **Billing-only access cannot deliver the promised findings** (AWS-1, TEC-2, OPS-2, CLD-5). `AWSBillingReadOnlyAccess` / Cost Management Reader show what things cost — not whether a disk is attached, a snapshot orphaned, or an instance idle. **Resolution adopted:** the headline result is now worded as likely waste + a labelled estimate with confirmed vs to-verify findings separated; a second, still read-only, still revocable resource/metrics permission set (AWS: ViewOnlyAccess or a scoped list; Azure: Reader for the review period, or client confirmation in their own portal) is requested in writing only if the client proceeds.
2. **"Every fix is reversible" was false** (AWS-2, TEC-1, OPS-3). Deleting volumes/snapshots is permanent. **Resolution:** the claim is deleted everywhere; fixes are split by reversibility, and deletions now carry a process — tag-and-quarantine ≥7 days, safety snapshot/copy retained 30 days, written approval for the specific item, safety copy deleted only on written OK, restore available inside the 30 days. The study's "reversible-only in v1" risk control was corrected the same way.
3. **The fixes had no access model** (TEC-4, OPS-1, AWS-6, OPS-5). The read-only role cannot implement anything, and the pack let clients assume it could. **Resolution:** every client-facing text now states the two written options — client/IT executes with JSM directing, or a separate temporary change role scoped to the approved fixes and deleted the same day — and that JSM never keeps standing write access.
4. **The Azure how-to did not work for an external company** (CLD-1, P0). JSM must be invited as an Entra ID guest and accept before any assignment works. **Resolution:** the guest step is now written into the how-to's Azure steps and mirrored on the service page, including deleting the guest at offboarding.

## Final verdict per file

| File | Verdict before fixes | Status after this pass |
|---|---|---|
| `service-page-draft.md` | Needs rework (AWS) / ship after P0 fixes (Cloud, Technical, DevOps) | **Ship after Mo's review** — all P0/P1 corrections applied; remains DRAFT, not published |
| `linkedin-pack.md` | Ship after P0 fixes | **Ship after Mo's review** — P0/P1 corrections applied to Post B and both outreach texts; Post A was clean |
| `access-howto.md` | Needs rework (Azure section; permission-set and scope sections) | **Rework applied** — guest step, second read-only step, fix-stage section, closing checklist; ready for Mo's review |
| `target-spec.md` | Ship as-is (all four teams) | **Ship as-is** — no corrections needed or made |
| `first-batch-candidates.md` | Ship as-is (all teams; no checkable technical claims) | **Ship as-is** — no corrections needed or made |
| Study (internal) | Needs rework on internal figures/model | **Corrected** — delivery re-baselined to 14–20h typical, access-model note added, change-risk mitigation rewritten |

## Corrections applied (P0 + P1, in file order)

**`service-page-draft.md`**
1. Access section: disclosed that the AWS billing role can also *view* invoices, the payment method on file, tax registrations and account billing information (AWS-3); added the Azure support-ticket footnote (CLD-2); added the Azure guest-invitation explanation (CLD-1).
2. Revocation wording corrected: deleting the role blocks new access immediately; an in-progress session expires within the hour (AWS-7).
3. Step 2 headline reworded: likely waste + estimated saving labelled as an estimate, confirmed vs to-verify findings separated (AWS-1, TEC-3); added the disclosure that confirming individual resources needs a second read-only permission set, asked for in writing only if the client proceeds (AWS-1, TEC-2, OPS-2, CLD-5).
4. Step 3 report bullet: "every confirmed finding… plus a short list of suspects we could not confirm" (TEC-3).
5. Step 3 fix list split by reversibility with per-fix conditions: scheduling only for client-confirmed non-production systems after overnight-job checks (TEC-6); rightsizing on a full month of peak data, in an agreed window, backup first (TEC-5); tiering with retrieval/minimum-duration trade-offs stated (TEC-7).
6. Deletion safeguard process added: tag-and-quarantine ≥7 days, safety copy retained 30 days, per-item written approval, restore window (TEC-1, OPS-3, OPS-4; replaces AWS-2's false claim).
7. Fix-stage access paragraph added: two written options, no standing write access (TEC-4, OPS-1, AWS-6).
8. Fix-list approval machinery added: per-line resource/saving/risk/downtime/rollback/window, named authorised approver, signed list as the record (OPS-6).
9. Change-window and same-day post-fix verification paragraph added (OPS-7).
10. Incident-handling paragraph added: restore first, tell the client straight away, no "risk-free" pretence (OPS-8).
11. 30-day check reworded to targeted-resource before/after measurement; whole-bill movement reported separately; no credit for falls JSM didn't cause (TEC-8).
12. Cost-data retention paragraph added: 90 days after the final report, then deleted; earlier deletion on request with written confirmation (OPS-10).
13. Price scope aligned: one AWS organisation, or one Azure subscription / subscriptions under one management group where that route applies; larger estates quoted on the free check call before any commitment (CLD-4, TEC-9, TEC-11).
14. FAQ: access-safety answer aligned to the disclosure in (1) and the corrected revocation wording (AWS-3, AWS-7); timeline answer qualified — 5 business days from data being visible, 24–48h AWS population delay disclosed (TEC-10, AWS-10).

**`access-howto.md`**
15. Short version: the one-sentence write-access treatment replaced with the full arrangement — written scope, least privilege, time-boxed, client-executed alternative (OPS-5); closing line now points to the fix-safeguards section.
16. AWS Step 1 justification corrected: Activate IAM Access gates the Billing console pages, not all billing access (AWS-4).
17. AWS management-account paragraph expanded: member-account limits, Cost Explorer root enablement + ~24h population, MSP-held-billing fallback (AWS-5).
18. AWS: optional second step added — the read-only resource/metrics role (ViewOnlyAccess or scoped list) for the resource-by-resource report (AWS-1, TEC-2).
19. AWS "what this lets us see" now discloses viewable payment instrument, tax registrations and account billing information (AWS-3).
20. AWS switch-off wording corrected: delete + confirm, sessions expire within the hour, Revoke active sessions for instant cut-off (AWS-7); the same correction applied to the short-version paragraph at the top of the guide.
21. Azure steps: guest-invitation step written in (type the full email in Select members; JSM accepts; delete the guest at the end) (CLD-1).
22. Azure management-group paragraph replaced: per-subscription is the reliable route; MG works only for EA/pay-as-you-go, excludes reservation/Marketplace purchases, EA "AO view charges" caveat (CLD-3).
23. Azure "what it cannot do" gained the support-ticket footnote (CLD-2) and a "confirming a specific finding" paragraph — portal confirmation or optional Reader role for the review period (CLD-5).
24. New section "If you later approve fixes": the two execution routes plus the deletion safeguard and incident path in summary (OPS-1, OPS-4, OPS-8).
25. "Your control" list: the unkeepable "we'll confirm we've stopped using it" replaced with a dated, written end-of-access + data-deletion confirmation (OPS-9); cost-data 90-day retention paragraph added (OPS-10); the single-line housekeeping replaced with the four-step closing checklist covering BOTH roles, the 30-day-check timing, and the Azure guest deletion (OPS-11).

**`linkedin-pack.md`**
26. Post B: headline result reworded as likely waste + labelled estimate (TEC-3); fix-list line now "every confirmed finding, resource by resource" (TEC-3); "prove what actually fell" replaced with re-measurement of the exact changed resources, before/after (TEC-8); revocation softened to "revoke yourself at any time" (AWS-7); fix-access one-liner added (OPS-1).
27. Outreach message: findings softened to "looks wasted… confirm each finding properly" and the 30-day check reworded to the same resources before/after (TEC-3, TEC-8); revocation softened (AWS-7); fix-access one-liner added (OPS-1). The short connection note needed no change.

**Study `cloud-waste-fix-sprint-2026-12-17.md` (internal)**
28. Offer step 1: access-model note added (billing-only = spend headline; resource findings need the second read-only set) (AWS-1, TEC-2).
29. Economics re-baselined: 14–20h typical, scenario hours updated, price confirmed viable at ~18h with the scope guards load-bearing (TEC-9).
30. Risk 3 mitigation rewritten: per-fix written approval with risk/rollback, quarantine + safety-copy deletion process, agreed windows, published incident path (OPS-3, OPS-4, OPS-8).

## P2 items recorded but not applied in this pass

AWS-8 (console label "AWS account → Another AWS account"; external-ID explanation), AWS-9 (managed-policy-can-change note), AWS-11 (tiering caveat in Post A — the service-page tiering fix landed via TEC-7), AWS-12 (Savings Plan commitment warning for the sales script/report template), CLD-6 (Flexera "IaaS/PaaS, self-estimated" qualifiers), CLD-7 (Azure revocation at the assignment's own scope — partly covered by the new closing checklist), CLD-8 (5 vs 10 minutes alignment), CLD-9 (Azure discount-lever naming in Post A), CLD-10 (Owner *or* User Access Administrator), TEC-12 (Azure Advisor line in the how-to — **not applied and disputed**: the Cloud team verified against the published role definition that Cost Management Reader *does* include Advisor recommendation reads, so the line stays), TEC-13 (the "led by an AWS Certified Solutions Architect – Associate" FAQ claim — placement flagged only; its truth was outside all four briefs and remains for Mo/factual check), OPS-12 (external-ID handling note; management-group caution — partly covered by CLD-3's replacement text).

---

---

## 1. AWS Team Review

Reviewer scope: every AWS-specific claim in `service-page-draft.md`, `linkedin-pack.md` and `access-howto.md`, plus AWS claims in `target-spec.md`, `first-batch-candidates.md` and the underlying study `~/workspace/marketing/feasibility/cloud-waste-fix-sprint-2026-12-17.md`, checked against current AWS documentation (docs.aws.amazon.com) on 17 Dec 2026. Policy references are to `AWSBillingReadOnlyAccess` v31 (edited 9 Dec 2026) unless stated otherwise.

Headline: the access *safety* story is mostly right — the policy exists, is read-only in effect, and the warning about the policy called "Billing" is correct. The *delivery* story is not: **billing-only access cannot deliver the resource-by-resource waste diagnosis the pack promises.** That is a P0 that affects the service page, the LinkedIn pack and the study's delivery model.

---

### Findings

| ID | Grade | File + exact claim | Verified correct fact (with source) | Suggested correction |
|---|---|---|---|---|
| AWS-1 | **P0** | `service-page-draft.md`: "We review the account and come back to you with the headline result: **the total waste we found**, the categories it sits in, and the estimated monthly saving" and "The full written report: **every finding, resource by resource, priced in A$/month**"; same promise in `linkedin-pack.md` ("find the spend you're paying for and not using — idle resources, orphaned storage, oversized instances") and study §1 ("idle and orphaned resources, rightsizing candidates"). | Billing-only access cannot establish most of this. `AWSBillingReadOnlyAccess` grants only billing/Cost Explorer read actions (`ce:GetCostAndUsage`, `ce:GetRightsizingRecommendation`, `ce:GetSavingsPlansUtilization*`, `ce:GetReservationUtilization`, `budgets:ViewBudget`, `invoicing:Get*`, etc.) — no `ec2:DescribeVolumes`/`DescribeSnapshots`, no CloudWatch `GetMetric*`, no Compute Optimizer, no Trusted Advisor actions. Source: AWS Managed Policy Reference, `AWSBillingReadOnlyAccess` — https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSBillingReadOnlyAccess.html. Cost Explorer shows *cost by usage type*, not resource state: an unattached EBS volume and an attached-but-idle one are indistinguishable in billing data, and nothing in billing data says a snapshot is orphaned (its parent instance is gone) or an instance is idle. Judging rightsizing/idleness needs utilisation: Compute Optimizer "analyzes your AWS resources' configuration and utilization metrics" from CloudWatch (CPU, network, disk; memory only with the CloudWatch agent), 14 days by default — https://aws.amazon.com/compute-optimizer/faqs and https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html for the `ce:` action set. Cost Explorer's own rightsizing recommendations are only "a subset" of Compute Optimizer's, EC2-only, and savings-positive only (Compute Optimizer FAQ, above). The one resource-level Cost Explorer view is heavily conditioned: "you can enable resource-level data for your chosen AWS services at daily granularity **for the past 14 days**", per-service opt-in in Cost Management Preferences, "available within 48 hours", top 5,000 most costly resources per service, and "not available for Savings Plans and Reservations utilization and coverage reports" — https://docs.aws.amazon.com/cost-management/latest/userguide/ce-resource-daily.html. So even that view cannot price a month of orphaned storage, and it still shows cost per resource ID, not attached/idle state. | Do not promise a resource-by-resource waste total from billing access alone. Replace with: "We review your billing and Cost Explorer data and come back with the headline result: the spend patterns that look wasteful, the categories they sit in, and an estimated range of monthly saving. Confirming individual resources — for example whether a disk is truly unattached or an instance is truly idle — needs a second, still read-only, set of permissions (resource describe, CloudWatch metrics and Compute Optimizer), which we will ask for separately, in writing, only if you proceed." And add a second optional role/policy in `access-howto.md` (e.g. `ViewOnlyAccess` job-function policy or a scoped custom policy: `ec2:Describe*`, `cloudwatch:GetMetricData/ListMetrics`, `compute-optimizer:Get*`, `support:DescribeTrustedAdvisorChecks` where a support plan exists) or re-scope the paid report to what billing data can prove. |
| AWS-2 | **P0** | `service-page-draft.md`: "Implementation of the safe fixes you approve in writing, one by one — **deleting orphaned volumes and snapshots**, scheduling non-production systems off out of hours, rightsizing clearly oversized instances, storage tiering. **Every fix is reversible.**" | False for the first item named. Deleting an EBS volume or an EBS snapshot is permanent — the data is gone; there is no undelete. Rightsizing and scheduling are reversible; deletion is not, and storage-tier moves can also carry minimum-duration charges and retrieval fees (see AWS-11). Calling deletion "reversible" in a paid service page is a dangerous mis-statement a client could rely on. | Replace with: "Implementation of the safe fixes you approve in writing, one by one — for example scheduling non-production systems off out of hours and rightsizing clearly oversized instances, which are reversible. Deleting orphaned volumes and snapshots is **permanent and cannot be undone**, so we only do it after you approve that specific resource in writing, and we recommend taking a final snapshot/export first where that applies." |
| AWS-3 | **P1** | `service-page-draft.md`: "It **cannot** change payment methods, buy anything, or **open your data (no files, no databases, no emails)**" and `access-howto.md`: "What it cannot do: … change payment methods or account settings … read any data inside your services". The pack never says what the role **can** see beyond costs. | The "cannot change / cannot read service data" half is correct — the policy has no S3 object, RDS, EC2 or other service-data actions, and no `payments:Update*`/`MakePayment`, no `budgets:ModifyBudget`, no Savings Plans purchase actions. But the policy is broader than "costs": v31 includes `payments:GetPaymentInstrument` and `payments:ListPaymentInstruments`, `tax:GetTaxRegistrationDocument` / `tax:ListTaxRegistrations`, `invoicing:GetInvoicePDF` / `GetEinvoiceDocument`, `purchase-orders:ViewPurchaseOrders`, `account:GetAccountInformation`, `billing:GetBillingDetails/GetCredits/GetContracts`. AWS's own summary: "`payments` – Retrieve financing, payment status, **payment instrument**, and connected account information", "`tax` – Retrieve registered tax information" — https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSBillingReadOnlyAccess.html and the managed-policies summary in search results for that policy. So the role can *view* payment instruments, tax registrations (e.g. ABN/tax IDs), invoice PDFs and account information. Omitting this in a pack whose selling point is "why it is safe" is a material omission. | Add one honest line to both files: "It can view billing details — including invoices, the payment method on file (view only, it cannot change or use it), tax registration details and account billing information. It cannot open the data inside your services — no files in S3, no database contents, no emails." If JSM does not need that breadth, ship a scoped custom policy instead of the managed policy and say so. |
| AWS-4 | **P1** | `access-howto.md` Step 1: "*(Without this switch, **no role can see billing at all** — it's an AWS rule, not ours.)*" | Overstated. AWS documents that the Activate IAM Access setting controls **console pages** only, and explicitly "doesn't control access to … **The Billing and Cost Management SDK APIs (AWS Cost Explorer, AWS Budgets, and AWS Cost and Usage Reports APIs)**", Cost Anomaly Detection pages, or the Savings Plans overview/inventory/purchase pages — https://docs.aws.amazon.com/cost-management/latest/userguide/ce-access.html (control-access-billing: "Activating access to the Billing and Cost Management console"). A role with `ce:Get*` can read Cost Explorer via API/CLI without the switch. The switch is still required for the console flow the pack describes, so the step stays — the justification is wrong. | Replace the parenthetical with: "*(Without this switch, no role can open the Billing and Cost Management **console pages** — it's an AWS rule, not ours. The switch grants nothing by itself; the role in Step 2 provides the actual permissions.)*" |
| AWS-5 | **P1** | `access-howto.md`: "**Using several AWS accounts?** Create the role in your **management (payer) account** — that's the one that sees the whole organisation's bill." Also `service-page-draft.md` price scope: "One AWS account/organisation". | Direction is correct — AWS: "The management account in AWS Organizations has full access to all Billing and Cost Management information for costs incurred by both the management account and member accounts. Member accounts only have access to their own cost and usage data in Cost Explorer" — https://docs.aws.amazon.com/cost-management/latest/userguide/ce-access.html. But three nuances are missing and will cause failed setups: (1) Cost Explorer must first be **enabled at the management-account level** (root user), which "enables Cost Explorer for all of your organization accounts" and data then takes ~24 hours to populate; the management account can also restrict member-account access via **Linked Account Access** in Cost Management Preferences. (2) Activate IAM Access (Step 1) must be done in the management account for this role. (3) A role in the management account still gives **billing data only** — it does not give resource state in member accounts (compounds AWS-1), and it does not help at all if the client is not in AWS Organizations / consolidated billing, or if the "management account" is operated by their MSP/reseller (common in the target segment in `first-batch-candidates.md`, e.g. candidates with incumbent managed-AWS providers — the pack gives those clients no alternative path). | Replace with: "Using several AWS accounts in AWS Organizations? Create the role in your **management (payer) account** — that is the only account that sees the whole organisation's bill; a role in a member account sees only that account's costs. Two one-time switches are also needed in that account: Activate IAM Access (Step 1) and Cost Explorer enabled by the root user (data appears within about 24 hours). If another provider manages your AWS billing, tell us — we will work out the right account with you on the check call." |
| AWS-6 | **P1** | `service-page-draft.md`: "Payment unlocks: … **Implementation of the safe fixes** you approve" vs `access-howto.md`: "This access covers the **review only**. If you later approve fixes, those are done **under separate arrangements** you agree with us in writing at that time." | Internally inconsistent, and the service page hides a second access grant. The billing role cannot stop/start/resize/delete anything, schedule anything, or change a storage tier — every fix needs new, write-level permissions (or the client doing it themselves). A client reading only the service page will reasonably assume the one role they created covers the whole sprint. | Add to the service page, in the fixes bullet: "Fixes need action access, which the review role deliberately does not have. Before any fix, we agree a separate, time-limited arrangement with you in writing — either a short-lived role scoped to the approved actions, or we guide your own team through the change on a call. No fix happens under the read-only review role." |
| AWS-7 | **P1** | `access-howto.md`: "**To switch it off:** IAM → Roles → select **JSM-Cost-Review** → **Delete**. Done — **access ends immediately**." and `service-page-draft.md`: "you can revoke it in one click at any time … **The moment you delete the role, our access ends completely.**" | Deleting the role is the correct revocation step and does prevent any new `AssumeRole`. It is not literally instant or one-click: console deletion requires selecting the role, choosing Delete and confirming by typing the role name; and temporary credentials from a session **already assumed** remain valid until they expire (default 1 hour, up to the role's maximum session duration of 12 hours) unless the client uses IAM's **Revoke active sessions**, which attaches the `AWSRevokeOlderSessions` deny policy. Source: IAM role-session/revocation documentation as summarised in AWS IAM guidance — temporary credentials "remain valid until they expire"; revoking active sessions is the mechanism to cut them off. For a low-risk billing role this is a small window, but "ends completely / the moment you delete" is a security claim the pack should not make unqualified. | Replace with: "To switch it off: IAM → Roles → select **JSM-Cost-Review** → **Delete**, and confirm. No new access is possible from that moment. (Any session already in progress expires on its own within an hour; for an instant cut-off, choose **Revoke active sessions** on the role before deleting it.) You can do this at any time, for any reason, without telling us." Apply the same softening to "revoke it in one click" in `service-page-draft.md` and `linkedin-pack.md` ("revoke it yourself at any time" is accurate). |
| AWS-8 | **P2** | `access-howto.md` Step 2: 'Choose **"Another AWS account"**' and '(The external ID is **a shared secret word** that stops anyone else from using the role.)' | Two small inaccuracies. (1) In the current console the trusted-entity type is **"AWS account"**, and only then do you select **"Another AWS account"** and enter the account ID — a client following the text literally looks for a top-level option that is not labelled that way. Source: IAM User Guide, creating a role for another AWS account / third-party access — https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html (external ID / confused deputy). (2) AWS does not treat the external ID as a password/secret: it is a unique identifier the third party supplies on `AssumeRole` to prevent the **confused deputy** problem; its protection depends on JSM generating a unique, unguessable value per client and keeping its own customer→external-ID mapping correct — it does not stop "anyone else" who learns both the role ARN and the external ID. | Change step 2–3 to: "Choose **AWS account**, then **Another AWS account**" and replace the parenthetical with: "(The external ID is a unique code we generate for you. It protects against the 'confused deputy' problem — it stops our account being tricked into using your role for someone else.)" Also state in the booking email spec that the external ID must be unique per client, never reused. |
| AWS-9 | **P2** | `service-page-draft.md` / `access-howto.md` throughout: the pack presents `AWSBillingReadOnlyAccess` as a fixed, known permission set ("view only"). | It is an **AWS managed** policy: AWS edits it unilaterally. It is already at v31, edited 9 Dec 2026, with read actions added as recently as Nov–Dec 2026 (e.g. `invoicing:GetEinvoiceDocument`, `payments:GetConnectedAccount/ListConnectedAccounts`). Source: https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSBillingReadOnlyAccess.html ("Edited time: December 09, 2026", "Policy version: v31"). Today's version contains no write actions, but JSM cannot promise clients the permission set will never change. | Add one line to `access-howto.md`: "This is an AWS-managed policy — AWS maintains it and occasionally adds new *view* permissions. You can see exactly what it allows at any time on the role's Permissions tab in IAM." |
| AWS-10 | **P2** | `service-page-draft.md`: "How long does it take? The review and headline result: **typically within 5 business days** of access being granted." | Achievable for service/account-level billing analysis, but not guaranteed for the resource-level part: if Cost Explorer was never enabled, data takes ~24 hours to populate; if resource-level daily data was never opted into (per service, in the management account), it takes "within 48 hours" to appear and then covers only the **last 14 days** — https://docs.aws.amazon.com/cost-management/latest/userguide/ce-resource-daily.html. A client who enables it on day 1 gives JSM, at day 5, at most a few days of resource-level data. | Qualify: "typically within 5 business days of access being granted — if Cost Explorer or resource-level data has to be switched on first, AWS can take 24–48 hours to populate it, and we will tell you if that pushes the date." |
| AWS-11 | **P2** | `linkedin-pack.md` Post A: "**Old storage tiers** — data that hasn't been touched in a year sitting on the most expensive tier" and `service-page-draft.md` fix list: "storage tiering" listed among "safe" fixes with no caveats. | The waste pattern is real (S3 Standard vs S3 Intelligent-Tiering / Glacier tiers), and no false percentage is claimed — but "safe fix" omits AWS's own conditions: S3 Glacier Flexible Retrieval and Deep Archive have minimum storage duration charges (90 / 180 days), per-request and retrieval fees, and retrieval times from minutes to hours; moving data that is then read can cost more than it saves. A tiering recommendation made from billing data alone (no access-pattern data — see AWS-1) is a guess. | Keep the Post A line; add to the service page fix list: "storage tiering where the access pattern supports it (archive tiers carry minimum storage periods and retrieval fees, which we show in the maths before you approve)." |
| AWS-12 | **P2** | Study §1/§4 and pack discount language: "Savings Plans / Reserved Instances gaps", "Discounts never switched on — no Savings Plans or reserved capacity on the steady, predictable part" (`linkedin-pack.md` Post A #5); study: "no Reserved Instance / Savings Plan purchases in the client's name without their own payment action" and service page: "We never buy Reserved Instances or Savings Plans in your name". | The restraint claims are correct and important: the billing role has no purchase actions, Savings Plans "can't be cancelled during the term" and are a 1- or 3-year $/hour commitment — https://docs.aws.amazon.com/savingsplans/latest/userguide/sp-ris.html. Discount ceilings, if ever quoted to clients, must use AWS's figures: Compute Savings Plans up to 66% off On-Demand, EC2 Instance Savings Plans and Standard RIs up to 72% (same source). The pack currently quotes no percentages — good; keep it that way. One gap: Cost Explorer purchase recommendations are generated from recent usage (7/30/60-day lookbacks) and the pack does not warn that a recommendation is not a guarantee of saving if usage drops. | No wording change required in the pack. Add to the report template / sales script (not the public pages): "A Savings Plan is a 1- or 3-year commitment you cannot cancel. We show you the recommendation and the maths; the purchase decision — and the commitment — is yours." Never quote a discount above 66% (Compute SP) / 72% (EC2 Instance SP / Standard RI). |

---

### Verified correct — do not change

- **The policy exists and is view-only in effect.** `AWSBillingReadOnlyAccess` is a real AWS managed policy, ARN `arn:aws:iam::aws:policy/AWSBillingReadOnlyAccess`, description "Allows users to view bills on the Billing Console" — https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSBillingReadOnlyAccess.html. Its actions are Get/List/View/Describe only: no resource create/modify/delete, no budget creation/modification, no payment changes, no purchases.
- **Cost Explorer, budgets view, SP/RI utilisation view and invoices ARE included** (the access-howto "What this lets us see" list is accurate): `ce:GetCostAndUsage`, `ce:GetCostAndUsageWithResources`, `ce:GetRightsizingRecommendation`, `ce:GetSavingsPlansUtilization/Coverage` and purchase-recommendation reads, `ce:GetReservationUtilization/Coverage`, `budgets:ViewBudget`/`DescribeBudgetActions`, `invoicing:GetInvoicePDF`/`ListInvoiceSummaries`. Sources: the policy document above and https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html.
- **The "Billing" policy warning is correct.** The job-function policy `Billing` (`arn:aws:iam::aws:policy/job-function/Billing`) "Grants permissions for billing and cost management. This includes viewing account usage and **viewing and modifying budgets and payment methods**", including `budgets:ModifyBudget`, `budgets:CreateBudgetAction`, `payments:CreatePaymentInstrument`, `payments:MakePayment` — https://docs.aws.amazon.com/aws-managed-policy/latest/reference/Billing.html. The pack's ⚠️ warning must stay.
- **The root-user activation step is correct in procedure and wording.** AWS: sign in as root → navigation bar, account name → **Account** → **IAM User and Role Access to Billing Information** → **Edit** → **Activate IAM Access** → **Update**; "IAM users and roles … can't access the Billing and Cost Management console by default … To grant access, the AWS account root user must first activate IAM access", and activation alone grants no permissions (the policy is also needed) — https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-account-iam.html. Only the justification sentence is wrong (AWS-4).
- **Cross-account role + external ID is the right pattern, in the right order** (trust first via role creation, permissions policy attached during creation, ARN returned to JSM): IAM → Roles → Create role → AWS account / Another AWS account → account ID + Require external ID → attach policy → name → send ARN. Minor label fix only (AWS-8).
- **"Cannot create budgets / cannot buy Savings Plans or reserved instances / cannot start, stop, resize or delete any resource"** — all true for this policy (no such actions present).
- **Management-account direction** — a role in the management (payer) account is the only single role that sees the whole organisation's bill; member-account roles see only their own account (AWS-5 is about missing nuance, not wrong direction).
- **No AWS discount percentage is misstated anywhere in the pack** — the pack quotes none. AWS ceilings for future use are in AWS-12.
- `target-spec.md` and `first-batch-candidates.md` make **no checkable AWS technical claims** beyond "company uses AWS" evidence statements (hosting/case-study/job-ad citations, each with a source URL); nothing in them contradicts AWS documentation. Their spend figures are explicitly labelled inferred.

---

### Per-file verdicts (AWS aspects only)

| File | Verdict |
|---|---|
| `access-howto.md` | **Ship after P0/P1 fixes** — the procedure itself is sound; needs AWS-3 (disclose payment/tax visibility), AWS-4 (console-only switch), AWS-5 (management-account nuance), AWS-7 (revocation wording) and AWS-8 (console label / external ID). No P0 of its own. |
| `service-page-draft.md` | **Needs rework** — contains both P0s (AWS-1 promise the access cannot keep; AWS-2 "every fix is reversible") plus AWS-3 and AWS-6. Do not publish until the offer is either re-scoped to billing-data findings or a second read-only inspection role is added to the model. |
| `linkedin-pack.md` | **Ship after P0 fixes** — inherits AWS-1 (the outreach message promises idle/orphaned/oversized findings) and the "revoke in one click" line (AWS-7); Post A's five leak categories are fair as education, provided the service behind them is re-scoped per AWS-1. |
| Study (`cloud-waste-fix-sprint-2026-12-17.md`) | **Needs rework (delivery model)** — §1 and the economics assume "native cost tools only" at A$0 tooling can find idle/orphaned resources and rightsizing candidates in 4 review hours. Per AWS-1 that requires the extra describe/CloudWatch/Compute Optimizer permissions (and, for Trusted Advisor cost checks, a Business/Enterprise support plan the client may not have). Re-cost delivery after the access model is fixed. |
| `target-spec.md` / `first-batch-candidates.md` | **Ship as-is (AWS aspects)** — no AWS technical claims to correct. |

**Counts: P0 = 2, P1 = 5 (AWS-3 to AWS-7), P2 = 5 (AWS-8 to AWS-12).**
## 2. Cloud Team Review (Azure & General)

Scope checked: the Azure and general-cloud claims in `service-page-draft.md`, `linkedin-pack.md` and `access-howto.md`, plus the Azure/general claims in `target-spec.md`, `first-batch-candidates.md` and the feasibility study (`~/workspace/marketing/feasibility/cloud-waste-fix-sprint-2026-12-17.md`). Every finding below was checked against Microsoft Learn or Flexera's own 2025 report materials on 17 Dec 2026.

**Headline:** the core role choice is right — Cost Management Reader is the correct least-privilege role, and the pack's description of what it can view (including budgets and export settings) matches Microsoft's own wording. But the Azure howto, as written, does not work end-to-end for what JSM actually is — an external company — because the guest-invitation step is missing entirely. That, plus an undisclosed write permission inside the "view-only" role and unsupported management-group cases, must be fixed before any client sees the Azure section.

---

### CLD-1 — P0 (wrong/dangerous, must-fix) — The external-identity step is missing: JSM does not exist in the client's tenant

- **FILE:** `access-howto.md`, Azure section, steps 1–5. Exact claim: *"On the Members tab, choose "User, group, or service principal" and select the account we nominate in your booking email."* The same gap sits behind `service-page-draft.md`: *"Azure: the built-in Cost Management Reader role on your subscription"* — presented as if JSM's account is simply there to be selected.
- **Verified fact:** JSM is an external identity. A person can only be selected for an Azure role assignment if they exist in the client's Microsoft Entra ID tenant. Microsoft's documented flow for external collaborators is Microsoft Entra B2B: the client first adds/invites the person as a **guest user** in their directory, and *"for the guest user to be able to access your directory, they must complete the invitation process"* — i.e. JSM must receive and accept the invitation email and consent/redemption flow before the access works. Microsoft does document a shortcut — a guest not yet in the directory can be invited directly from the **Select members** pane by typing their full email address, which adds them to the directory, assigns the role and sends the invite in one action — but the pack never mentions typing an email address, an invitation arriving, or JSM having to accept anything. A client following the five steps literally will open the members picker, not find "the account we nominate", and stall. The alternative Microsoft route for service providers, **Azure Lighthouse**, lets JSM's own-tenant users work on delegated subscriptions without guest accounts, but it requires the client to deploy a delegation (ARM template / managed-service offer) — also not mentioned anywhere in the pack. Sources: Microsoft Learn, "Assign Azure roles to external guest users using the Azure portal" (https://raw.githubusercontent.com/ChrisSidebotham/azure-docs/main/articles/role-based-access-control/role-assignments-external-users.md); Microsoft Learn, "Add B2B collaboration users" (https://docs.azure.cn/en-us/entra/external-id/add-users-administrator); Microsoft Learn, "Cross-tenant management experiences — Azure Lighthouse" (https://learn.microsoft.com/en-in/azure/lighthouse/concepts/cross-tenant-management-experience).
- **SUGGESTED CORRECTION** (insert as a new step 3½ in the Azure section, and mirror one line on the service page): *"One thing to know first: we are outside your organisation, so Azure treats our reviewer as a guest. When you reach the Members tab, type the full email address we nominate in your booking email — Azure will invite that person as a guest in your Microsoft Entra ID and assign the role in the same step. We then accept the invitation email at our end. Until we accept, the access isn't live — so if we haven't confirmed within a business day, tell us. No guest account, no access: if you later remove the role assignment (below) and delete the guest user, nothing of ours remains in your directory."*

### CLD-2 — P1 (inaccurate/risky, should-fix) — "View-only / cannot change anything" is not strictly true: Cost Management Reader includes `Microsoft.Support/*`

- **FILE:** `service-page-draft.md`: *"This access can see your costs and usage. It cannot change, stop, restart, resize or delete anything."* And `access-howto.md`: *"What it cannot do: create or change budgets or exports; change, stop or delete any resource; open your data — the role has no data access at all."*
- **Verified fact:** the role's resource and cost permissions are indeed read-only and it has **no DataActions** (no data-plane access at all — the "cannot open your data" claim is correct). But Microsoft's published role definition also includes the action `Microsoft.Support/*`, described by Microsoft as **"Create and update a support ticket"** / "Create and manage support tickets". So the holder *can* do one write action inside the client's tenant: open and manage Microsoft support requests in the client's name. It cannot change, stop or delete any resource, budget or export — but the absolute "view-only / cannot change anything" wording will fail the first competent client security review, and it fails on the pack's own honesty standard. Source: Microsoft Learn, "Azure built-in roles for Management and governance" — Cost Management Reader definition, role ID `72fafb9e-0641-4937-9268-a91bfd8191a3` (https://learn.microsoft.com/en-my/azure/role-based-access-control/built-in-roles/management-and-governance).
- **SUGGESTED CORRECTION:** *"It cannot change, stop, restart, resize or delete any of your resources, and it cannot change budgets, exports or payment details. One honest footnote: like most Azure reader roles, it technically includes Microsoft's support-ticket permission, so it could open a Microsoft support request. We will never do that under this review — and removing the role removes that too."*

### CLD-3 — P1 (inaccurate/risky, should-fix) — Management-group assignment is presented as universal; for many current Azure customers it does not work in Cost Management at all

- **FILE:** `access-howto.md`: *"Several subscriptions? Either repeat the steps per subscription (5 minutes each), or assign the role once at your management group so it covers them all — your choice."*
- **Verified fact:** Cost Management Reader **is** assignable at management-group scope (see Verified correct below), but Microsoft Learn states plainly: *"Management groups aren't currently supported in Cost Management features for Microsoft Customer Agreement subscriptions"*, management groups are also **not supported in CSP scopes**, and management-group views only include **usage-based charges — purchases such as reservations and third-party Marketplace offerings aren't included**. Older supported hierarchies are limited to management groups containing up to 3,000 EA / Pay-as-you-go / Microsoft internal subscriptions, and for Enterprise Agreement customers the **"Account owners can view charges" (AO view charges)** setting must be enabled before RBAC holders can see costs at these scopes. Since most new direct Azure customers are on a Microsoft Customer Agreement, the pack's "your choice" fallback will, for a large share of real clients, produce an assignment that succeeds and a cost view that shows nothing. Sources: Microsoft Learn, "Understand and work with Cost Management scopes" (https://learn.microsoft.com/azure/cost-management-billing/costs/understand-work-scopes).
- **SUGGESTED CORRECTION:** *"Several subscriptions? The reliable way is to repeat the steps per subscription. If your subscriptions sit under a management group **and** your billing is an Enterprise Agreement or pay-as-you-go (not a Microsoft Customer Agreement or a CSP arrangement), you can instead assign the role once at the management group — with two limits: the management-group view excludes purchases such as reservations and Marketplace items, and EA customers may first need 'Account owners can view charges' switched on. Not sure which agreement you're on? Ask us on the check call and we'll tell you which route applies."*

### CLD-4 — P1 (inaccurate/risky, should-fix) — Price scope contradicts the howto: "one Azure subscription" vs a management-group assignment that covers every subscription

- **FILE:** `service-page-draft.md`, Price: *"A$1,999 including GST — fixed. One AWS account/organisation or one Azure subscription scope."* Versus `access-howto.md` (quoted in CLD-3) offering a single management-group assignment covering all subscriptions.
- **Verified fact:** this is an internal inconsistency, not a documentation question: a management-group assignment rolls up **all** subscriptions under that group. As written, a client can hand over an entire multi-subscription estate under the management-group option while the price page says the fee covers one subscription — JSM either under-delivers (reviews one subscription after being given all of them) or under-charges (reviews all of them for the one-subscription price). The AWS side has the same shape (management/payer account = whole organisation, also priced as one unit), so the Azure wording should be aligned deliberately, not by accident.
- **SUGGESTED CORRECTION:** pick one and use it in both files, e.g.: *"A$1,999 including GST — fixed. Covers one Azure subscription, or the subscriptions under one management group where that route applies (see the access guide). If your estate is larger than that, we'll tell you on the free check call what it would cost before you commit to anything."*

### CLD-5 — P1 (inaccurate/risky, should-fix) — Cost Management Reader alone cannot substantiate the promised resource-by-resource findings (orphaned, idle, utilisation)

- **FILE:** `service-page-draft.md`: *"Idle servers, orphaned disks and snapshots…"* and *"The full written report: every finding, resource by resource…"*; `linkedin-pack.md` Post A categories 1–3 (orphaned storage, 24/7 dev/test, peak-sized instances).
- **Verified fact:** Cost Management Reader grants cost/usage reads (`Microsoft.Consumption/*/read`, `Microsoft.CostManagement/*/read`), subscription and resource-group *listing*, and read access to **Azure Advisor configurations and recommendations** — and nothing else. It grants no general **Reader** access to resources: JSM cannot inspect a managed disk's attachment state, a VM's configuration, or Azure Monitor utilisation metrics with this role alone. In practice the Azure findings would rest on (a) cost-by-resource data and (b) Advisor's cost recommendations (which do flag rightsizing/shutdown candidates, unattached disks and reservation/Hybrid Benefit opportunities) — not on independent verification of each resource. A client who asks "how do you know this disk is orphaned?" cannot be answered from this role alone. Sources: role definition as in CLD-2; Microsoft Learn scopes guide capability table — Cost Management Reader can *view* cost-saving recommendations but *"Act on cost-saving recommendations: No (needs resource access)"* (https://learn.microsoft.com/azure/cost-management-billing/costs/understand-work-scopes).
- **SUGGESTED CORRECTION:** either narrow the promise or add the honest second step, e.g. in the howto: *"This role shows us what everything costs and what Azure Advisor recommends. For a small number of findings — for example confirming a disk is genuinely unattached before anyone deletes it — we may ask you to confirm the resource's status in your own portal, or, only if you're comfortable, add the plain Reader role for the review period. We will never ask for more access than the finding needs, and the same removal steps switch any of it off."* And on the service page, change "resource by resource" for Azure to "resource by resource, from your cost data and Azure Advisor's recommendations".

### CLD-6 — P2 (polish) — Flexera figures are the right numbers, quoted slightly wider than Flexera states them

- **FILE:** `service-page-draft.md` and `linkedin-pack.md` Post A: *"27% of cloud spend is wasted"* / *"organisations estimate 27% of cloud spend is wasted"*, and *"84% of organisations say managing cloud spend is their top cloud challenge."* Study: *"…organisations estimate 27% of cloud spend is wasted (stable 27–32% since 2019), and 84% say managing cloud spend is their top cloud challenge."*
- **Verified fact:** both numbers are Flexera's real 2025 figures (759 respondents, winter 2024): Flexera's own report page says organisations are *"expanding FinOps teams… to recapture the 27% of cloud spend that continues to be wasted"* and *"Managing cloud spend (84%) and security (77%) remain top of mind… for the third year in a row, managing cloud spend (84%) is maintaining its number one spot"*. Two qualifiers the pack drops: (1) the 27% is respondents' **self-estimate for IaaS and PaaS spend** specifically (Flexera separately reports 24% wasted *software* spend in public cloud) — it is not a measured figure for all cloud spend; (2) the 84% is the share who **cite managing cloud spend as a challenge**, which ranks it #1 among challenges — close to, but not identical to, each organisation calling it *their* top challenge. Source: Flexera 2025 State of the Cloud report page (https://info.flexera.com/CM-REPORT-State-of-the-Cloud-2025-Thanks).
- **SUGGESTED CORRECTION:** *"Industry research (Flexera 2025 State of the Cloud) estimates 27% of IaaS and PaaS cloud spend is wasted — organisations' own estimate — and 84% of organisations cite managing cloud spend as a cloud challenge, ranking it their number-one challenge for the third year running."* Apply the same qualifier in the study, and drop or soften "(stable 27–32% since 2019)" to "(27% in both 2024 and 2025, down from a 32% high earlier in the decade)" unless a primary Flexera source for the longer run is added.

### CLD-7 — P2 (polish) — Revocation steps are correct for a subscription assignment, wrong-scope for a management-group assignment; "one click" and "ends completely" overstate

- **FILE:** `access-howto.md`: *"To switch it off: Subscriptions → your subscription → Access control (IAM) → Role assignments → select our assignment → Remove. Access ends immediately."* `service-page-draft.md` / `linkedin-pack.md`: *"you can revoke it in one click at any time"* / *"our access ends completely."*
- **Verified fact:** the stated steps match Microsoft's documented removal flow exactly (open Access control (IAM) at the scope, Role assignments tab, tick the assignment, **Remove**, confirm **Yes**) — for an assignment made **at that subscription**. Microsoft also documents that an **inherited** assignment cannot be removed at a child scope: if the role was assigned at the management group (the option the same page offers), the client must open IAM **at the management group** to remove it, and will hit an error message if they follow the subscription steps. Removal also requires role-assignment delete permission (e.g. Owner / User Access Administrator), and it is a short sequence of clicks, not one. Finally, removing the assignment ends the *cost access*, but the B2B **guest user object remains in the client's Entra ID** until someone deletes it — "ends completely" is only true once both are done. Source: Microsoft Learn, "Remove Azure role assignments" (https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-remove).
- **SUGGESTED CORRECTION:** *"To switch it off: go to the same place you assigned it — your subscription (or your management group, if you assigned it there) → Access control (IAM) → Role assignments → tick our assignment → Remove → Yes. Our cost access ends as soon as you do. For a complete clean-up, also delete our guest user under Microsoft Entra ID → Users. We'll remind you to do both at the end of the review."* Replace "revoke it in one click" on the service page and in LinkedIn Post B with "revoke it yourself at any time, in about a minute".

### CLD-8 — P2 (polish) — "About 5 minutes" is the click-time for an internal user, not the end-to-end time for an external guest

- **FILE:** `access-howto.md` heading: *"If you're on Microsoft Azure (about 5 minutes)"* and *"(5 minutes each)"* per subscription; `service-page-draft.md` says the instructions for either cloud take *"about 10 minutes"*.
- **Verified fact:** the five portal steps themselves are a few minutes **once the person already exists in the tenant**. End-to-end for JSM there is additionally: the guest invitation being sent and **accepted by JSM** (CLD-1 — a human step at JSM's end, outside the client's 5 minutes), any client-side external-collaboration restrictions that block guest invites, and normal Azure RBAC propagation before the assignment is usable. The two files also disagree with each other (5 minutes vs 10 minutes for the same Azure task).
- **SUGGESTED CORRECTION:** *"If you're on Microsoft Azure (about 5 minutes of clicking at your end, plus our invitation acceptance)"* and align the service page to: *"…using step-by-step instructions we send you (about 10 minutes at your end for AWS; about 5 minutes for Azure, plus a guest invitation we need to accept at ours)."*

### CLD-9 — P2 (polish) — Waste categories are fair for Azure, but the discount category misses Azure's own levers and uses AWS vocabulary

- **FILE:** `linkedin-pack.md` Post A, item 5: *"Discounts never switched on — no Savings Plans or reserved capacity on the steady, predictable part of the workload."* Categories 1–4 use "instances" throughout (e.g. service page: *"instances sized for a peak that passed"*).
- **Verified fact:** the five categories themselves are accurate for Azure as well as AWS — unattached managed disks and snapshots do keep billing after a VM is deleted, dev/test VMs running 24/7, oversized VMs, and data left on Premium/hot tiers are all standard Azure waste, and Azure Advisor flags the same classes. But on Azure the discount levers have specific names a knowledgeable reader will look for: **Azure reservations**, **Azure savings plan for compute**, **Azure Hybrid Benefit** (applying existing Windows Server / SQL Server licences — often the single largest Azure discount, and not a "switch-on" of a purchase at all), and **Azure dev/test pricing**. "Instances" is AWS vocabulary; Azure readers say "virtual machines". As written, the Azure half of the audience may read the post as AWS-first with Azure bolted on.
- **SUGGESTED CORRECTION:** *"…5. **Discounts never switched on** — no reservations or savings plans on the steady, predictable part of the workload, and licences you already own (Azure Hybrid Benefit on Azure) never applied."* And use "servers / virtual machines" in the cross-cloud copy, reserving "instances" for AWS-only contexts.

### CLD-10 — P2 (polish) — "Signed in as a subscription Owner" is sufficient but narrower than the truth

- **FILE:** `access-howto.md`: *"You (or your IT person) do this once, signed in as a subscription Owner."*
- **Verified fact:** assigning or removing a role requires `Microsoft.Authorization/roleAssignments/write` / `delete` permission, held by **Owner** *or* **User Access Administrator** (and Role Based Access Control Administrator). Owner works exactly as described — nothing in the pack is wrong — but a client whose admin holds only User Access Administrator may wrongly conclude they cannot do it. Source: Microsoft Learn, "Remove Azure role assignments" prerequisites and "Assign Azure roles to external guest users" prerequisites (URLs in CLD-1 / CLD-7).
- **SUGGESTED CORRECTION:** *"…signed in as a subscription Owner (or with the User Access Administrator role — either can assign roles)."*

---

### Verified correct

- **The howto's central claim about budgets and exports is accurate, in Microsoft's own words.** Microsoft's description of Cost Management Reader is literally *"Can view cost data and configuration (e.g. budgets, exports)"*, and the Cost Management capability table confirms: view cost data (Cost Analysis, Forecast) ✅, view cost configuration (budgets, exports) ✅, view cost-saving recommendations ✅; create/manage budgets ❌, create/manage exports ❌, manage alerts ❌, create shared views ❌. The howto's *"your budgets and export settings (view only)"* and *"cannot do: create or change budgets or exports"* are exactly right. One limit worth knowing (not claimed anywhere in the pack, so no correction needed): the role **does not provide access to invoices** — Microsoft states this explicitly for both Cost Management Reader and Contributor.
- **"Azure Advisor's cost-saving recommendations"** — correct: the role includes `Microsoft.Advisor/recommendations/read` and `Microsoft.Advisor/configurations/read`, and the scopes guide lists viewing recommendations as a Reader capability while acting on them requires separate resource access.
- **"No data access at all" (data-plane)** — correct: the role definition has **zero DataActions**. It cannot open files, databases or emails. (The one write exception is support tickets only — see CLD-2.)
- **Assignable at subscription AND management group** — correct as far as assignability goes: the role's assignable scope is `/` (root), and Microsoft's practical guidance is to assign it at the management group, subscription or resource group whose costs are to be inspected. The problem is not assignability, it is that Cost Management itself does not support the management-group scope for MCA/CSP customers and excludes purchase charges there (CLD-3).
- **The warning against the three bigger roles is accurate.** Microsoft: **Contributor** *"grants full access to manage all resources"* (everything except assigning roles); **Owner** is the same *plus* the ability to assign roles in Azure RBAC; **Cost Management Contributor** *"can view costs and manage cost configuration (e.g. budgets, exports)"* — i.e. it can create and change budgets and exports. The howto's *"those roles can change things. We don't want them and don't need them"* is a fair characterisation of all three.
- **Revocation mechanics for a subscription-scope assignment** — the howto's steps reproduce Microsoft's documented portal flow (IAM → Role assignments → select → Remove → Yes). Caveats are scope-of-assignment and the leftover guest object only (CLD-7).
- **Flexera headline numbers** — 27% and 84% are Flexera 2025's real figures (see CLD-6 for the two qualifiers to add).
- **Waste categories** — orphaned storage, 24/7 dev/test, peak-sized capacity and stale storage tiers are genuine, common Azure waste classes, consistent with what Azure Advisor itself flags; only the discount-lever naming needs Azure-specific polish (CLD-9).
- **`target-spec.md` and `first-batch-candidates.md`** — no Azure technical claims to fault: they name Azure only as a platform-evidence signal (partner pages, job ads, case studies), which is a fair use, and neither file repeats the access or scope claims above.

### Per-file verdict (Azure / general aspects only)

| File | Verdict |
|---|---|
| `access-howto.md` | **Needs rework** (Azure section) — CLD-1 (P0) means the instructions do not complete for an external company as written; CLD-3, CLD-5 and CLD-7 must land in the same edit. |
| `service-page-draft.md` | **Ship after P0 fixes** — adopt the CLD-1 guest line, the CLD-2 support-ticket footnote, and resolve the CLD-4 scope/price contradiction before publishing. |
| `linkedin-pack.md` | **Ship as-is** — no Azure mechanics are described; apply the CLD-6 stat qualifier and CLD-7/CLD-9 wording polish at the next edit, none of it blocks posting. |
| `target-spec.md` | **Ship as-is** (Azure/general aspects). |
| `first-batch-candidates.md` | **Ship as-is** (Azure/general aspects). |
| Feasibility study | **Ship as-is** as an internal document; add the CLD-6 Flexera qualifiers if its figures are ever quoted externally. |

*Sources (all accessed 17 Dec 2026): Microsoft Learn — Cost Management scopes guide; Azure built-in roles for Management and governance (Cost Management Reader, ID 72fafb9e-0641-4937-9268-a91bfd8191a3); Assign Azure roles to external guest users; Add B2B collaboration users; Azure Lighthouse cross-tenant management; Remove Azure role assignments; Azure built-in roles (Contributor/Owner). Flexera — 2025 State of the Cloud Report page, info.flexera.com.*
## 3. Technical Team Review (Delivery)

Scope of this review: can JSM actually deliver what the pack promises, at A$1,999 incl. GST and at the study's 10–14 hour estimate? Short answer: the commercial shape is deliverable, but **not on the access the pack asks for, and not with the safety wording the pack uses**. Two of the pack's load-bearing claims — "Every fix is reversible" and a quantified waste result from billing-only access — are not true as written. Both are fixable, mostly with honest wording plus one extra read-only permission set. Details below.

---

### TEC-1 — "Every fix is reversible" is false for deletions

- **GRADE:** P0 — wrong/dangerous, must fix
- **FILE:** `service-page-draft.md`
- **CLAIM (exact):** "Implementation of the safe fixes **you approve in writing, one by one** — deleting orphaned volumes and snapshots, scheduling non-production systems off out of hours, rightsizing clearly oversized instances, storage tiering. Every fix is reversible."
- **ASSESSMENT:** Deleting is not reversible. Once an EBS volume, an Azure managed disk, or a snapshot is deleted, the data is gone — there is no undelete, no recycle bin by default, and no rollback. A snapshot can also be the only remaining copy of a decommissioned server's data, the base of an AMI, a disaster-recovery copy, or subject to a retention/legal-hold expectation the client has forgotten about. Billing data cannot tell us any of that. The study repeats the same error as a risk control ("fixes are reversible-only in v1"), so the flaw is in the delivery model, not just the copy. If a client deletes — or we delete — the wrong snapshot on the strength of "every fix is reversible," the loss is permanent and the pack's own words will be quoted back at JSM.
- **SUGGESTED CORRECTION:** Split the list by reversibility and add the pre-delete safeguard: "Scheduling systems off out of hours, rightsizing and storage tiering can be undone. Deleting a volume or snapshot cannot — so before anything is deleted, we list it, you confirm in writing that the data is not needed, and where there is any doubt we take a final snapshot and keep it for an agreed period before deletion. Nothing is deleted on the first pass."

### TEC-2 — Billing-only access cannot produce several of the promised findings

- **GRADE:** P0 — undeliverable promise, must fix
- **FILE:** `service-page-draft.md` and `access-howto.md`
- **CLAIM (exact):** Service page: "AWS: an IAM role with the AWS managed policy AWSBillingReadOnlyAccess — billing and Cost Explorer, view only." / "Azure: the built-in Cost Management Reader role on your subscription." Access how-to: "To review your cloud costs, we need to see your billing data — nothing more."
- **ASSESSMENT:** This is the central delivery problem. Per finding type:
  - **Billing-derivable (OK):** spend by service/account/region; cost per resource ID *where Cost Explorer resource-level data has been enabled*; Savings Plan / Reserved Instance utilisation and coverage; a first-pass discount-gap estimate; run-hours totals (e.g. an instance billed ~730 hrs/month is clearly running 24/7).
  - **Not billing-derivable (promised, but not obtainable from this access):**
    - *Orphaned volumes* — Cost Explorer may show a volume ID still costing money, but it cannot show attachment state. Proving a volume is unattached needs `ec2:DescribeVolumes` (AWS) or disk read access (Azure), which neither billing role grants.
    - *Orphaned snapshots* — needs `ec2:DescribeSnapshots` plus checks against AMIs and volume history. Billing shows snapshot cost in aggregate/per-resource at best; it cannot show what a snapshot belongs to or whether an AMI depends on it.
    - *Idle instances* — needs CPU/network utilisation metrics (CloudWatch / Azure Monitor) over at least 14–30 days. Billing shows the instance ran and what it cost, not whether it did anything.
    - *Rightsizing candidates (validated)* — Cost Explorer rightsizing recommendations, where enabled, give a starting hint for some EC2 instances, but they are not a safety case. Validating a rightsize needs performance baselines (CloudWatch metrics, memory — which CloudWatch does not even collect by default without an agent), instance metadata, and licence/architecture constraints. Azure Advisor rightsizing similarly sits outside Cost Management Reader.
    - *Storage last-access / tiering candidates* — needs S3 analytics/Storage Lens or Azure storage metrics. Billing shows what a storage class costs, not when the data was last touched.
  - In other words: on billing-only access we can honestly say "you are spending A$X/month on EBS volumes and A$Y on snapshots." We **cannot** honestly say "these volumes are orphaned and deleting them saves A$Z" — that requires resource-level read access we have told the client we don't need and won't ask for.
- **SUGGESTED CORRECTION:** Add a second, still read-only, still client-created and revocable permission set, and say so plainly: "For the review we ask for two read-only things: billing access, and a read-only view of your resources and their usage metrics (in AWS, the built-in ReadOnlyAccess view of resources plus Cost Explorer; in Azure, Reader on the subscription). Read-only means exactly that — it can look, it cannot change, stop or delete anything, and it does not open the data inside your systems. You create it, you can revoke it in one click at any time." If Mo will not widen the access, the alternative correction is to narrow the promise to a billing review only and remove orphaned/idle/rightsizing findings from the pack — the current middle position (narrow access, broad findings) is the one combination delivery cannot honour.

### TEC-3 — The headline result and the resource-by-resource report overpromise what the data supports

- **GRADE:** P0 — undeliverable as worded, must fix
- **FILE:** `service-page-draft.md`, repeated in `linkedin-pack.md`
- **CLAIM (exact):** "We review the account and come back to you with the headline result: the total waste we found, the categories it sits in, and the estimated monthly saving — before you have paid anything." And: "The full written report: every finding, resource by resource, priced in A$/month, ordered by saving vs risk."
- **ASSESSMENT:** Two problems compound TEC-2. First, even the billing side has preconditions the pack never mentions: Cost Explorer resource-level data must be switched on (it often isn't), takes ~24 hours to start populating, and only builds history forward — so "resource by resource, priced in A$/month" may be impossible for the first review cycle on a fresh account. Second, "the total waste we found" presents an estimate built from partial signals as a measured total. Waste is a judgement (is that 24/7 instance idle, or a batch worker? is that snapshot waste, or DR?), and on billing-only data several categories can only be flagged as *suspects*, not priced findings. The free headline is also unpriced delivery work: a defensible headline needs the metrics pass (TEC-2), not just an afternoon in Cost Explorer. LinkedIn Post B repeats the commitment ("the total waste we found and the estimated monthly saving"), so the overclaim is in the outreach copy too, not just the page.
- **SUGGESTED CORRECTION:** "We review the account and come back to you with the headline result first: what you're spending, where we can see likely waste, and our estimated monthly saving — labelled as an estimate, with the findings we could confirm separated from the ones we'd need to verify with you. Before you have paid anything." And for the report: "every confirmed finding, resource by resource, priced in A$/month, ordered by saving vs risk — plus a short list of suspects we could not confirm and what it would take to check them."

### TEC-4 — The fixes themselves have no access model: the review role cannot implement anything, and the pack never says what replaces it

- **GRADE:** P0 — delivery gap / safety, must fix
- **FILE:** `service-page-draft.md` vs `access-howto.md`
- **CLAIM (exact):** Access how-to: "This access covers the review only. If you later approve fixes, those are done under separate arrangements you agree with us in writing at that time." Service page sells, in the same A$1,999: "Implementation of the safe fixes you approve in writing, one by one."
- **ASSESSMENT:** The service page sells implementation as included; the how-to waves at "separate arrangements" that are nowhere defined. Delivery reality: implementing fixes needs a *write-capable* role (or the client's own IT person doing the clicks with us guiding), agreed change windows, and for rightsizing/scheduling often out-of-hours sessions. None of that is specified — who creates the write role, how scoped is it, how long does it live, who is on the call if something breaks, what is the rollback step per fix. A competent client IT manager will ask exactly these questions at the worst moment (after paying). It also breaks the pack's clean safety story ("this access cannot change anything") if the fix stage quietly becomes "give us Contributor for a day."
- **SUGGESTED CORRECTION:** Name the fix-stage model on the service page, in the same plain voice: "Fixes are done one of two ways, your choice: your IT person makes the changes while we guide them screen-by-screen, or you create a separate, time-limited access just for the agreed fixes and delete it the same day. Either way, each fix is approved by you in writing first, done in an agreed window, and checked with you straight after." Then write the matching short section in `access-howto.md` before this pack ships.

### TEC-5 — Rightsizing is not a uniformly "safe fix"

- **GRADE:** P1 — inaccurate/risky, should fix
- **FILE:** `service-page-draft.md` (also the study's safe-fix list)
- **CLAIM (exact):** "rightsizing clearly oversized instances" (listed under safe fixes, covered by "Every fix is reversible")
- **ASSESSMENT:** Rightsizing is *usually* reversible, but it is not risk-free and reverting is not free: changing instance type requires a stop/start (downtime, and a new public IP unless an Elastic IP is attached), can fail on capacity/availability-zone constraints, EBS-optimisation or NVMe driver differences, burstable CPU-credit behaviour, architecture (x86 → ARM is a rebuild, not a resize), and per-core licensing. "Clearly oversized" based on average CPU is the classic trap — a system at 5% average can peak at 90% during month-end. A competent engineer needs: 30 days of metrics including peaks, memory data (agent-based, often absent — which itself limits what we can promise), the client's peak calendar, a snapshot/backup before the change, and a scheduled window with a revert plan.
- **SUGGESTED CORRECTION:** "Rightsizing instances that are oversized on a full month of usage data — peaks, not just averages — done in an agreed window with a backup taken first, and sized back up just as fast if performance suffers."

### TEC-6 — Scheduling non-production systems off: safe mechanism, unsafe assumption

- **GRADE:** P1 — risky, should fix
- **FILE:** `service-page-draft.md`, `linkedin-pack.md` (Post A, item 2)
- **CLAIM (exact):** "scheduling non-production systems off out of hours" / "Test and dev systems running 24/7 — nobody works at 3am on a Sunday, but the meter runs anyway."
- **ASSESSMENT:** The mechanism (start/stop schedules) is genuinely reversible and low-risk *once a system is confirmed non-production*. Billing data cannot confirm that. In real 20–200-staff accounts, tagging is patchy, "test" boxes quietly host a production integration, and stopped instances break overnight batch jobs, backups, patching windows and monitoring. Identifying what is truly non-production requires the client's input — a classification session the 10–14h estimate does not contain (see TEC-9). There is also a small honest cost: stopped EBS-backed instances still bill for their disks, so the saving is the compute portion only.
- **SUGGESTED CORRECTION:** "Scheduling systems off out of hours — only the ones you confirm with us are non-production, and only after we've checked what runs on them overnight (backups, batch jobs, integrations)."

### TEC-7 — Storage tiering: reversible in name, slow and costly to reverse in practice

- **GRADE:** P1 — inaccurate/risky, should fix
- **FILE:** `service-page-draft.md`
- **CLAIM (exact):** "storage tiering" (listed under safe fixes covered by "Every fix is reversible")
- **ASSESSMENT:** Moving data to S3 Glacier tiers / Azure Archive is technically reversible, but retrieval takes minutes to hours, carries retrieval and early-deletion charges (archive tiers have 90–180 day minimum storage durations), and will break any process that expects instant access. Without last-access data (TEC-2) we cannot know the data is cold. Tiering is a good fix; presenting it as a casually reversible quick win is not accurate.
- **SUGGESTED CORRECTION:** "Moving data that hasn't been accessed in over a year to cheaper storage tiers — with the trade-off stated up front: it's cheaper per month, and getting it back takes hours, not seconds, so we only tier data you agree is truly cold."

### TEC-8 — The 30-day bill check: reportable, but "what fell and why" overclaims attribution

- **GRADE:** P1 — methodologically shaky, should fix
- **FILE:** `service-page-draft.md`, echoed in `linkedin-pack.md` ("a check of your bill 30 days later to prove what actually fell")
- **CLAIM (exact):** "A 30-day bill check: we re-measure your bill a month later and report the actual delta — what fell, what didn't, and why."
- **ASSESSMENT:** A whole-bill delta a month later cannot be fairly attributed to our fixes. Confounders: the client's usage growth or decline, seasonality and differing month lengths/business days, one-off workloads, the client's own changes, AWS/Azure price changes, credits, refunds and support-tier recalculations, billing finalisation lag (AWS bills are not final for days to weeks; Cost Explorer data restates), and — significant for AU clients on AWS — **USD→AUD exchange-rate movement**, which can fake or erase a saving on its own. "And why" invites us to assert causes we often cannot prove. LinkedIn's word "prove" makes it worse. The check is deliverable if it is scoped to the *targeted resources*, not the whole bill.
- **SUGGESTED CORRECTION (methodology + wording):** Measure the specific resources we changed: compare each changed resource's daily cost for the 30 days before vs the 30 days after the fix, excluding credits, refunds and tax, and note the exchange rate if the account bills in USD. Report the whole-bill movement separately, labelled as affected by the client's own usage changes. Wording: "A 30-day bill check: a month later we re-measure the exact resources we changed and report what they cost before and after — what fell, what didn't, and where we can and can't explain the difference. We don't take credit for falls we didn't cause."

### TEC-9 — The 10–14 hour delivery estimate will blow out on ordinary accounts

- **GRADE:** P1 — estimate risk to the fixed price, should fix
- **FILE:** Study (`cloud-waste-fix-sprint-2026-12-17.md`), which the pack's price rests on
- **CLAIM (exact):** "delivery 10–14 hours per sprint (review 4h, report 2h, fixes 3–5h, after-check 1h) using native cost tools only"
- **ASSESSMENT:** Achievable only on the cleanest case: single small AWS account, resource-level Cost Explorer already on, decent tagging, one responsive approver, fixes in one session. Where it blows out:
  - **Data wrangling:** resource-level data off or freshly enabled (TEC-3); no CUR access under the billing role as scoped; hundreds of line items across linked accounts to normalise (unblended vs amortised confusion alone eats review time).
  - **Classification workshops:** prod vs non-prod, snapshot ownership, "is this still needed?" — each needs client answers; elapsed days and chasing time are not in the estimate.
  - **Approval cycles:** "approve in writing, one by one" across, say, 20 findings is not one email; expect batches, questions, and deferrals.
  - **Fix sessions:** rightsizing and scheduling need agreed windows, sometimes two sessions (AWS one day, Azure another — different tooling, different failure modes), plus post-change checks.
  - **Report:** "every finding, resource by resource" for a 200-staff org can be 100+ resources; 2 hours is a template-fill on a small account only.
  Realistic planning figure: **14–22 hours for a first sprint on a typical account**, falling toward 10–14 once templates and the client-classification step are routine. At A$1,817 ex GST the sprint still works at ~18 hours; at 25+ it is thin. The price can stand, but the internal estimate should not.
- **SUGGESTED CORRECTION (study/internal):** Re-baseline to "14–20 hours typical, 10–14 on a small single-cloud account with cost data already enabled" and add a scope guard to the service page (it partly exists): "One AWS account/organisation or one Azure subscription scope" — plus: "If your setup is bigger than that — multiple organisations, or AWS and Azure both — we'll tell you on the check call and quote the extra scope before you pay anything."

### TEC-10 — "Typically within 5 business days" is deliverable only with conditions the pack doesn't state

- **GRADE:** P1 — should fix
- **FILE:** `service-page-draft.md` (FAQ)
- **CLAIM (exact):** "The review and headline result: typically within 5 business days of access being granted."
- **ASSESSMENT:** Five business days is realistic *if* access is created correctly first try, resource-level data is already flowing, and the client answers classification questions promptly. In practice: role setup regularly needs a second attempt (the how-to itself warns about the wrong "Billing" policy), fresh resource-level data needs ~24h+, and the headline depends on client input for anything beyond raw spend (TEC-6). "Typically" gives some cover, but the clock as worded starts at access grant, not at usable data + client answers.
- **SUGGESTED CORRECTION:** "The review and headline result: typically within 5 business days of access being granted and your cost data being visible to us — if your account needs cost reporting switched on first, that adds a day or two and we'll tell you straight away."

### TEC-11 — Scope contradiction: the how-to invites management-group-wide Azure access and a whole AWS organisation, at a one-subscription price

- **GRADE:** P1 — scope/pricing risk, should fix
- **FILE:** `access-howto.md` vs `service-page-draft.md`
- **CLAIM (exact):** How-to (Azure): "or assign the role once at your management group so it covers them all — your choice." How-to (AWS): "Create the role in your management (payer) account — that's the one that sees the whole organisation's bill." Service page price: "One AWS account/organisation or one Azure subscription scope."
- **ASSESSMENT:** The how-to actively steers Azure clients to grant estate-wide visibility while the price is scoped to one subscription; an AWS "organisation" for a 200-staff business can be dozens of accounts. Delivery effort scales with accounts/resources, the fee doesn't. Either the review silently becomes estate-wide (estimate destroyed, TEC-9) or we review one subscription while holding access to all (a data-minimisation problem against the pack's own "used only for your review" promise).
- **SUGGESTED CORRECTION:** In the how-to: "Several subscriptions? The sprint covers one subscription — pick the one with the biggest spend. If you'd like more than one covered, tell us before you start and we'll quote the extra scope first." And for AWS, keep the payer-account role (billing genuinely needs it) but state on the service page that the *review* covers the organisation's bill as billed through that account — and price-guard multi-organisation estates per TEC-9.

### TEC-12 — Access how-to overstates what the Azure role shows

- **GRADE:** P2 — polish/accuracy
- **FILE:** `access-howto.md`
- **CLAIM (exact):** "What this lets us see: cost analysis and forecasts for the subscription, your budgets and export settings (view only), and Azure Advisor's cost-saving recommendations."
- **ASSESSMENT:** Cost Management Reader covers cost analysis, budgets and exports views. Azure Advisor recommendations are a separate surface with their own access path; a Cost Management Reader assignment alone does not reliably surface Advisor cost recommendations, and Advisor rightsizing in any case needs resource/metric context (TEC-2). Minor on its own, but this page's whole value is precision about access — it will be read by client IT staff who will check.
- **SUGGESTED CORRECTION:** Delete "and Azure Advisor's cost-saving recommendations" from the Cost Management Reader list. If Advisor output is wanted, name it as part of the wider read-only resource access proposed in TEC-2.

### TEC-13 — Credential claim flagged (not adjudicated), and it doesn't cover the Azure half

- **GRADE:** P2 — flag for the factual/legal reviewers
- **FILE:** `service-page-draft.md` (FAQ, "Who does the work?")
- **CLAIM (exact):** "The review is performed by JSM Global's cloud team, led by an AWS Certified Solutions Architect – Associate."
- **ASSESSMENT:** Per my brief I do not adjudicate whether JSM holds this certification — flagging placement only: the claim appears **only** in the service-page FAQ. It does not appear in `linkedin-pack.md` or `access-howto.md`, which is the right containment if it is ever challenged. Delivery note, separate from truth: the service covers Azure equally, and an AWS associate certification says nothing about Azure delivery competence — a technical evaluator at a prospect will notice the gap. If JSM has Azure credentials, name them; if not, expect the question.
- **SUGGESTED CORRECTION:** Keep the sentence only if the factual reviewers clear it, and consider adding the honest Azure counterpart or softening to: "The review is performed by JSM Global's cloud team, led by an AWS Certified Solutions Architect – Associate, with Azure reviews run against Microsoft's own cost and advisor tooling." (Final wording subject to the factual check, not this review.)

---

### Verified sound — promises delivery CAN keep

- **Read-only review access is genuinely safe as described.** AWSBillingReadOnlyAccess and Azure Cost Management Reader cannot start, stop, resize or delete resources, cannot change payment methods, and are revocable by the client at any time. The how-to's warning against the AWS policy named "Billing" (which *does* allow changes) and against Azure Contributor/Owner/Cost Management Contributor is correct and is exactly the trap a real client would fall into. This section of the pack is delivery-grade.
- **"We never buy Reserved Instances or Savings Plans in your name"** — deliverable and wise; the discount-gap maths can be shown from billing data alone, and the client executing the purchase themselves removes our biggest liability. Keep.
- **Decline-honestly pre-qualification** ("If you spend less than A$3,000 a month… we will tell you honestly… this is probably not worth A$1,999") — deliverable on a 15-minute call from spend level alone, and it is the correct protection against the study's Risk 2 (report finds less than the fee).
- **Spend-by-service/account, SP/RI utilisation, and 24/7 run-hour patterns from billing data** — genuinely producible from the stated access (TEC-2's "billing-derivable" list). A *spend* headline is deliverable today; it is the *waste* headline that needs TEC-2/TEC-3 fixed.
- **Scheduling and (careful) rightsizing as fix categories** — standard, well-understood operations with native tooling (AWS Instance Scheduler / Azure Automation or start-stop runbooks); deliverable within the sprint once classification (TEC-6) and windows (TEC-4) are handled.
- **The 30-day check as a concept** — deliverable with the targeted-resource methodology in TEC-8; it is the pack's strongest differentiator and worth keeping once the attribution wording is honest.
- **Fixed price at this scope, one cloud, one subscription/account** — the economics survive a realistic 14–20h delivery (TEC-9); the price is not the problem, the unguarded scope edges are.

---

### Per-file verdicts

| File | Verdict |
|---|---|
| `service-page-draft.md` | **Ship after P0 fixes** — TEC-1, TEC-2/TEC-3 and TEC-4 must be corrected in the page copy; P1 wording fixes (TEC-5 to TEC-8, TEC-10) should ride the same edit. |
| `linkedin-pack.md` | **Ship after P0 fixes** — the posts inherit the service page's promises; Post B's "prove what actually fell" (TEC-8) and the unqualified waste headline (TEC-3) must match the corrected page before posting. Post A is otherwise sound. |
| `access-howto.md` | **Needs rework** — the access it describes cannot support the review the pack sells (TEC-2), it omits the fix-stage access model (TEC-4), and it steers clients to estate-wide Azure access against the priced scope (TEC-11). The safety/revocation content is excellent and should be kept; the permission set and scope sections must be rewritten. |
| Study `cloud-waste-fix-sprint-2026-12-17.md` (internal) | **Needs rework (internal figures only)** — re-baseline delivery to 14–20h typical (TEC-9) and strike "fixes are reversible-only in v1" as the change-risk control; replace with the TEC-1 pre-delete safeguard and per-fix approval + rollback plan. |
## 4. DevOps Team Review (Process & Safety)

**Scope reviewed:** `service-page-draft.md`, `linkedin-pack.md`, `access-howto.md`, `target-spec.md`, and the feasibility study `~/workspace/marketing/feasibility/cloud-waste-fix-sprint-2026-12-17.md`.
**Lens:** operational process only — access, approval, change, rollback, incidents, records, and offboarding. Not pricing, copy style, or market fit.
**Summary counts: P0 = 5, P1 = 6, P2 = 1 (12 findings). Do not ship the client-facing pack until the P0s are fixed.**

The pack's instinct is right — client creates the access, client can revoke it, no passwords, no purchases in the client's name, payment only after a headline result. The problem is what happens *after* that headline result. The pack sells implementation as if it flows from the read-only role, promises reversibility it cannot deliver for deletions, and then goes silent on change windows, snapshots, incidents, records, data retention, and offboarding for any second (write) role. Those are not polish items; they are the delivery process itself.

---

### OPS-1 — The read-only role is presented as if it also delivers the fixes

- **GRADE:** P0 — wrong / unsafe process promise, must fix
- **FILE:** `service-page-draft.md`, Step 3; `linkedin-pack.md`, Post B and outreach message
- **EXACT CLAIM:**
  - Service page: "Implementation of the safe fixes **you approve in writing, one by one** — deleting orphaned volumes and snapshots, scheduling non-production systems off out of hours, rightsizing clearly oversized instances, storage tiering."
  - Post B: "that covers the full resource-by-resource fix list, implementation of the safe fixes you approve in writing, and a check of your bill 30 days later to prove what actually fell."
  - Outreach: "You only pay if you want the full fix list and the fixes implemented."
- **ASSESSMENT:** Nowhere in the service page, Post B, the short connection note, or the outreach message is there any statement that the read-only role *cannot* do any of this — which the same files correctly say elsewhere ("It **cannot** change, stop, restart, resize or delete anything"). A reasonable client reads the sequence as one continuous engagement under the one role they created: grant read-only → pay → JSM deletes, schedules, rightsizes, tiers. That is technically impossible with `AWSBillingReadOnlyAccess` / `Cost Management Reader`. Implementation needs either (a) a second, separate, temporary write-capable role, tightly scoped and time-boxed, or (b) the client / their IT person executing each fix themselves while JSM directs and verifies. Leaving the client to discover this only after paying A$1,999 is a bait-of-omission, and it creates pressure in the moment to grant a broad write role ("just use Contributor, we'll sort it later") — exactly the unsafe grant the howto warns against for the review.
- **SUGGESTED CORRECTION:** Add the same plain paragraph to the service page (Step 3) and a one-line version to Post B and the outreach message. Service page wording:

  > "One honest point about access: the read-only role can never make a change, so it cannot do the fixes. When we get to fixes, you choose one of two ways, in writing, before anything changes: (1) you or your IT person make each approved change while we direct you step by step and check the result, or (2) you give us a separate, temporary change role that only covers the specific fixes you approved, and you delete it as soon as the fixes are done. We never keep standing write access to your account."

  Post B / outreach one-liner: "Fixes are done either by you, with us directing, or under a separate temporary change role you grant for those fixes only — the read-only role itself can never change anything."

---

### OPS-2 — Billing-only read access cannot produce the promised resource-by-resource review

- **GRADE:** P0 — wrong / unsafe process promise, must fix
- **FILE:** `service-page-draft.md` (access section + Step 2/3) and `access-howto.md` (AWS and Azure sections)
- **EXACT CLAIM:**
  - Service page: "an IAM role with the AWS managed policy **AWSBillingReadOnlyAccess** — billing and Cost Explorer, view only" and, on Azure, "the built-in **Cost Management Reader** role on your subscription."
  - Service page, Step 3: "The full written report: every finding, resource by resource, priced in A$/month, ordered by saving vs risk."
  - Howto, Azure: "It sees what things cost, never what they contain."
- **ASSESSMENT:** Billing / Cost Explorer data shows what was charged, by service, account, and (where cost allocation is set up) resource ID. It does not, on its own, reliably show whether a volume is attached or orphaned, whether an instance is idle or just cheap, what a snapshot belongs to, or whether an instance is oversized for its actual CPU/memory use. That judgement normally needs resource-level read access (for example describe/inventory and utilisation metrics — a broader view-only role), or exports/screenshots supplied by the client. The pack therefore promises a resource-by-resource, risk-ordered fix list from an access scope that may only support a billing-line headline. Two bad outcomes follow: the headline in Step 2 is overstated before payment, or mid-engagement JSM has to ask for a wider read role that was never disclosed in the safety story the client bought into ("view costs only", "never your systems"). Either way the trust model as written does not match the work as sold.
- **SUGGESTED CORRECTION:** Decide the real review scope before publishing, then say it plainly. Either narrow the promise ("headline from billing data; resource-level detail confirmed with you on a call using your console") or disclose the second read scope up front:

  > "The billing role shows us what you are paying. To confirm whether a specific disk, snapshot or server is genuinely unused, we will either look at it with you on a screen-share, or — only if you agree in writing — use a second view-only role that can see resource status and usage levels, but still cannot change anything and still cannot open your files or data. We will tell you exactly which one we need, and why, before you create it."

  Do not publish "resource by resource" until the access that supports it is named in the howto.

---

### OPS-3 — "Every fix is reversible" is false for deletions and tiering

- **GRADE:** P0 — wrong / dangerous claim, must fix
- **FILE:** `service-page-draft.md`, Step 3; repeated in substance in the feasibility study risk section
- **EXACT CLAIM:** "Every fix is reversible."
  Study version: "fixes are reversible-only in v1"
- **ASSESSMENT:** Deleting an orphaned volume or snapshot is not reversible once deleted, unless a copy was taken first and kept. Storage tiering can usually be reversed only with delay, retrieval fees, and in some configurations minimum-duration charges. Rightsizing is reversible in configuration, but not without another stop/start and another change. Scheduling off-hours is genuinely reversible. Bundling all four under one absolute sentence is untrue for the two categories the page lists first — deletions — and it removes the client's reason to ask the right question ("what do we lose if this turns out to be needed?"). If a deleted snapshot later turns out to be a compliance or recovery copy, JSM will be judged against its own sentence.
- **SUGGESTED CORRECTION:** Replace the sentence, do not soften it with "generally":

  > "Most fixes can be undone. Deletions cannot — once a disk or snapshot is deleted, it is gone. That is why we never delete on the same day we find something: see the snapshot and quarantine steps below, and why every deletion is approved by you separately, in writing."

  Apply the same correction to the study's risk mitigation, so internal planning stops repeating "reversible-only" as if deletions qualify.

---

### OPS-4 — No snapshot-before-delete, quarantine, or retention process exists anywhere

- **GRADE:** P0 — unsafe process omission, must fix
- **FILE:** All pack files — **absent**
- **EXACT CLAIM:** Absent. The only relevant text is the service page's fix list: "deleting orphaned volumes and snapshots" — with no preceding safeguard step described in any file.
- **ASSESSMENT:** This is the process correction that makes OPS-3 survivable. Without a defined pre-delete safeguard there is no rollback, whatever the page says: no snapshot/copy before deletion, no rename/tag-and-wait quarantine period to surface a hidden dependency, no retention period for the safety copy, no named decision point at which the safety copy itself is deleted (and who approves that). "Orphaned" is an inference from billing/age, not proof of no owner and no legal, backup, or disaster-recovery purpose — snapshots in particular are often kept precisely because they look unused.
- **SUGGESTED CORRECTION:** Add this process to the service page Step 3 and to the howto's "if you later approve fixes" section:

  > "Before anything is deleted: (1) we tag and rename it as a deletion candidate and leave it untouched for at least 7 days, so anyone who still needs it can speak up; (2) on the deletion day we first take a snapshot or copy and keep it for 30 days, at your cost (we will tell you that cost first — it is normally small); (3) we delete only after your written approval for that specific item; (4) the safety copy is deleted after 30 days only with your written OK. If you need the item back inside those 30 days, we restore it from the safety copy."

  Internal rule to adopt with it: no same-day find-and-delete, ever, under this service.

---

### OPS-5 — "Separate arrangements you agree in writing" is the only write-access text — and it is not enough

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `access-howto.md`, short version
- **EXACT CLAIM:** "This access covers the **review only**. If you later approve fixes, those are done under separate arrangements you agree with us in writing at that time."
- **ASSESSMENT:** This sentence is the pack's only correct acknowledgement of the boundary in OPS-1, and it is directionally honest — credit for it being there at all. But as a process it specifies nothing a client (or JSM) can rely on: no statement of what the write arrangement is (client-executed vs a JSM change role), no least-privilege scoping (named services/resources only, not Administrator/Contributor/Owner), no time box or automatic expiry, no "one role per engagement, deleted at the end" rule, no prohibition on JSM requesting standing or broad access, and no statement of who at the client must agree it. It is also inconsistent in weight with the rest of the pack: the review role gets pages of precise, reassuring detail; the far more dangerous write role gets one vague sentence. A client will notice that asymmetry, or worse, fill the gap with an over-broad grant under time pressure.
- **SUGGESTED CORRECTION:** Expand the howto paragraph (and mirror the summary on the service page per OPS-1):

  > "This access covers the review only. Fixes need change access, and that is a separate step — nothing in this guide grants it. If fixes go ahead, we will put the arrangement in writing before any change: exactly which fixes it covers, that it is limited to those services and resources only (never account-owner or full-administrator access), when it starts, and when it ends — normally the same day the fixes are finished. You create that role the same way you created this one, and you delete it the same way. If you prefer, you or your IT person can make the changes yourselves while we direct you — many clients choose that, and it works just as well."

---

### OPS-6 — "Approve in writing, one by one" is promised, but the approval process is undefined

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `service-page-draft.md`, Step 3 and "What we never do"; `linkedin-pack.md`, Post B
- **EXACT CLAIM:** "We never change anything in your account before payment **and** your written approval of each individual fix."
- **ASSESSMENT:** The commitment is good; the machinery behind it does not exist in the pack. A real per-fix approval needs, per item: resource identified unambiguously (name/ID, account/subscription), current cost, expected saving, what will actually be done, risk in plain English, expected downtime or service effect, rollback method (including the OPS-4 safety copy where relevant), and the proposed time window — presented as a single fix list the client approves item-by-item, not as an email thread. Also undefined: who at the client is authorised to approve (a junior's "looks fine" cannot authorise a production deletion), what counts as the approval record (signed/returned fix list vs a reply email), how long approvals stay valid, and what happens to approved-but-not-done fixes. Without this, "one by one" is unenforceable and unauditable, and the first dispute will be about what was actually approved.
- **SUGGESTED CORRECTION:** Add to the service page:

  > "You approve from a written fix list, not in conversation. Each line names the exact resource, what we will do, what it saves, the risk, whether anything stops, how we undo it if needed, and when we propose to do it. You tick and sign only the lines you want, and you tell us who at your business is authorised to approve changes. We keep that signed list as the record of the work — if it is not on your signed list, we do not do it."

  Operationally: one fix-list document per engagement, versioned, retained per OPS-9.

---

### OPS-7 — No change windows, out-of-hours scheduling, or post-fix verification step

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `service-page-draft.md`, Common questions — **absent** beyond one line
- **EXACT CLAIM:** "Fixes are scheduled with you once approved." Nothing in any file addresses maintenance windows, business-hours impact, pre-fix checks, or verifying a fix worked (the 30-day bill check verifies the *bill*, a month later — not that the system still works on the day).
- **ASSESSMENT:** Rightsizing and scheduling changes can stop or restart a system; storage changes can affect performance. "Scheduled with you" does not say: fixes happen inside an agreed change window (out of hours where a production system is touched), a pre-fix check (is the system healthy and backed up *now*, not in general), a named client contact reachable during the window, a stop rule if something looks different from the review, or a same-day post-fix verification (system up, expected owner notified, change logged) before JSM calls the fix done. The pack's own example — "scheduling non-production systems off out of hours" — assumes JSM can correctly distinguish production from non-production from cost data, which is exactly the kind of assumption a change window and a reachable client contact exist to catch.
- **SUGGESTED CORRECTION:** Add to the service page, Step 3:

  > "Fixes that touch a running system are done in a time window you choose — out of hours if that is safer for you. Before we start, we confirm the system is healthy and that we have a phone number for someone at your business who can be reached during the window. After each fix, on the same day, we check the system is back up and working as expected, and we send you a short note of what was changed and what we checked. If anything looks different from what the review showed, we stop and call you — we do not improvise extra changes."

---

### OPS-8 — Incident handling is completely absent: if a fix breaks something, the pack says nothing

- **GRADE:** P0 — unsafe process omission, must fix
- **FILE:** All pack files — **absent**
- **EXACT CLAIM:** Absent. No file states what JSM does if an approved fix causes an outage or a problem, how fast, how restoration happens, or where responsibility sits. The closest text is the assurance framing itself: "fixes the safe part" / "implementation of the safe fixes".
- **ASSESSMENT:** Silence here is not acceptable, for two reasons. First, honesty: calling fixes "safe" while publishing no failure path implies failure is not contemplated, which no change process can promise. Second, operations: without a pre-agreed path, an incident will be handled ad hoc at the worst moment — unclear who restores (JSM under a role the client may already have deleted, or the client alone), from what (no snapshot process — see OPS-4), with what urgency, and with what communication. A short, honest paragraph costs nothing, does not scare a reasonable buyer (businesses that run cloud systems expect a grown-up answer to "what if it breaks?"), and is the single strongest trust signal this pack currently lacks.
- **SUGGESTED CORRECTION:** Add to the service page, and summarise in the howto:

  > "What if a fix causes a problem? We plan every fix so it can be undone (see above), we do running-system fixes in a window you choose, and someone from your business is contactable while we work. If something goes wrong, our first job is to put it back — restoring from the safety copy or reversing the change — before anything else, and we will tell you straight away what happened, what we did, and what it affected. We stay on it with you until the system is back or you tell us to stop. No fix is risk-free, and we won't pretend otherwise — what we can promise is a plan to undo it, and that we deal with it openly and immediately."

  Do not add response-time or liability promises JSM cannot keep; the paragraph above commits to sequence and communication, which are keepable.

---

### OPS-9 — Records and evidence: the pack commits to almost none, and the one commitment it makes is not operationalised

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `access-howto.md`, "Your control, in one list"; `service-page-draft.md` — otherwise **absent**
- **EXACT CLAIM:** "You can revoke it in one click at any time, and we'll confirm in writing that we've stopped using it."
- **ASSESSMENT:** Two problems. (1) The commitment as written is unprovable and therefore unkeepable in the form a client will test: JSM cannot demonstrate a negative ("we stopped using it") — what it *can* do is confirm, in writing, a dated fact: that the client has deleted the role (or that JSM will make no further use after a stated date/time), that JSM's stored exports are handled per OPS-10, and close the engagement in writing. As drafted, nobody owns sending this confirmation, nothing triggers it (client revocation is silent — the howto itself says the client can revoke "without telling us", so JSM may never know to confirm anything), and no timeframe is given. (2) Beyond that sentence, the pack defines no records at all. A real engagement should keep, as a matter of routine: the access grant record (role name/ARN or Azure assignment, date granted, scope granted, external ID issued — not the external ID's value in plain email archives, see OPS-12), the signed fix list (OPS-6), a change log (what, when, by whom, verified how), and before/after cost exports supporting the headline and the 30-day delta. Without those, the 30-day check itself ("what fell, what didn't, and why") has no evidence base if a client disputes it.
- **SUGGESTED CORRECTION:** Replace the howto bullet with a keepable version:

  > "You can revoke it in one click at any time, without telling us. When you tell us you have deleted the role — or when the sprint ends, whichever comes first — we will confirm in writing the date our access ended, list the reports and cost exports we are keeping for our records, and confirm the date those will be deleted (see below)."

  Internal minimum record set per engagement (state it in the engagement paperwork, not necessarily on the page): grant details, signed fix list, change log, before/after exports, 30-day report, offboarding confirmation (OPS-11).

---

### OPS-10 — Cost-data handling has a promise but no retention, storage, or deletion process

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `service-page-draft.md`, "What we never do"; `access-howto.md`, "Your control, in one list"
- **EXACT CLAIM:**
  - Service page: "we don't sell or share your cost data. It is used only for your review."
  - Howto: "We use what we see only for your review. We don't sell it, share it, or use it for anyone else's work."
- **ASSESSMENT:** The promise covers sale/sharing and purpose. It says nothing about the life of the data after revocation — and revocation does not delete anything JSM has already seen, exported, or put in the report. Unaddressed: where exports/reports are stored, who at JSM can access them, how long they are kept after the engagement (indefinitely, by default, if no rule exists), when and how they are deleted, and whether a client can ask for deletion and get confirmation. Cost data is commercially sensitive (it reveals scale, tooling, and growth), and a client sophisticated enough to create an IAM role is sophisticated enough to ask "and when do you delete your copies?". The pack currently has no answer. This also undercuts the howto's "our access ends completely" framing — *access* ends; *data already taken* does not, unless a process ends it.
- **SUGGESTED CORRECTION:** Add one short paragraph to both files:

  > "About your cost data: we use it only for your review, and we never sell it or share it. We keep the reports and cost exports from your sprint for 90 days after your final report, so we can answer questions and complete the 30-day check, and then we delete them. If you want them deleted sooner, tell us and we will confirm in writing when it is done. The final report itself is yours to keep."

  (90 days is a suggestion — pick a period JSM will actually honour, then publish that number. Any stated period kept is better than none.)

---

### OPS-11 — Offboarding covers only the review role, and conflicts with the 30-day check

- **GRADE:** P1 — gap / risky, should fix
- **FILE:** `access-howto.md`, "Your control, in one list" and closing housekeeping line
- **EXACT CLAIM:** "Suggested housekeeping: delete the role once your 30-day bill check is done and you've received the final report. We'll remind you."
- **ASSESSMENT:** Three gaps. (1) **Second role forgotten:** if a write/change role was later granted (OPS-1/OPS-5), the offboarding text never mentions it — it must be deleted *at the end of the fix day*, not left until after the 30-day check, and the closing checklist must name both roles plus any Azure assignment / management-group assignment. A standing write role forgotten for 30+ days is the worst access outcome this service can produce. (2) **Timing tension, unexplained:** the 30-day check needs the read-only role to still exist a month after implementation — the pack never says "keep the read-only role until the check, then delete it", leaving a tidy client free to delete it the day fixes finish and silently break the check they paid for. (3) **No closing sequence:** no final confirmation step tying off access-ended + data-deletion date (OPS-9/OPS-10) + change log handed over. "We'll remind you" is a promise with no owner or mechanism; a reminder that depends on memory will eventually not happen.
- **SUGGESTED CORRECTION:** Replace the housekeeping line with a closing checklist in the howto:

  > "Closing the sprint, in order: (1) any temporary change role is deleted as soon as the fixes are finished — we will ask you to confirm this on the day; (2) please keep the read-only role until your 30-day bill check is done, because that check uses it; (3) once you have the final report, delete the read-only role (IAM → Roles → Delete on AWS; remove the role assignment on Azure); (4) we then confirm in writing that access has ended and give you the date your stored cost data will be deleted. We will remind you at each step — and if we don't hear back, we will follow up, because an access role nobody remembers is a risk for you, not just clutter."

---

### OPS-12 — Minor process risks: external ID by email, and scope-widening shortcuts presented as conveniences

- **GRADE:** P2 — polish / tighten before first engagement
- **FILE:** `access-howto.md`, AWS Steps 1–2, "Using several AWS accounts?", Azure "Several subscriptions?"
- **EXACT CLAIM:**
  - "we send you both in your booking email. (The external ID is a shared secret word that stops anyone else from using the role.)"
  - Azure: "assign the role once at your **management group** so it covers them all — your choice."
  - Service page scope: "One AWS account/organisation or one Azure subscription scope."
- **ASSESSMENT:** Individually small, collectively worth tightening. (a) A self-described "shared secret" sent in ordinary email, then left sitting in both inboxes indefinitely, is weak handling — at minimum, tell the client the external ID loses its value once the role is deleted, and treat role deletion (OPS-11) as the real control. (b) The management-group suggestion widens a *Reader* assignment to every subscription under it, which can exceed the paid "one subscription scope" and the client's own intention; it is offered as a convenience with no caution sentence. The AWS payer-account equivalent is at least consistent with the "one organisation" scope; the Azure one is not. (c) Related wording: "revoke it in one click" / "access ends immediately" is close enough for AWS/Azure role deletion, but should not be extended (as the howto's framing drifts towards) to imply JSM's *copies* also vanish — OPS-10's paragraph fixes that.
- **SUGGESTED CORRECTION:** Add one caution line to the Azure multi-subscription paragraph — "Only do this if you want the review to cover every subscription under that group; the sprint price covers one subscription, and we will agree any wider scope with you first." — and one line after the external-ID step: "Once the role is deleted at the end of the sprint, that external ID is worthless — deleting the role is what protects you."

---

### Verified sound

The following process elements were checked and are sound as written — keep them, and do not let the fixes above dilute them:

- **No credential sharing, ever.** All files consistently refuse passwords, root, and owner logins. Consistent across service page, howto, Post B, and outreach — no file contradicts it.
- **Client creates and client revokes.** The access is created by the client in their own account, is revocable by them at any time without notice to JSM, and the howto gives correct, concrete revocation steps for both AWS (delete the IAM role) and Azure (remove the role assignment).
- **Dangerous-role warnings in the howto.** Explicitly warning *against* the AWS policy called "Billing" (which permits changes) in favour of `AWSBillingReadOnlyAccess`, and against Azure Contributor / Owner / Cost Management Contributor in favour of Cost Management Reader, is exactly right and is the kind of detail that prevents the most common real-world misgrant.
- **No purchases in the client's name.** "We never buy Reserved Instances or Savings Plans in your name… you make the purchase yourself" (service page) correctly keeps the one financially irreversible action entirely in the client's hands. The study's matching mitigation is consistent.
- **Per-fix written approval as a principle.** The commitment itself ("before payment **and** your written approval of each individual fix") is the right control — OPS-6 is about giving it machinery, not replacing it.
- **Headline before payment.** Showing the result before A$1,999 is payable, with "you pay nothing… and you revoke the access" if the client walks away, is a fair, low-pressure sequence and is stated consistently in the service page and the outreach message.
- **Scope exclusion for architecture/migration.** "We never redesign or migrate your architecture under this service… quote it separately" is a clear, honest boundary, consistent with the study.
- **Outreach process in `target-spec.md` (client-safety lens only).** The approval gate (no contact until Mo approves named recipients), one recipient per company, no automation/bulk tooling, and a defined stop after two follow-ups create no client-account safety risk. The spec makes no access or implementation claims at all, so it does not inherit the P0s above.

---

### Per-file verdict

| File | Verdict | Why |
|---|---|---|
| `service-page-draft.md` | **Ship after P0 fixes** | Carries OPS-1, OPS-2, OPS-3, and the OPS-8 silence. The access-boundary paragraph, rollback correction, snapshot process, and incident paragraph must land here first — this is the file clients will hold JSM to. |
| `linkedin-pack.md` | **Ship after P0 fixes** | Post B and both outreach versions inherit OPS-1 (implied read-only implementation). Needs only the one-line access correction in each text; Post A is clean as-is. |
| `access-howto.md` | **Ship after P0 fixes** | The best file in the pack (role warnings, revocation steps), but its one-sentence write-access treatment (OPS-5), unkeepable confirmation promise (OPS-9), and single-role offboarding (OPS-11) must be expanded before it is sent to a real client. |
| `target-spec.md` | **Ship as-is** | Internal plan, no client-facing process claims, no client-account safety issues in scope for this review. |
| Study: `cloud-waste-fix-sprint-2026-12-17.md` | **Ship after P0 fixes** (internal correction) | Its risk section repeats "fixes are reversible-only in v1" (OPS-3) and lists written approval as the sole change-risk mitigation — no snapshots, windows, or incident path. Correct the study so future pack revisions are not rebuilt on the same assumption. |

**Bottom line:** the review half of this service is safe and honestly described. The implementation half currently exists only as promises ("reversible", "safe", "one by one") with no process underneath them and no disclosed change of access. Write the process — separate change access, snapshot-before-delete, change windows, incident path, records, data deletion, two-role offboarding — in the pack's existing plain voice, and the pack is shippable. Without it, the first paid sprint is where these gaps will be discovered, in a client's production account.

## Resolution — TEC-13 (17 Dec 2026, Mo's instruction)
Mo confirmed the Solutions Architect – Associate certification is held, but directed that the pack not name the specific credential. The FAQ line in service-page-draft.md now reads: "The review is performed by JSM Global's cloud team, led by an AWS certified engineer." TEC-13 is closed on that wording.
