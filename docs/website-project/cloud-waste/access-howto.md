# Read-Only Access for Your Cloud Waste Review — How It Works
*A plain-English guide from JSM Global. Keep this page: it also tells you how to switch the access off.*

## The short version

To review your cloud costs, we need to **see** your billing data — nothing more. You create a special read-only "role" in your own AWS or Azure account and let our account use it. That role can look at costs and usage only. It cannot change, stop, restart or delete anything, it cannot buy anything, and it cannot open your files or data.

You create it. You name it. **You can delete it yourself at any time**, and from that moment no new access is possible. We will never ask for your password, your root login, or your account owner login — if anyone ever does, it isn't us.

This access covers the **review only**. Fixes need change access, and that is a separate step — nothing in this guide grants it. If fixes go ahead, we will put the arrangement in writing before any change: exactly which fixes it covers, that it is limited to those services and resources only (never account-owner or full-administrator access), when it starts, and when it ends — normally the same day the fixes are finished. You create that role the same way you created this one, and you delete it the same way. If you prefer, you or your IT person can make the changes yourselves while we direct you — many clients choose that, and it works just as well. The full fix safeguards are in the "If you later approve fixes" section below.

---

## If you're on AWS (about 10 minutes)

You (or your IT person) do this once, signed in as an administrator.

**Step 1 — Turn on billing access for roles (one-time, root user only)**
1. Sign in to the AWS Console as the **root user**.
2. Open **Account** (top-right menu → Account).
3. Scroll to **"IAM user and role access to Billing information"** → Edit → tick **Activate IAM Access** → Update.
   *(Without this switch, no role can open the Billing and Cost Management **console pages** — it's an AWS rule, not ours. The switch grants nothing by itself; the role in Step 2 provides the actual permissions.)*

**Step 2 — Create the review role**
1. Go to **IAM → Roles → Create role**.
2. Choose **"Another AWS account"**.
3. Enter **our AWS account ID** and tick **"Require external ID"**, entering the **external ID** — we send you both in your booking email. (The external ID is a shared secret word that stops anyone else from using the role.)
4. On the permissions screen, search for and tick **`AWSBillingReadOnlyAccess`**.
   ⚠️ **Important:** do **not** pick the policy simply called **"Billing"**. Despite its name, that one allows *changing* budgets and payment methods. We don't want it and don't need it. The correct one is **AWSBillingReadOnlyAccess** — view only.
5. Name the role something clear, e.g. **JSM-Cost-Review**, and create it.
6. Send us the role's **ARN** (shown on the role's summary page — it looks like `arn:aws:iam::123456789012:role/JSM-Cost-Review`).

**Using several AWS accounts?** Create the role in your **management (payer) account** — that is the only account that sees the whole organisation's bill; a role in a member account sees only that account's costs. Two one-time switches are also needed in that account: Activate IAM Access (Step 1) and Cost Explorer enabled by the root user (data appears within about 24 hours). If another provider manages your AWS billing, tell us — we will work out the right account with you on the check call.

**Optional second step — confirming individual resources.** The billing role shows what things cost. It cannot show whether a disk is attached, whether a server is busy, or what a snapshot belongs to. If you proceed after the headline result and want the full resource-by-resource report, we will ask — in writing, and only then — for a second role that adds view-only resource and usage-metric permissions (the AWS job-function policy **ViewOnlyAccess**, or a scoped list we give you). It still cannot change anything and cannot open the data inside your services. The same deletion steps below switch it off.

**What this lets us see:** your bills and invoices (view), Cost Explorer — what each service, account and resource costs and how usage trends — your budgets (view), and how well any Savings Plans / reserved instances are being used. It also lets us view the payment method on file (view only — it cannot be changed or used by this access), tax registration details and account billing information.

**What it cannot do:** start, stop, resize or delete any resource; change payment methods or account settings; create budgets; buy Savings Plans or reserved instances; read any data inside your services (no files in S3, no database contents, no emails). It is a window onto the bill, not a hand on the controls.

**To switch it off:** IAM → Roles → select **JSM-Cost-Review** → **Delete**, and confirm. No new access is possible from that moment. (Any session already in progress expires on its own within an hour; for an instant cut-off, choose **Revoke active sessions** on the role before deleting it.) You can do this at any time, for any reason, without telling us.

---

## If you're on Microsoft Azure (about 5 minutes)

You (or your IT person) do this once, signed in as a subscription Owner.

1. In the **Azure Portal**, go to **Subscriptions** and pick the subscription we're reviewing.
2. Open **Access control (IAM)** → **Add** → **Add role assignment**.
3. On the Role tab, search for and select **Cost Management Reader**.
4. On the Members tab, choose **"User, group, or service principal"**. **One thing to know first: we are outside your organisation, so Azure treats our reviewer as a guest.** Type the full email address we nominate in your booking email — Azure will invite that person as a guest in your Microsoft Entra ID and assign the role in the same step. We then accept the invitation email at our end. Until we accept, the access isn't live — so if we haven't confirmed within a business day, tell us. No guest account, no access: if you later remove the role assignment (below) and delete the guest user, nothing of ours remains in your directory.
5. **Review + assign.**

**Several subscriptions?** The reliable way is to repeat the steps per subscription. If your subscriptions sit under a management group **and** your billing is an Enterprise Agreement or pay-as-you-go (not a Microsoft Customer Agreement or a CSP arrangement), you can instead assign the role once at the management group — with two limits: the management-group view excludes purchases such as reservations and Marketplace items, and EA customers may first need "Account owners can view charges" switched on. Not sure which agreement you're on? Ask us on the check call and we'll tell you which route applies.

**What this lets us see:** cost analysis and forecasts for the subscription, your budgets and export settings (view only), and Azure Advisor's cost-saving recommendations.

**What it cannot do:** create or change budgets or exports; change, stop or delete any resource; open your data — the role has no data access at all. It sees what things cost, never what they contain. One honest footnote: like most Azure reader roles, it technically includes Microsoft's support-ticket permission, so it could open a Microsoft support request. We will never do that under this review — and removing the role removes that too.

**Confirming a specific finding:** this role shows us what everything costs and what Azure Advisor recommends. For a small number of findings — for example confirming a disk is genuinely unattached before anyone deletes it — we may ask you to confirm the resource's status in your own portal, or, only if you're comfortable, add the plain **Reader** role for the review period. We will never ask for more access than the finding needs, and the same removal steps switch any of it off.

⚠️ **Please don't** assign **Contributor**, **Owner** or **Cost Management Contributor** instead — those roles *can* change things. We don't want them and don't need them. **Cost Management Reader** is the view-only one.

**To switch it off:** Subscriptions → your subscription → **Access control (IAM)** → **Role assignments** → select our assignment → **Remove**. Access ends immediately.

---

## If you later approve fixes

The review access above can never make a change. If the review leads to fixes, they run under the separate written arrangement described at the top of this guide — either you (or your IT person) make each approved change while we direct you step by step, or you grant a separate, temporary change role limited to the approved fixes and delete it as soon as the fixes are finished.

Two safeguards apply to every fix, whichever way it is done:

- **Deletions are permanent, so they are never same-day.** Anything we believe is orphaned is first tagged and renamed as a deletion candidate and left untouched for at least 7 days. On the deletion day we take a snapshot or copy first and keep it for 30 days (at your cost — we tell you that cost first). We delete only after your written approval for that specific item, and the safety copy is deleted after 30 days only with your written OK. If you need the item back inside those 30 days, we restore it from the safety copy.
- **If a fix causes a problem,** our first job is to put it back — restoring from the safety copy or reversing the change — before anything else, and we tell you straight away what happened. Fixes to running systems are done in a window you choose, with someone at your business contactable while we work.

---

## Your control, in one list

- You create the access; we can't create it for ourselves.
- It's view-only: costs and usage, never your systems or data.
- No passwords are shared — by you or by us.
- You can revoke it at any time, without telling us. When you tell us you have deleted the role — or when the sprint ends, whichever comes first — we will confirm in writing the date our access ended, list the reports and cost exports we are keeping for our records, and confirm the date those will be deleted (see below).
- We use what we see only for your review. We don't sell it, share it, or use it for anyone else's work.

**About your cost data:** we keep the reports and cost exports from your sprint for 90 days after your final report, so we can answer questions and complete the 30-day check, and then we delete them. If you want them deleted sooner, tell us and we will confirm in writing when it is done. The final report itself is yours to keep.

**Closing the sprint, in order:** (1) any temporary change role is deleted as soon as the fixes are finished — we will ask you to confirm this on the day; (2) please keep the read-only role until your 30-day bill check is done, because that check uses it; (3) once you have the final report, delete the read-only role (IAM → Roles → Delete on AWS; remove the role assignment on Azure — and on Azure, delete our guest user too for a complete clean-up); (4) we then confirm in writing that access has ended and give you the date your stored cost data will be deleted. We will remind you at each step — and if we don't hear back, we will follow up, because an access role nobody remembers is a risk for you, not just clutter.

Questions before you start? Email **support@jsmglobal.xyz** and we'll walk you through it on a call, screen by screen.

JSM Global Pty Ltd · ABN 42 692 719 789
