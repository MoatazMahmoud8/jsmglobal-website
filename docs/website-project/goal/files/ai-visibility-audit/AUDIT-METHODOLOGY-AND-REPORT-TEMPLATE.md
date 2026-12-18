# AI Visibility Audit — Methodology & Client Report Template
**Status: DRAFT for Mo's approval — internal methodology + the structure of the report a client receives.**
Product: one-off audit, **A$590**. Not a platform, not a subscription, not ongoing monitoring.

---

## Part 1 — Methodology

### 1. Inputs collected before testing
- Client's trading name (and any former/alias names customers might use)
- Website URL, Google Business Profile name, suburb(s)/service area, state
- Services/products they most want to be recommended for
- Up to 3 named competitors (if the client doesn't name any, we identify the businesses the AI platforms themselves recommend during testing and use those as the comparison set — noted in the report)

### 2. Selecting the 20 buying questions (with the client)
- Draft questions from the client's industry, services and service area, written the way a buyer types/speaks to an AI assistant — intent to buy, book, hire or visit, not informational trivia.
- Mix guideline (keeps audits comparable):
  - ~8 × "best / recommended [service] in [area]" style
  - ~6 × problem-based ("my [problem] — who should I call in [area]?")
  - ~4 × specific-need ("[service] that offers [specific feature]")
  - ~2 × direct-name check ("what can you tell me about [business name]?" / "is [business name] good for [service]?")
- Client approves the final 20 before testing. The approved list is frozen and logged verbatim — questions are never edited mid-audit.

### 3. Testing protocol (same for every platform, every audit)
- Platforms: **ChatGPT, Google AI (AI Overviews / AI Mode as presented to a signed-out Australian user), Gemini, Perplexity.**
- **Fresh session for every question** — new chat/session, no prior conversation history, so earlier answers can't influence later ones.
- **Location context: Australia** — use the platform's Australian entry point / region settings where available; where a platform allows location to be stated, the question's area wording (suburb/state) carries the location. Record which setting was used.
- **Exact prompt logging** — the exact text of each question is pasted verbatim from the frozen list; no rephrasing, no follow-up prompts, no "are you sure?" nudges. One question, one answer, logged.
- **Default settings** — no custom instructions, memory features or personalisation that a typical first-time customer wouldn't have; if a platform forces a signed-in state, use a neutral test account and note it.
- **Timing** — all 80 tests (20 questions × 4 platforms) run inside one testing window; date and approximate time of each test recorded.
- **No cherry-picking** — if an answer is ambiguous, it's scored as recorded and the ambiguity is noted, never re-asked until a "better" answer appears.

### 4. Scoring (per question × platform)
| Code | Meaning |
|---|---|
| **FOUND — Recommended** | Client's business is named as a recommendation/option |
| **FOUND — Mentioned** | Client's business is named but not recommended (e.g. listed neutrally, or with a caveat) |
| **NOT FOUND — Competitor instead** | Client absent; one or more competitors named (record which) |
| **NOT FOUND — No local result** | Client absent; answer is generic/national with no specific business named |
Also record for each result: **position/prominence** (first named / among several / last named) and any **factual errors** the AI states about the client (wrong services, wrong area, wrong hours, invented details) — errors are flagged separately because they often point to a basic fix.

### 5. Evidence capture
- Screenshot of each answer (or full-text capture where screenshots aren't practical) saved with filename: `Q##-platform-YYYYMMDD`.
- Verbatim quote of the sentence(s) naming the client or competitors, pasted into the working file — never paraphrased.
- A result is only scored FOUND if the business name actually appears in the captured answer.

### 6. Basic fixes (included in the fee)
Applied during the audit where they're simple, factual and within the client's own public presence, e.g.:
- Correcting inconsistent business name / address / phone / category across the client's website and public listings the client gives us access to
- Adding/correcting a plain-language services description on the client's own website/listing so platforms have accurate source text
- Fixing obviously wrong or missing details (dead links to the business, wrong service area) that the client confirms
Every fix is logged (what, where, before/after) and listed in the report. Anything beyond basic fixes is **not** done — it goes into Recommendations. **Fixes are never described as guaranteeing any change to AI answers.**

### 7. Internal QA / consistency rules
- Two audits must be comparable: same protocol, same scoring codes, same report structure, every time.
- Before delivery: a second pass re-checks 5 randomly chosen results against their evidence files.
- Raw evidence (screenshots + logs) retained with the job file; the report must be fully traceable back to it.
- No result is upgraded/downgraded after scoring without a written note of why.
- Report language check before sending: no "guarantee", "will rank", "will appear", or similar promise words anywhere.

---

## Part 2 — Client Report Template

**AI Visibility Audit — [Business Name]**
Prepared by JSM Global · Audit date: [date] · One-off audit — results are a snapshot of answers recorded on the audit date.

### 1. Summary scorecard
| Platform | Recommended | Mentioned | Not found | Times a competitor was named instead |
|---|---|---|---|---|
| ChatGPT | /20 | /20 | /20 | |
| Google AI | /20 | /20 | /20 | |
| Gemini | /20 | /20 | /20 | |
| Perplexity | /20 | /20 | /20 | |
| **Total** | **/80** | | | |
Plus: 3–5 plain-English headline findings (what AI tells your customers today, in one page).

### 2. Question-by-question results
Table: # | The question (verbatim) | ChatGPT | Google AI | Gemini | Perplexity — each cell = score code + the verbatim quote naming who was recommended.

### 3. Competitor comparison
Table: Competitor | Times recommended | Times mentioned | On which questions/platforms they beat you | What they appear to be recommended for.

### 4. Accuracy issues found
Any wrong facts AI stated about the business (with the quote and the correct fact).

### 5. Basic fixes applied (included in your audit fee)
Table: Fix | Where | Before | After.

### 6. Recommended next steps
Clearly labelled **recommendations, not promises**: what we'd suggest doing next (which may include work the client can do themselves, and work JSM could quote separately). Each recommendation states why, based on the evidence above.

### 7. Method & limitations
One page: how testing was done (fresh sessions, Australian context, frozen question list), and the honest limits — AI answers vary between users and change over time; this report is the recorded snapshot from the audit date, evidenced in full in our working files (available on request).

### Appendix (on request)
Full answer captures for all 80 tests.
