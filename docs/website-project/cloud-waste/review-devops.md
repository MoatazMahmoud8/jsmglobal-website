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
