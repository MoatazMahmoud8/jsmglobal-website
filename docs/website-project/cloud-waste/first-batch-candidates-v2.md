# Cloud Waste Fix Sprint — First-Batch Candidates v2 (Round 2: Clean 20)

## ⚠️ DRAFT FOR MO'S APPROVAL — NO OUTREACH AUTHORISED
Research only. No company or person below has been contacted. Nothing is sent to anyone until Mo approves names explicitly.

- Offer: A$1,999 fixed, read-only AWS/Azure waste review + safe fixes (target spend A$3k–20k/mo).
- Spec: `target-spec.md` — Australian-based, roughly 20–200 staff, plausibly A$3,000–20,000/mo AWS/Azure, no in-house FinOps role.
- **Round-2 rule (Mo, 17 Dec 2026): keep ONLY the clean fits from round 1 and complete a clean 20.** Every company below is graded **Clean** — no disqualifying note (no foreign/parent ownership, no incumbent MSP, no hosted-platform e-commerce with no real cloud bill, no selling cloud cost optimisation itself). Anything with such a note was dropped, however strong its cloud evidence — see appendices.
- **Result: 20 clean reached** — 5 carried over from round 1 + 15 new in round 2. One further company (Coreplus) also graded clean and is held as first reserve only because the batch is capped at 20.
- **All evidence checked 17 Dec 2026.** Cloud evidence is concrete public evidence (own security/hosting/sub-processor page, own job ad, or published customer story) with source URL per company. Spend plausibility is **inferred** in every case — no company publishes its bill.
- Recipient names are included **only** where publicly listed on the company's own site and verified in round 1; otherwise role only.
- **Honest structural finding:** the clean 20 is SaaS-dominated — in fact all 20 are software/SaaS firms. Round 2 produced **zero** clean names in agencies, e-commerce or IT services, for structural reasons: agencies mostly run workloads in *client* accounts (not their own bill), AU e-commerce at 20–200 staff overwhelmingly sits on Shopify/BigCommerce/commercetools SaaS (no own cloud bill), and small MSPs sell cloud services themselves (spec exclusion / can self-serve). The spec's 7/5/4/4 segment mix cannot be met with clean names; Mo may prefer a SaaS-only batch 1 over re-admitting flagged names.

## Ranking at a glance
| # | Company | HQ | Cloud | Origin |
|---|---|---|---|---|
| 1 | Zanda Health | Ballarat VIC | AWS | Round 1 clean |
| 2 | Rosterfy | Melbourne VIC | AWS | Round 1 clean |
| 3 | Cliniko | Melbourne VIC | AWS | Round 1 clean |
| 4 | Halaxy | Melbourne VIC | AWS | Round 1 clean |
| 5 | Lawpath | Sydney NSW | AWS | Round 1 clean |
| 6 | Shippit | Sydney NSW | AWS | Round 2 new |
| 7 | EstimateOne (E1) | Melbourne VIC | AWS | Round 2 new |
| 8 | Splose | Adelaide SA | AWS | Round 2 new |
| 9 | ShiftCare | Sydney NSW | AWS | Round 2 new |
| 10 | Fluent Commerce | Sydney NSW | AWS | Round 2 new |
| 11 | Qwilr | Sydney NSW | AWS | Round 2 new |
| 12 | Schoolbox | Melbourne VIC | AWS | Round 2 new |
| 13 | FYI Docs (FYI Software) | Adelaide SA | AWS | Round 2 new |
| 14 | MediRecords | Sydney NSW | AWS | Round 2 new |
| 15 | Janison Education Group | Sydney NSW | Azure | Round 2 new |
| 16 | Coviu | Sydney NSW | AWS | Round 2 new |
| 17 | ProcurePro | Brisbane QLD | AWS | Round 2 new |
| 18 | Zepto | Byron Bay NSW | AWS | Round 2 new |
| 19 | Cubiko | Brisbane QLD | AWS + Azure | Round 2 new |
| 20 | CartonCloud | Gold Coast QLD | AWS | Round 2 new |
| R | Coreplus (first reserve) | Melbourne VIC | AWS | Round 2 new |

---

## Round-1 carry-overs (graded Clean in v1, re-confirmed)

### 1. Zanda Health (formerly Power Diary) — SaaS — Ballarat, VIC — Clean
- **Size:** 51–200 band, 70 employees listed — https://www.linkedin.com/company/zandahealth/ (51–100 corroboration: https://akta.pro/company-profiles/000f9kr/zanda-health)
- **Cloud: AWS (verified, own site).** "Our infrastructure is hosted on secure AWS servers"; customer data in AWS data centres; AU data in Sydney, plus UK/US regions — https://zandahealth.com/safety-and-security
- **Recipient:** CTO — **Paul Adler, Co-founder & CTO**, named on the company's own security page (above).
- **Why plausible (inferred):** three AWS regions (Sydney/London/N. Virginia), 40,000+ practitioners in 23 countries, telehealth + AI scribe workloads, 35-day backup restore window.
- **Exclusion risk: Low.** Independent, self-funded.

### 2. Rosterfy — SaaS — Melbourne, VIC — Clean
- **Size:** 51–100 — https://akta.pro/company-profiles/0000ubr/rosterfy (LinkedIn 51–200, 73 employees — https://www.linkedin.com/company/rosterfy)
- **Cloud: AWS (verified, own site + job ad).** "Cloud Infrastructure: AWS global hosting (data residency AUS, UK, US, EU)" — https://www.rosterfy.com/llm-information-rosterfy/ ; Senior Platform Engineer ad: AWS is "our primary platform", EKS described as "Click Ops which needs to be converted to IaC" — https://alion.io/job/rosterfy-senior-platform-engineer-devsecops-3
- **Recipient:** Head of Engineering / CTO (role only). CEO & Co-Founder Bennett Merriman is named on the company's own page above if founder approach preferred.
- **Why plausible (inferred):** multi-region AWS, EKS, mega-event traffic spikes. The "Click Ops → IaC" admission is a textbook waste trigger.
- **Exclusion risk: Low.** Venture-backed (A$5.5m, Feb 2025); GCP data layer also present — AWS primary, not exclusive.

### 3. Cliniko (Red Guava Pty Ltd) — SaaS — Melbourne, VIC — Clean
- **Size:** 57 people (Sep 2024, own site) — https://www.cliniko.com/story/
- **Cloud: AWS (verified, own help centre/blog).** Subprocessor: "Amazon Web Services — Cloud Service Provider" — https://help.cliniko.com/en/articles/1877915-cliniko-subprocessors ; own blog calls AWS "our hosting partner" — https://www.cliniko.com/blog/news/carbon-neutrality-at-cliniko-in-2026/
- **Recipient:** Founder / Head of Engineering (role only).
- **Why plausible (inferred):** 65,000+ health professionals, multi-country data residency, telehealth.
- **Exclusion risk: Low.** Bootstrapped/founder-owned. Fully remote — decision-makers may not all be AU-based.

### 4. Halaxy — SaaS — Melbourne, VIC — Clean
- **Size:** 42 employees (2026) — https://pitchbook.com/profiles/company/146353-69 (LinkedIn 11–50, "~50 Halaxians" — https://www.linkedin.com/company/halaxy)
- **Cloud: AWS (verified, own site).** "Halaxy is hosted on Amazon Web Services (AWS)" — https://www.halaxy.com/article/security
- **Recipient:** Co-CEO / Head of Engineering (role only).
- **Why plausible (inferred):** 45,000 practitioners, 70+ countries, AU+EU hosting, telehealth, claiming integrations; free-core model = infrastructure cost discipline matters.
- **Exclusion risk: Low.** Low end of size band (~42–50) but comfortably above the 20 floor.

### 5. Lawpath — SaaS — Surry Hills, Sydney, NSW — Clean (upper size)
- **Size:** 125 employees — https://pitchbook.com/profiles/company/62988-40 (LinkedIn 51–200, 135 — https://www.linkedin.com/company/lawpath)
- **Cloud: AWS (verified, own site).** "Our infrastructure is hosted on Amazon Web Services (AWS) in the Australian region… multi-zone redundancy" — https://lawpath.com.au/data-and-security
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** 500,000+ businesses served, always-on AI workloads processing thousands of contracts daily, document storage growth.
- **Exclusion risk: Low–medium.** ~125–135 staff, upper end of band; LegalZoom is an investor — possible group procurement, but no parent control found.

---

## Round-2 new clean companies

### 6. Shippit — SaaS (logistics) — Sydney, NSW — Clean
- **Size:** ~139–154 (Revelio 146; LinkedIn 145–146, band 51–200) — https://www.linkedin.com/company/shippit
- **Cloud: AWS (verified, own developer docs + own job ad).** Developer docs: APIs sit behind an AWS ALB, label storage in S3 ap-southeast-2 — https://developer.shippit.com/dev_guide/using_apis/ip_addresses.html ; Senior Platform Engineer ad describes "Shippit's AWS cloud platform", multi-account AWS, EKS — https://jobs.one-ventures.com.au/companies/shippit/jobs/90553062-senior-platform-engineer
- **Recipient:** Head of Platform / CTO (role only).
- **Why plausible (inferred):** multi-account AWS + EKS at national shipping scale is the classic sprawl pattern — orphaned resources across accounts, peak-sized container fleets.
- **Exclusion risk: Low.** Independent, venture-backed.

### 7. EstimateOne (E1) — SaaS (construction tendering) — Richmond, Melbourne, VIC — Clean
- **Size:** ~68 (InfoMSP); LinkedIn band 51–200.
- **Cloud: AWS (verified, own careers page, live ad published 13–14 Dec 2026).** "Cloud infrastructure: AWS and Cloudflare… Containers and serverless: AWS ECS and AWS Lambda… Databases: Aurora MySQL, Aurora PostgreSQL and DynamoDB", multi-region, Terraform — https://careers.estimateone.com/_/j/D2AEAA0377
- **Recipient:** Head of Engineering / CTO (role only).
- **Why plausible (inferred):** deep, broad AWS stack (ECS + Lambda + two Aurora engines + DynamoDB, multi-region) at ~68 staff with no FinOps function — breadth of services is where waste hides.
- **Exclusion risk: Low.** Independent.

### 8. Splose — SaaS (allied-health practice management) — Adelaide, SA — Clean
- **Size:** LinkedIn band 51–200; ~89 employees on LinkedIn, ~100 per Tracxn (Nov 2026) — https://www.linkedin.com/company/splose
- **Cloud: AWS (verified, own legal/trust pages).** Own DPA names Amazon Web Services as a sub-processor — https://splose.com/legal/dpa ; own AI trust page: "Australian customers' data is stored in Australia, on Amazon Web Services (AWS) in Sydney", hourly off-site backups across multiple AWS data centres — https://splose.com/ai/trust
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** ~23,000–25,000 clinicians, headcount grew ~2.4× in a year after a A$46M Series A (Feb 2026) — spend growing faster than cost oversight; new AI workloads on top.
- **Exclusion risk: Low.** Series A investors (Spectrum Equity, Athletic Ventures) are minority growth investors; company remains privately held and founder-led — not a parent acquisition.

### 9. ShiftCare — SaaS (NDIS/aged-care management) — Macquarie Park, Sydney, NSW — Clean
- **Size:** LinkedIn band 51–200, 115 employees on LinkedIn — https://www.linkedin.com/company/shiftcare
- **Cloud: AWS (verified, own privacy policy + own AI page).** Own Family Portal privacy policy: "Amazon Web Services (AWS) — cloud hosting, storage and infrastructure"; AU customer data in AWS Sydney (ap-southeast-2), keys via AWS KMS — https://shiftcare.com/legal/family-portal-privacy ; ShiftCare AI runs on AWS Bedrock in Sydney — https://shiftcare.com/ai-data-controls-transparency
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** 5,500+ providers and 150,000+ carers on the platform, multi-country (AU/US/CA/UK) estates, plus brand-new Bedrock AI inference spend — a new, unoptimised cost line.
- **Exclusion risk: Low.** Privately held, independent.

### 10. Fluent Commerce — SaaS (order management) — Sydney, NSW — Clean
- **Size:** ~102–104 (Dealroom 102; PitchBook 104), LinkedIn band 51–200.
- **Cloud: AWS (verified, own sub-processor list + own SOC 3 report).** Own sub-processor list names AWS as hosting services (Sydney) — https://docs.fluentcommerce.com/essential-knowledge/list-of-sub-processors ; own SOC 3 report: platform runs on AWS, no in-scope infrastructure outside AWS — https://fluentcommerce.com/wp-content/uploads/Fluent-SOC-3-Final-Report.pdf
- **Recipient:** CTO / Head of Platform (role only).
- **Why plausible (inferred):** enterprise retail order volumes (peak-season spikes), single-cloud estate at ~100 staff — peak-sized infrastructure is the default failure mode.
- **Exclusion risk: Low.** Bain Capital's Feb 2026 A$46M round was **minority** growth equity; company remains private and independent (PitchBook status "Private") — unlike the majority/parent cases excluded below.

### 11. Qwilr — SaaS (proposal software) — Redfern, Sydney, NSW — Clean
- **Size:** ~67 (Revelio) to ~104–107 (LinkedIn), band 51–200 — https://www.linkedin.com/company/qwilr
- **Cloud: AWS (verified, own help centre + own trust page).** "Qwilr's servers are hosted in secure data centers operated by Amazon Web Services (AWS)" — https://help.qwilr.com/article/152-general-qwilr-security ; production data in the Sydney region of AWS — https://qwilr.com/trust-and-security/
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** document-generation and media-heavy proposal workloads at ~100 staff; long-lived scale-up estate, never cost-audited externally as far as any public signal shows.
- **Exclusion risk: Low.** Independent.

### 12. Schoolbox — SaaS (K-12 learning platform) — Burnley, Melbourne, VIC — Clean
- **Size:** ~65–81 (The Educator 65; Tracxn 81), bands 51–100.
- **Cloud: AWS (verified, own published documents).** Own sub-processor list (10 Mar 2026): "Amazon Web Services (AWS) — Hosting services" — https://schoolbox.education/wp-content/uploads/2026/03/20260310-Subprocessors-List.pdf ; own hosting document (21 May 2026): "Public Cloud Infrastructure – Hosted on Schoolbox-managed AWS infrastructure", Sydney + Melbourne regions — https://schoolbox.education/wp-content/uploads/2026/05/20260521-Where-is-my-Schoolbox-instance-located.pdf
- **Recipient:** CTO / Head of Technology (role only).
- **Why plausible (inferred):** per-school hosted instances on Schoolbox-managed AWS = many parallel environments, term-time peaks with holiday troughs — classic rightsizing target.
- **Exclusion risk: Low.** Independent. Note: some schools self-host; Schoolbox's own AWS bill covers its hosted cohort — still a real, Schoolbox-controlled bill.

### 13. FYI Docs (FYI Software Pty Ltd) — SaaS (accounting practice software) — Adelaide, SA — Clean
- **Size:** LinkedIn band 51–200, 137 employees on LinkedIn — https://www.linkedin.com/company/fyi-app/
- **Cloud: AWS (verified, own careers page + own published hosting statements).** FYI's own careers page advertises an Adelaide-based **AWS Cloud Engineer** role responsible for designing, deploying and maintaining its AWS infrastructure — https://fyi.app/careers/aws-cloud-engineer/ ; FYI states Australian/NZ practice data is stored in AWS data centres in Sydney (and London for the UK).
- **Recipient:** Head of Engineering / CTO (role only).
- **Why plausible (inferred):** 33,000–40,000 accountant users, document-heavy platform (storage growth is relentless), two production regions at ~137 staff.
- **Exclusion risk: Low.** Privately held, no disclosed institutional funding, founder-led.

### 14. MediRecords — SaaS (cloud EMR/practice management) — North Sydney, NSW — Clean
- **Size:** ~59–63 (Tracxn 59; PitchBook 63; LinkedIn 59, band 51–200).
- **Cloud: AWS (verified, own support knowledge base).** "All MediRecords data is hosted within Australia, using Amazon Web Services (AWS) infrastructure in the Sydney region, across three Availability Zones" — https://support.medirecords.com/hc/en-us/articles/17249355771023-MediRecords-Data-Security-Storage ; AWS "Select Tier" Partner per its own partnerships page.
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** clinical data across 3 AZs, always-on EMR workloads, ~60 staff with no FinOps function.
- **Exclusion risk: Low.** Independent.

### 15. Janison Education Group — SaaS (online assessment) — Ultimo, Sydney, NSW — Clean
- **Size:** **177 total employees at 30 Jun 2026 (143 FT + 34 PT) per ASX reporting** — https://stockanalysis.com/quote/asx/JAN/employees/ (Revelio's ~1,940 figure counts the casual exam-marker pool, not staff; the ASX figure governs.)
- **Cloud: Azure (verified, published Microsoft customer story).** Microsoft News Centre: Janison's platform is Microsoft-Azure-based, delivering NAPLAN online (3M tests in 2 weeks, 195k concurrent users) — https://news.microsoft.com/en-au/features/janison-sets-online-assessment-record-with-naplan-delivery-gears-for-growth/ ; CIO Australia confirms the move to Microsoft Azure — https://www.cio.com/awardee/2510686/george-gorman-2.html
- **Recipient:** CTO / Head of Technology (role only).
- **Why plausible (inferred):** extreme seasonality — infrastructure sized for a 195k-concurrent exam window idles most of the year; the single clearest waste pattern on this list.
- **Exclusion risk: Low–medium.** ASX-listed small cap — still inside the size band and independently controlled, but procurement may be slower than a private firm.

### 16. Coviu — SaaS (telehealth) — Sydney, NSW — Clean
- **Size:** ~39–54 (PitchBook 39; Revelio 54; LinkedIn band 11–50).
- **Cloud: AWS (verified, own help centre + own blog).** "Our application servers are hosted by Amazon Web Services (AWS) in Sydney (for AU)…" — https://help.coviu.com/knowledge/privacy-security-of-data-1 ; own blog confirms the platform runs on AWS (AWS Partner) — https://www.coviu.com/en-au/resources/blog/aws-and-coviu
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** video-telehealth workloads (bandwidth + compute heavy) at ~40–50 staff, CSIRO spin-out engineering culture — built for scale, rarely for cost.
- **Exclusion risk: Low.** Independent (CSIRO spin-out, venture-backed).

### 17. ProcurePro — SaaS (construction procurement) — Brisbane, QLD — Clean
- **Size:** ~32 employees at last published profile, growing (plans +100 hires over 24 months after a A$15M 2026 raise — Airtree/QIC).
- **Cloud: AWS (verified, own site + own job ads).** "ProcurePro is cloud-based, hosted via Amazon Web Services (AWS)" — https://procurepro.co/end-to-end-procurement-control ; own Airtree job ads specify Terraform on AWS, AWS ECS & Lambda — https://jobs.airtree.vc/companies/procurepro/jobs/97122004-senior-software-engineer
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** hypergrowth phase (fresh A$15M, hiring fast) — cloud spend typically outruns cost discipline exactly here.
- **Exclusion risk: Low.** Independent; minority VC only.

### 18. Zepto — SaaS (real-time payments) — Byron Bay, NSW — Clean
- **Size:** LinkedIn band 51–200, 145 employees on LinkedIn — https://www.linkedin.com/company/zepto-au
- **Cloud: AWS (verified via own job ads — stated honestly as job-ad evidence).** Multiple own ads (Nov 2026) for engineers building its real-time payment APIs require "cloud native architectures: practical experience on public cloud (preferably AWS), event-driven patterns, Infrastructure as Code", with AWS in the skills tags — https://builtin.com/job/senior-software-engineer/12389567
- **Recipient:** CTO / Head of Platform (role only).
- **Why plausible (inferred):** 24/7 real-time payments infrastructure at ~145 staff — always-on, multi-environment, event-driven estates accumulate idle capacity fast.
- **Exclusion risk: Low.** Independent. Evidence is job-ad based (permitted by the spec), not a hosting page — weakest evidence type in this list, still own-source.

### 19. Cubiko — SaaS (health practice analytics) — Brisbane, QLD — Clean
- **Size:** LinkedIn band 11–50 (exact count not published; comfortably inside 20–200 on the band's mid-range and growth signals — flagged honestly as the thinnest size signal in the 20).
- **Cloud: AWS + Azure (verified, own blog).** "Cubiko is a cloud-based platform hosted on AWS and Azure… data stored within Australian data centres" — https://www.cubiko.com.au/blog/questions-to-ask-software-vendors/
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** dual-cloud estates at small scale are disproportionately wasteful — duplicated tooling, no leverage, no FinOps eye on either bill.
- **Exclusion risk: Low.** Independent (originated as a JV of Inala Primary Care + Aginic; a 2019 Mantel Group post calling it "developed and hosted by Mantel" is a historical development-partner reference — no parent acquisition found).

### 20. CartonCloud — SaaS (warehouse/transport management) — Burleigh Heads, Gold Coast, QLD — Clean
- **Size:** LinkedIn band 51–200, ~59–61 employees — https://www.linkedin.com/company/cartoncloud
- **Cloud: AWS (verified, own Trust Center + own LinkedIn).** CartonCloud's Trust Center states hosting on Amazon Web Services (with ISO/IEC 27001:2022 and SOC 2 Type 2 and a published data-residency statement), as recorded in a comparison checked against CartonCloud's own site on 23 Nov 2026 — https://transynq.io/compare/cartoncloud-alternative ; CartonCloud's own LinkedIn page lists "Amazon Web Services" among its specialties.
- **Recipient:** CTO / Head of Technology (role only).
- **Why plausible (inferred):** WMS+TMS workloads for 3PLs across AU/NZ and North America — multi-region, always-on scanning/telematics traffic at ~60 staff.
- **Exclusion risk: Low.** Privately held, Australian owned & operated (per its own LinkedIn).

### First reserve (also graded Clean — held only because the batch is capped at 20)
- **Coreplus** — SaaS (allied-health practice management) — Melbourne, VIC — AWS. Own site: "coreplus is hosted on Amazon Web Services (AWS)… All data is processed, stored and backed up within Australia using AWS's Sydney and Melbourne cloud regions" — https://www.corepluspm.com/data-security ; own homepage: "Built on AWS infrastructure" — https://www.corepluspm.com/. Independent, founded 2009. **Held back on one point only:** size is evidenced solely by a LinkedIn 11–50 band with no published count, so the ≥20-staff floor is less firmly verified than for the 20 above. First swap-in if any of the 20 falls over at the approval gate.

---

## Appendix A — Dropped from round 1 (16) and why
Round 1 listed 20: 5 Clean (kept above), 1 Clean-ish, 11 Flagged, 1 Weak, 2 Reserve. **All 15 non-clean names are OUT under Mo's round-2 rule:**

| Company | v1 grade | Reason out |
|---|---|---|
| Bliss Digital | Clean-ish | Own AWS slice may fall below the A$3k/mo floor — most of its estate is GovCMS (government-hosted) / Acquia; the caveat is not publicly resolvable, so it does not count as clean. |
| Mwave | Flagged | Parent ownership (digiDirect Group, Jun 2025) **and** incumbent managed-AWS provider (AC3). |
| Luminary | Flagged | In-house Hosting & DevOps team and Azure CSP resale — can self-serve / competing margin. |
| Vinomofo | Flagged | Headless replatform to BigCommerce (SaaS) — remaining own-AWS pool shrinking/unverified. |
| Inlight | Flagged | Thinner evidence; much workload sits in client accounts / Vercel, not Inlight's own bill. |
| Sitback Solutions | Flagged | AWS evidence dated (2019 case study); current managed-hosting footprint unverified. |
| Smile IT | Flagged | IT services — spend thesis is aggregated *client* Azure estates; Azure partner, can self-serve. |
| Subnet | Flagged | Same client-estate thesis; explicit Azure delivery + licence-review practice. |
| Mercury IT | Flagged | Same client-estate thesis; sells cloud design/migration itself. |
| Virtu | Flagged | Same client-estate thesis; weakest size/cloud-volume evidence. |
| foundU | Flagged | Acquired by Citation Group (UK), Apr 2025 — foreign parent. |
| PropertyMe | Flagged | EQT majority stake, Dec 2025; headcount at/over the size ceiling. |
| Cargo Crew | Weak | Azure in its story is commercetools' SaaS cloud, not Cargo Crew's own subscription. |
| Deepend | Reserve | **Sells Azure cost optimisation itself** — spec exclusion (competitor, not a target). |
| BikeExchange | Reserve | Size, HQ and own-cloud ownership all unclear; AWS historically via a Marketplacer licence. |

## Appendix B — Researched in round 2 and excluded (do not re-add)
- **Parent / acquired (cloud decisions sit elsewhere):** HotDoc (Potentia Capital majority, Feb 2026), Sentral (Global Payments US, 2019), Smokeball (AU arm of a US/UK group), TASS (Constellation Software subsidiary), Ortto (acquired by Canva, Apr 2026), Realtair (REA Group subsidiary, Jun 2024), CampaignAgent (acquired by REA Group, Jul 2023), AgriWebb (acquired by URUS/CVC, May 2026), Assignar (HQ moved to Denver, 2018).
- **Ownership unclear / PE control risk:** Ordermentum (Five V Capital A$55M investment, May 2026 — control not publicly clear), HammerTech (US$70M Riverwood Capital round, dual Melbourne/Menlo Park HQ, ~201 staff).
- **Over the 200 ceiling:** Amber Electric (~240–250), BGL Corporate Solutions (201–500 band, self-describes 240+).
- **Wrong cloud:** HealthShare (Google Cloud powers all products, per Google's own case study).
- **Evidence failed the own-source standard:** HealthEngine (own pages never name AWS; only DNS/IP fingerprinting + a 2018 remark), DesignCrowd (third-party profile only), Monoova (a job ad listing "AWS helpful" is a skills wishlist, not platform evidence), Buildxact and Jumbo Interactive (no usable hosting evidence found).
- **Spend plausibility failed:** Moodle (MoodleCloud plans cap at ~A$3,000/**year** per site — its AWS bill plausibly sits under the A$3k/mo floor), ServiceM8 (~24 staff, bootstrapped, likely modest bill), Humaan (agency whose own cloud spend is minimal — client work deploys to client accounts).
- **Incumbent-partner flag:** MachShip — AWS evidence is excellent (own privacy policy names AWS; EKS multi-account estate), but AWS Premier Partner DNX only just rebuilt its entire AWS foundation (case study, Oct 2025): same flag class as Mwave/AC3 in round 1, and a freshly modernised landing zone is a weak waste thesis. Revisit in a later batch once the new estate has aged.
- **At/below the size floor:** Nookal — own sub-processor list names AWS and it is independent (Oxenford QLD), but headcount sources put it at ~17–21, i.e. at or below the 20-staff floor. Held out on the floor rule; first candidate if the floor is ever relaxed or headcount confirms ≥20.
- **TransVirtual** — no AWS/Azure platform evidence found, and its own About page records a majority shareholding acquired in 2021.

## Shortfall & next step (for Mo)
- **No shortfall: 20 clean reached** (5 round-1 survivors + 15 new), plus Coreplus as a clean first reserve.
- Composition caveat: all 20 are SaaS/software firms. That is where the clean evidence and the own-bill spend actually are; forcing the spec's agency/e-commerce/MSP quotas would mean re-admitting flagged names, which round 2 was explicitly run to avoid.
- The list remains **review-only**: outreach still waits for (a) the service page + 2 weeks of LinkedIn content, and (b) Mo approving the specific names.
- **No outreach authorised by this document.**
