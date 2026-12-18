# Cloud Waste Fix Sprint — Service Page Draft
Proposed URL: https://jsmglobal.xyz/cloud-waste-fix-sprint.html
Status: DRAFT — not published. Pattern follows the live cyber-security page.
Trust model (per Mo): read-only access → we show you the waste result first → you pay → payment unlocks the fix list, the fixes, and the 30-day check.

---

# Cloud Waste Fix Sprint — AWS & Azure

## You are probably paying for cloud you don't use

Industry research (Flexera 2025 State of the Cloud) estimates **27% of cloud spend is wasted**, and 84% of organisations say managing cloud spend is their top cloud challenge. Idle servers, orphaned disks and snapshots, test systems running all weekend, instances sized for a peak that passed two years ago — it adds up quietly, every month.

The Cloud Waste Fix Sprint finds that spend in your AWS or Azure account, shows you exactly what it is worth, and fixes the safe part — for **one fixed fee of A$1,999 (including GST)**. No hourly rate. No lock-in. No percentage-of-savings games.

## Who this is for

Australian businesses spending roughly **A$3,000–A$20,000 per month** on AWS or Azure that have never had an independent cost review — or haven't had one in the last 12 months.

If you spend less than A$3,000 a month, or your account was reviewed in the last 6 months, we will tell you honestly on the free check call that this is probably not worth A$1,999 for you. We would rather decline the work than sell you a report that finds less than it costs.

## How the access works — and why it is safe

You do **not** give us your password, your root login, or your owner account. Ever.

Instead, you create a **read-only access role** in your own AWS or Azure account, using step-by-step instructions we send you (it takes about 10 minutes):

- **AWS:** an IAM role with the AWS managed policy **AWSBillingReadOnlyAccess** — billing and Cost Explorer, view only.
- **Azure:** the built-in **Cost Management Reader** role on your subscription. (Because we are outside your organisation, Azure adds our reviewer as a guest in your Microsoft Entra ID when you assign the role — we accept the invitation at our end, and if you later delete the guest as well as the role, nothing of ours remains in your directory.)

This access can **see** your costs and usage — and, on the billing side, your invoices, the payment method on file (view only — it cannot be changed or used by this access), and tax registration details. It **cannot** change, stop, restart, resize or delete anything in your cloud. It cannot change payment methods, buy anything, or open your data (no files, no databases, no emails). One honest footnote for Azure: like most Azure reader roles, Cost Management Reader technically includes Microsoft's support-ticket permission, so it could open a Microsoft support request. We will never do that under this review — and removing the role removes that too.

**You stay in control:** you create the access, you name it, and you can revoke it yourself at any time — before, during or after the sprint — without telling us. The moment you delete the role, no new access is possible, and any session already running expires within the hour.

## How the sprint works

### 1. Free 15-minute bill check
A short call first. We look at your monthly spend together and tell you honestly whether a sprint is likely to pay for itself. If it isn't, we say so and there is no charge and no follow-up sales pitch.

### 2. You grant read-only access — we show you the result first
You create the read-only role (instructions provided, help available on the call). We review the account and come back to you with the headline result first: **what you're spending, where we can see likely waste, and our estimated monthly saving — labelled as an estimate**, with the findings we could confirm separated from the ones we'd need to verify with you. Before you have paid anything.

Confirming individual resources — for example whether a disk is truly unattached or a server is truly idle — needs a second, still read-only set of permissions (resource status and usage metrics; it still cannot change anything and cannot open your data). If you proceed after the headline result, we will ask for that separately, in writing, and it is just as revocable as the first role.

### 3. You decide — payment unlocks the detail and the fixes
If the result is worth chasing, you pay the fixed **A$1,999 including GST** (tax invoice provided). Payment unlocks:
- The full written report: every confirmed finding, resource by resource, priced in A$/month, ordered by saving vs risk — plus a short list of suspects we could not confirm and what it would take to check them.
- Implementation of the safe fixes **you approve in writing, one by one**:
  - Scheduling systems off out of hours — only the ones you confirm with us are non-production, and only after we've checked what runs on them overnight (backups, batch jobs, integrations).
  - Rightsizing instances that are oversized on a full month of usage data — peaks, not just averages — done in an agreed window with a backup taken first, and sized back up just as fast if performance suffers.
  - Moving data that hasn't been accessed in over a year to cheaper storage tiers — with the trade-off stated up front: cheaper per month, but getting it back takes hours, not seconds, and archive tiers carry minimum storage periods and retrieval fees. We show that maths before you approve.
- A **30-day bill check**: a month later we re-measure the exact resources we changed and report what they cost before and after — what fell, what didn't, and where we can and can't explain the difference. We don't take credit for falls we didn't cause. (Your whole-bill movement is reported separately, because your own usage changes affect it.)

**Deleting is different — and we treat it that way.** Deleting a volume or snapshot is **permanent and cannot be undone**, so: (1) we tag and rename anything we believe is orphaned and leave it untouched for at least 7 days, so anyone who still needs it can speak up; (2) on the deletion day we first take a snapshot or copy and keep it for 30 days, at your cost (we tell you that cost first — it is normally small); (3) we delete only after your written approval for that specific item; (4) the safety copy is itself deleted after 30 days only with your written OK. If you need the item back inside those 30 days, we restore it from the safety copy. Nothing is deleted on the first pass.

**One honest point about access:** the read-only role can never make a change, so it cannot do the fixes. When we get to fixes, you choose one of two ways, in writing, before anything changes: (1) you or your IT person make each approved change while we direct you step by step and check the result, or (2) you give us a separate, temporary change role that only covers the specific fixes you approved, and you delete it as soon as the fixes are done. We never keep standing write access to your account.

**How approval works:** you approve from a written fix list, not in conversation. Each line names the exact resource, what we will do, what it saves, the risk, whether anything stops, how we undo it if needed, and when we propose to do it. You tick and sign only the lines you want, and you tell us who at your business is authorised to approve changes. We keep that signed list as the record of the work — if it is not on your signed list, we do not do it.

**How fixes are run:** fixes that touch a running system are done in a time window you choose — out of hours if that is safer for you. Before we start, we confirm the system is healthy and that we have a phone number for someone at your business who can be reached during the window. After each fix, on the same day, we check the system is back up and working as expected, and we send you a short note of what was changed and what we checked. If anything looks different from what the review showed, we stop and call you — we do not improvise extra changes.

**What if a fix causes a problem?** We plan every fix so it can be undone, we do running-system fixes in a window you choose, and someone from your business is contactable while we work. If something goes wrong, our first job is to put it back — restoring from the safety copy or reversing the change — before anything else, and we will tell you straight away what happened, what we did, and what it affected. We stay on it with you until the system is back or you tell us to stop. No fix is risk-free, and we won't pretend otherwise — what we can promise is a plan to undo it, and that we deal with it openly and immediately.

If you don't proceed after seeing the headline result, you pay nothing, you keep the headline result, and you revoke the access. That's the deal.

## What we never do

- We never ask for your password, root login or owner account.
- We never change anything in your account before payment **and** your written approval of each individual fix.
- We never buy Reserved Instances or Savings Plans in your name — if a purchase would save you money, we show you the maths and you make the purchase yourself.
- We never redesign or migrate your architecture under this service. If that's what you need, we'll say so and quote it separately.
- No lock-in, no retainer unless you ask for one. About your cost data: we use it only for your review, and we never sell it or share it. We keep the reports and cost exports from your sprint for 90 days after your final report, so we can answer questions and complete the 30-day check, and then we delete them. If you want them deleted sooner, tell us and we will confirm in writing when it is done. The final report itself is yours to keep.

## Price

**A$1,999 including GST — fixed.** Covers one AWS account/organisation (the review covers your organisation's bill as billed through the management account), or one Azure subscription — or the subscriptions under one management group where that route applies (see the access guide). If your setup is bigger than that — multiple organisations, or AWS and Azure both — we'll tell you on the free check call what the extra scope would cost before you commit to anything. Payable only after you have seen the headline result and decided to proceed.

## Common questions

**Is read-only access really safe?**
Yes — it is the same kind of access businesses routinely give their accountants for billing platforms. It can view cost, usage and billing details only. It cannot touch a single running system, and you can delete it yourself at any time.

**What if you find almost nothing?**
That is exactly why you see the headline result before paying. If the waste we find wouldn't comfortably cover the fee, we'll tell you not to proceed.

**How long does it take?**
The review and headline result: typically within 5 business days of access being granted and your cost data being visible to us — if your account needs cost reporting switched on first, AWS can take 24–48 hours to populate it and that adds a day or two; we'll tell you straight away. Fixes are scheduled with you once approved. The bill check follows 30 days after implementation.

**Which clouds?**
AWS and Microsoft Azure. If you're on Google Cloud, ask us — we'll tell you honestly whether we can help.

**Who does the work?**
The review is performed by JSM Global's cloud team, led by an AWS certified engineer.

## Get started

Book the free 15-minute bill check: email **support@jsmglobal.xyz** with your cloud provider (AWS or Azure) and your approximate monthly spend. We'll reply with call times and, if it makes sense to proceed, the step-by-step access instructions.

---

JSM Global Pty Ltd · ABN 42 692 719 789
