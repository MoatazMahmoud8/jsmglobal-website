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
