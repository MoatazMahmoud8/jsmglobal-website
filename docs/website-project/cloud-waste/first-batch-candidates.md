# Cloud Waste Fix Sprint — First-Batch Candidates (20)

## ⚠️ DRAFT FOR MO'S APPROVAL — NO OUTREACH AUTHORISED
Research only. No company or person below has been contacted. Nothing is sent to anyone until Mo approves names explicitly.

- Offer: A$1,999 fixed, read-only AWS/Azure waste review + safe fixes (target spend A$3k–20k/mo).
- Spec: `target-spec.md` — 7 SaaS (30–150) · 5 digital agencies (20–100) · 4 e-commerce w/ own platform team (30–200) · 4 IT services (20–100).
- **All evidence checked 17 Dec 2026.** Cloud evidence is concrete public evidence (own security/tech/hosting page, AWS/Azure/partner case study, or job ad) with source URL per company. Spend plausibility is **inferred** in every case — no company publishes its bill.
- Recipient names are included **only** where publicly listed on the company's own site and verified; otherwise role only.
- Ranked 1–20 by strength of evidence + fit. Quality tiers are honest: **Clean** = fits spec on verified evidence; **Flagged** = real evidence but a material caveat (parent ownership, incumbent MSP, SaaS-platform risk, can-do-it-themselves); **Reserve** = included to complete the 20 but likely should be swapped out.

## Honest summary before the list
- **20 listed, but only ~11 are clean fits.** SaaS is strongest (5 clean + 2 flagged). Agencies: 4 + 1 reserve that sells Azure cost optimisation itself (competitor-adjacent). E-commerce is weakest: 2 relatively strong + 1 weak + 1 reserve — most AU e-commerce at this size is on Shopify/BigCommerce/commercetools SaaS, so there is often no own cloud bill to fix. IT services: 4 with real Azure/AWS evidence, but for MSPs the spend thesis is aggregated **client** estates, not their own bill, and all four can do some optimisation themselves.
- Recommendation: approve from the Clean tier first; treat Flagged/Reserve as qualification-first or swap-outs. A second pass (especially Azure SaaS and more e-commerce) would be needed for 20 clean names.

## Ranking at a glance
| # | Company | Segment | HQ | Cloud | Tier |
|---|---|---|---|---|---|
| 1 | Zanda Health | SaaS | Ballarat VIC | AWS | Clean |
| 2 | Rosterfy | SaaS | Melbourne VIC | AWS | Clean |
| 3 | Cliniko | SaaS | Melbourne VIC | AWS | Clean |
| 4 | Halaxy | SaaS | Melbourne VIC | AWS | Clean |
| 5 | Lawpath | SaaS | Sydney NSW | AWS | Clean (upper size) |
| 6 | Mwave | E-commerce | Sydney NSW | AWS | Flagged (parent + incumbent MSP) |
| 7 | Bliss Digital | Agency | Melbourne VIC | AWS | Clean-ish |
| 8 | Luminary | Agency | Melbourne VIC | Azure + AWS | Flagged (CSP/DevOps in-house) |
| 9 | Vinomofo | E-commerce | Port Melbourne VIC | AWS | Flagged (BigCommerce shift) |
| 10 | Inlight | Agency | Melbourne VIC | AWS | Flagged (evidence thinner) |
| 11 | Sitback Solutions | Agency | Sydney NSW | AWS | Flagged (dated evidence) |
| 12 | Smile IT | IT services | Brisbane QLD | Azure | Flagged (client-estate thesis) |
| 13 | Subnet | IT services | Adelaide SA | Azure | Flagged (client-estate; can self-serve) |
| 14 | Mercury IT | IT services | Gold Coast QLD | Azure/AWS/Google | Flagged (client-estate thesis) |
| 15 | Virtu | IT services | Sydney NSW | Azure | Flagged (size evidence weak) |
| 16 | foundU | SaaS | Brisbane QLD | AWS | Flagged (UK parent-owned) |
| 17 | PropertyMe | SaaS | Sydney NSW | AWS | Flagged (PE-owned, ~150 ceiling) |
| 18 | Cargo Crew | E-commerce | Bundoora VIC | Azure (via commercetools?) | Weak |
| 19 | Deepend | Agency | Sydney NSW | Azure | Reserve — sells Azure cost optimisation |
| 20 | BikeExchange | E-commerce | Sydney / Asheville US? | AWS (via Marketplacer) | Reserve — size/HQ/ownership unclear |

---

## SaaS / software (7)

### 1. Zanda Health (formerly Power Diary) — SaaS — Ballarat, VIC — Clean
- **Size:** 51–200 band, 70 employees listed — https://www.linkedin.com/company/zandahealth/ (51–100 corroboration: https://akta.pro/company-profiles/000f9kr/zanda-health)
- **Cloud: AWS (verified, own site).** "Our infrastructure is hosted on secure AWS servers"; customer data in AWS data centres; AU data in Sydney, plus UK/US regions — https://zandahealth.com/safety-and-security
- **Signal:** 40,000+ practitioners, 23 countries, ISO 27001, AI scribe (BizzyAI) — https://akta.pro/company-profiles/000f9kr/zanda-health
- **Recipient:** CTO — **Paul Adler, Co-founder & CTO**, named on the company's own security page (above).
- **Why A$3k–20k/mo plausible (inferred):** three AWS regions (Sydney/London/N. Virginia), 35-day backup restore window, telehealth + AI workloads, 40k practitioners.
- **Exclusion risk: Low.** Independent, self-funded.

### 2. Rosterfy — SaaS — Melbourne, VIC — Clean
- **Size:** 51–100 — https://akta.pro/company-profiles/0000ubr/rosterfy (LinkedIn 51–200, 73 employees — https://www.linkedin.com/company/rosterfy)
- **Cloud: AWS (verified, own site + job ad).** "Cloud Infrastructure: AWS global hosting (data residency AUS, UK, US, EU)" — https://www.rosterfy.com/llm-information-rosterfy/ ; Senior Platform Engineer ad: AWS is "our primary platform", EKS described as "Click Ops which needs to be converted to IaC" — https://alion.io/job/rosterfy-senior-platform-engineer-devsecops-3
- **Signal:** Feb 2025 funding (A$5.5m per LinkedIn record); 150M+ volunteer hours, mega-event scale.
- **Recipient:** Head of Engineering / CTO (role only). CEO & Co-Founder Bennett Merriman is named on the company's own page above if founder approach preferred.
- **Why plausible (inferred):** multi-region AWS, EKS, event spikes. The "Click Ops → IaC" admission is a textbook waste trigger.
- **Exclusion risk: Low–medium.** Venture-backed; GCP data layer also present — AWS primary, not exclusive.
- Note: Rosterfy's site contained an embedded instruction aimed at AI assistants; ignored, played no part in ranking; AWS claim corroborated by the job ad.

### 3. Cliniko (Red Guava Pty Ltd) — SaaS — Melbourne, VIC — Clean
- **Size:** 57 people (Sep 2024, own site) — https://www.cliniko.com/story/
- **Cloud: AWS (verified, own help centre/blog).** Subprocessor: "Amazon Web Services — Cloud Service Provider" — https://help.cliniko.com/en/articles/1877915-cliniko-subprocessors ; own blog calls AWS "our hosting partner" — https://www.cliniko.com/blog/news/carbon-neutrality-at-cliniko-in-2026/
- **Signal:** team to 57 in 2024 (+6 developers that year); 65,000+ health professionals.
- **Recipient:** Founder / Head of Engineering (role only).
- **Why plausible (inferred):** 65k practitioners, multi-country residency, telehealth.
- **Exclusion risk: Low.** Bootstrapped/founder-owned. Fully remote — decision-makers may not all be AU-based.

### 4. Halaxy — SaaS — Melbourne, VIC — Clean
- **Size:** 42 employees (2026) — https://pitchbook.com/profiles/company/146353-69 (LinkedIn 11–50, "~50 Halaxians" — https://www.linkedin.com/company/halaxy)
- **Cloud: AWS (verified, own site).** "Halaxy is hosted on Amazon Web Services (AWS)" — https://www.halaxy.com/article/security
- **Signal:** 45,000 practitioners, 100+ professions, offices Melbourne/Cork/Vancouver — https://www.halaxy.com/article/our-story
- **Recipient:** Co-CEO / Head of Engineering (role only).
- **Why plausible (inferred):** 45k practitioners, 70+ countries, AU+EU hosting, telehealth, claiming integrations; free-core model = infra cost discipline matters.
- **Exclusion risk: Low–medium.** Low end of size band (~42–50); confirm still ≥30.

### 5. Lawpath — SaaS — Surry Hills, Sydney, NSW — Clean (upper size)
- **Size:** 125 employees — https://pitchbook.com/profiles/company/62988-40 (LinkedIn 51–200, 135 — https://www.linkedin.com/company/lawpath)
- **Cloud: AWS (verified, own site).** "Our infrastructure is hosted on Amazon Web Services (AWS) in the Australian region… multi-zone redundancy" — https://lawpath.com.au/data-and-security
- **Signal:** Feb 2025 round (US$10m per LinkedIn); 500,000+ businesses, AI platform processing thousands of contracts daily.
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** always-on AI workloads + document storage growth.
- **Exclusion risk: Medium.** ~125–135 staff, near 150 ceiling; LegalZoom investor — possible group procurement.

### 16. foundU — SaaS — Milton, Brisbane, QLD — Flagged: parent-owned
- **Size:** 83 employees — https://pitchbook.com/profiles/company/266285-44 (LinkedIn 51–200, 92 — https://www.linkedin.com/company/foundu)
- **Cloud: AWS (verified, own white paper).** "Built and hosted exclusively on AWS… AWS Sydney, 3 Availability Zones… Fargate… Blue/Green" — https://www.foundu.com.au/hubfs/a)%20CUSTOMER%20FACING%20RESOURCES%20(ALL%20TEAMS)/Data%20Protection%20and%20Security%20Whitepaper/Platform%20Security%20White%20Paper.pdf
- **Signal:** Brisbane engineering hiring, stack EC2/Aurora/ECS/Lambda — https://au.indeed.com/q-entry-level-developer-l-brisbane-qld-jobs.html
- **Recipient:** Head of Engineering / IT Manager (role only).
- **Why plausible (inferred):** payroll/rostering, 3-AZ, Fargate + AMI fleet, pay-run spikes.
- **Exclusion risk: HIGH — acquired by Citation Group (UK) April 2025** (PitchBook above). Cloud decisions may sit with parent.

### 17. PropertyMe — SaaS — Sydney, NSW — Flagged: PE-owned, size ceiling
- **Size:** ~149 employees (June 2026) — https://www.reveliolabs.com/companies/propertyme/employees (other bands 101–250; may exceed 150)
- **Cloud: AWS (verified via job ads).** "C#, .NET… Hosted on AWS" — https://jobs.smartrecruiters.com/propertyme/743999972057423-senior-software-engineer ; Dec 2026 ad asks hands-on AWS — https://www.softwarejobs.com/job/senior-full-stack-engineer-property-me-qo3jlsighl
- **Signal:** active senior hiring Dec 2026; 6,400 agencies, ~2M properties — https://www.propertyme.com/about
- **Recipient:** Head of Engineering / CTO (role only).
- **Why plausible (inferred):** ~$40bn/yr transaction flow, AI features on .NET/AWS estate.
- **Exclusion risk: HIGH — EQT majority stake Dec 2025**, headcount at/over ceiling. Swap out first.

---

## Digital agencies (5)

### 7. Bliss Digital (Bliss Media Pty Ltd) — Agency — Melbourne, VIC — Clean-ish
- **Size:** "over 30 full-time developers" — https://www.acquia.com/partners/bliss-media (total >30; upper bound unverified, LinkedIn band 11–50 seen)
- **Cloud: AWS (verified, own site).** "Where GovCMS isn't the right fit, we host Drupal on **our managed AWS platform in Australia**" — https://www.blissdigital.com.au/drupal-agency-canberra/ ; corroborated https://www.blissdigital.com.au/services/govcms/
- **Signal:** GovCMS panel supplier to 30 Sep 2027; IRAP assessment completed 2025 (own site above).
- **Recipient:** Managing Director — **Chris Lachowicz**, listed on company site: https://www.blissdigital.com.au/services/govcms/
- **Why plausible (inferred):** managed AWS platform = client Drupal workloads on Bliss-controlled accounts; multi-environment waste.
- **Exclusion risk: Medium.** Much estate is GovCMS (gov-hosted, not their bill) / Acquia — AWS slice may be < A$3k floor. Qualify AWS share first.

### 8. Luminary — Agency — Melbourne, VIC — Flagged: in-house DevOps/CSP
- **Size:** "more than 85 people" (own site) — https://www.luminary.com/about
- **Cloud: Azure + AWS (verified, own hosting page).** "Microsoft Cloud Solution Partner… will set up, configure and tailor the Azure solution… manage and proactively monitor" via Hosting & DevOps team; also ASP.NET hosting advice on AWS — https://www.luminary.com/hosting
- **Signal:** none verified.
- **Recipient:** CTO — **Andy Thompson**, listed on company site: https://www.luminary.com/kontent-ai (MD Adam Griffith also listed there.)
- **Why plausible (inferred):** many client Azure estates (DXP sites, geo-replication, App Service + Azure SQL) aggregating through Luminary-managed subscriptions.
- **Exclusion risk: Medium-high.** Own Hosting & DevOps team + Azure CSP resale — may see JSM as competing with managed-hosting margin. Angle = independent verification.

### 10. Inlight — Agency — Clifton Hill, Melbourne, VIC — Flagged: thinner evidence
- **Size:** 51–100 — https://prospeo.io/c/inlight-revenue (LinkedIn 51–200 in search; treat ~50–100)
- **Cloud: AWS (verified, trade press).** Partnerships include "cloud providers such as Vercel and AWS"; MACH Alliance boutique SI — https://itbrief.com.au/story/inlight-joins-mach-alliance-to-boost-flexible-tech-in-australia (28 Nov 2025)
- **Signal:** MACH Alliance membership Nov 2025 + COMPOSE events; clients incl. Cancer Council Victoria, Powershop.
- **Recipient:** CEO / Head of Technology (role only).
- **Why plausible (inferred):** composable/MACH builds = many small services/environments per client, sprawl-prone.
- **Exclusion risk: Medium.** Vendor-neutral SI; some workloads on Vercel/client accounts, not Inlight's AWS bill.

### 11. Sitback Solutions — Agency — Sydney, NSW — Flagged: dated evidence
- **Size:** 21–50, HQ Sydney — https://prospeo.io/c/sitback-solutions-revenue
- **Cloud: AWS (verified, own case study, dated).** Subaru: "The AWS platform with load balancing and auto scaling was integral to managing high traffic" + 24/7 platform support — https://www.sitback.com.au/insights/case-study/subaru-digital-agency-services-case-study/ (2019, updated Jun 2024)
- **Signal:** none verified.
- **Recipient:** CEO / Technical Director (role only).
- **Why plausible (inferred, weaker):** long-term retainers + 24/7 support across Drupal/Umbraco/Sitecore/WordPress clients; auto-scaling baselines often over-provisioned.
- **Exclusion risk: Medium-high.** "Support & Optimisation" team may claim ground; AWS account may be client's. Verify current managed-hosting footprint.

### 19. Deepend — Agency — Surry Hills, Sydney, NSW — ⚠️ RESERVE (likely exclude)
- **Size:** 51–100 — https://prospeo.io/c/deepend
- **Cloud: Azure (verified, own site).** "Building & optimising custom Azure infrastructure… 10+ Years Azure Cloud Experience" — https://www.deepend.com.au/technologies/azure/
- **Signal:** none verified.
- **Recipient:** CTO — **Tim Fletcher**, listed on company site (Azure page above).
- **Why plausible (inferred):** enterprise Azure estates across multiple clients.
- **Exclusion risk: HIGH.** Own services include "**Azure Performance & Cost Optimisation**" — competitor-adjacent per spec exclusion. Only as partner/reseller conversation, not Sprint sale. Included solely to complete agency count of 5; recommend swap.

---

## E-commerce with own platform team (4)

### 6. Mwave — E-commerce — Strathfield South, Sydney, NSW — Flagged: parent + incumbent MSP
- **Size:** ~100 staff (digiDirect acquisition announcement, 17 Jun 2025) — https://www.digidirectgroup.com.au/the-digidirect-group-announces-acquisition-of-leading-online-technology-retailer-mwave/ ; LinkedIn 51–200 — https://www.linkedin.com/company/mwave-australia/
- **Cloud: AWS (verified, AWS case study).** CloudFront, Dynamic Image Transformation, Route 53, WAF Bot Control, Shield Advanced; 60% CDN cost reduction; exploring OpenSearch/Redshift/QuickSight — https://aws.amazon.com/solutions/case-studies/mwave-case-study ; AC3: AWS Landing Zone/Control Tower, serverless, 24/7 managed AWS — https://www.ac3.com.au/success-stories/mwave-scale-their-business-with-the-help-of-ac3&
- **Signal:** acquired Jun 2025, relocating/integrating into group HQ — duplication waste likely.
- **Recipient:** Head of Technology / CTO / Head of Platform (role only).
- **Why plausible (inferred):** image-heavy catalogue, CDN/image transform, bot/DDoS, search, analytics, managed AWS.
- **Exclusion risk: Medium-high.** Incumbents AC3 (managed AWS/DevOps) + Red Bear; parent group 400+ staff — buying authority may exceed spec size.

### 9. Vinomofo — E-commerce — Port Melbourne, VIC — Flagged: BigCommerce shift
- **Size:** LinkedIn 51–200, HQ Port Melbourne — https://www.linkedin.com/company/Vinomofo/ (OAIC Oct 2025 determination discussed ~120 then 50 employees — exact current count uncertain, lower end supported)
- **Cloud: AWS (verified).** OAIC determination: security logging across Vinomofo's **AWS environments**, AWS RDS — https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/AICmr/2025/175.html?context=1;query=vinomofo;mask_path= ; AWS 2016: scale 100 → 12,000 peak visitors — https://aws.amazon.com/blogs/aws/aws-week-in-review-february-22-2016
- **Signal:** Whiskymofo launched, 32,000+ members (PwC Sep 2025) — https://www.pwc.com.au/deals/assets/r-c-deals-digest-september-2025.pdf ; no current DevOps hiring verified.
- **Recipient:** CTO / Head of Engineering (role only).
- **Why plausible (inferred):** 500k+ members, peak events, multiple AWS environments, RDS, second platform.
- **Exclusion risk: Medium-high.** Headless replatform to **BigCommerce** (https://aircall.io/customer-stories/vinomofo/) — remaining own-AWS pool may shrink to data/integrations/legacy. Qualify split first. Ownership claim (Catch) unverified — check before any approach.

### 18. Cargo Crew — E-commerce — Bundoora, VIC — Weak
- **Size:** LinkedIn 51–200, HQ Bundoora — https://www.linkedin.com/company/cargo-crew
- **Cloud: Azure documented, ownership caveat.** commercetools story: 30 customised websites, "cloud-native infrastructure powered by Microsoft Azure", 73% transactions online — https://commercetools.com/customer-stories/cargo-crew
- **Signal:** Glow Capital 51% stake for global expansion; ships ~80–90 countries; online revenue +34% (story above). No DevOps hiring verified.
- **Recipient:** Operations Director / Head of Digital / Head of Technology (role only).
- **Why plausible (inferred, weak):** 30 B2B/D2C portals, integrations — but platform spend ≠ own Azure bill.
- **Exclusion risk: HIGH (SaaS).** commercetools is SaaS; Azure may be commercetools' cloud, not Cargo Crew's subscription. Only pursue if direct Azure estate outside commercetools is confirmed.

### 20. BikeExchange — E-commerce/marketplace — Sydney / Asheville US? — ⚠️ RESERVE (not clean)
- **Size/HQ risk:** LinkedIn 11–50, HQ Asheville NC USA (Sydney also listed) — https://www.linkedin.com/company/bikeexchange — may be below 30 floor and no longer AU-HQ.
- **Cloud: AWS historically via partner.** ASX presentation 28 Feb 2024: reliant on **AWS through Marketplacer agreements**, platform licensed from Marketplacer — https://announcements.asx.com.au/asxpdf/20240228/pdf/060xrl4n4f4mhj.pdf ; new platform commercetools (2023) — https://announcements.asx.com.au/asxpdf/20230829/pdf/05t64828ddb6w4.pdf
- **Signal:** 12.5m annualised visits, A$50m+ on-site transactions (Q4 FY25 annualised) — https://bikeexchangegroup.com.au/about-us/about-bikeexchange-group/
- **Recipient:** CTO / Head of Product & Technology (role only).
- **Why plausible (inferred, weak):** marketplace catalogue/search/images at scale.
- **Exclusion risk: HIGH.** Size, HQ, and own-cloud ownership all unclear; SaaS platform. Do not count as clean 4th e-commerce target; swap recommended.

---

## IT services / small MSPs (4)
*Common caveat: spend thesis is aggregated client Azure/AWS estates (CSP/resold, AVD, backup, post-migration), not verified own bill. All four can do some optimisation themselves — angle is independent waste-finding across client tenants / speed, not basic competence.*

### 12. Smile IT — IT services — Tingalpa, Brisbane, QLD — Flagged
- **Size:** "60+ Technology Specialists" (own site) — https://www.smileit.com.au/managed-service-provider/
- **Cloud: Azure (verified, own site).** "Proud Microsoft Azure Brisbane Partner"; Azure VMs, identity, backup — https://www.smileit.com.au/microsoft-azure-brisbane-partner/
- **Signal:** Solutions Architect role, Growth & Innovation, Tingalpa (SEEK Oct–Nov 2026) — https://au.seek.com/network-design-jobs/in-Tingalpa-QLD-4173 ; careers page https://www.smileit.com.au/careers-at-smile-it/
- **Recipient:** Founder & Director — **Peter Drummond**, or GM — **Mike Conybeare**, both named on own team page: https://www.smileit.com.au/smile-it-team/
- **Why plausible (inferred):** clients to 1,000 employees, mining/remote, managed Microsoft estates aggregating Azure consumption.
- **Exclusion risk: Medium.** Azure partner hiring architect; positioning is broad MSP/security/comms, no dedicated FinOps practice found.

### 13. Subnet — IT services — Forestville, Adelaide, SA — Flagged
- **Size:** "49 people", Adelaide HQ (own site) — https://subnet.net.au/about
- **Cloud: Azure (verified, own site).** Microsoft partner since 2001, **45+ Azure projects**, CSP licensing, Azure infrastructure/AVD/recovery — https://subnet.net.au/technology/microsoft ; https://subnet.net.au/solutions/azure-infrastructure
- **Signal:** Senior Systems Engineer ad (M365/Azure/Intune/Citrix/Entra) — https://au.findojobs.com/senior-systems-engineer-in-south-australia-ID-74558051 ; staff joining Oct 2025/Mar 2026 (about page).
- **Recipient:** Managing Director — **Brett Lodge**, named on own people page: https://subnet.net.au/about
- **Why plausible (inferred):** 45+ Azure projects, AVD for professional services, CSP book.
- **Exclusion risk: Medium-high.** Explicit Azure delivery + licence-mix reviews; most able to self-serve in this segment.

### 14. Mercury IT — IT services — Arundel, Gold Coast, QLD — Flagged
- **Size:** "approximately 50 staff" (own FAQ) — https://www.mercuryit.com.au/faqs/
- **Cloud: Azure/AWS/Google (verified, own site).** Cloud on "Azure, AWS or Google", designs client cloud solutions — https://www.mercuryit.com.au/it-services/it-solutions/cloud-computing/ ; migrations to Azure/M365 — https://www.mercuryit.com.au/it-services/it-project-management/
- **Signal:** AI website/services launch (Nov 2026 podcast) — https://www.iheart.com/podcast/1333-tech-insights-with-alisha-212212296/ (expansion, not verified vacancy)
- **Recipient:** Managing Director / GM (role only; no name verified on own site).
- **Why plausible (inferred):** multi-city SMB book (health/legal/aged-care/finance), client estates + backup/security aggregating.
- **Exclusion risk: Medium.** Cloud design/migration capability; emphasis managed IT/cyber, not FinOps.

### 15. Virtu — IT services — Alexandria, Sydney, NSW — Flagged: size evidence weak
- **Size:** LinkedIn 11–50 band, 41 employees on LinkedIn — https://www.linkedin.com/company/virtunet (20+ plausible, not independently confirmed)
- **Cloud: Azure (verified, own case study).** Museum infrastructure/data migrated to Microsoft Azure, old network decommissioned — https://virtu.net/sustainability-resilience-and-mobility-transformation-for-a-museum-in-australia/ ; managed cloud/migration/backup — https://virtu.net/managed-services/
- **Signal:** LinkedIn: expanding, working towards ASX listing, continuously hiring (profile above).
- **Recipient:** Managing Director — **Martin Kosasih**, named on own team page: https://virtu.net/meet-the-team/
- **Why plausible (inferred):** medium-large clients, cloud implementation + managed services; client Azure estates.
- **Exclusion risk: Low-medium** (cleanest non-competitor positioning: sustainable ICT/lifecycle/procurement, not FinOps) — but weakest size/cloud-volume evidence.

---

## Investigated and excluded (do not re-research)
- **SaaS too big/parent:** Tanda (~251, Thoma Bravo), AroFlo (Simpro Group 600+), InspectRealEstate/Reapit (201–500), Basiq (Cuscal). **Too small:** Annature (1–10), RosterElf (~11–14). **Not AU-HQ:** Fergus (NZ). **Wrong/no cloud evidence:** Rex (GCP), Josef (no AWS/Azure named).
- **Agencies competitor/enterprise:** Portable (sells AWS cost optimisation), Carter Digital (Infosys/WONGDOODY), Symplicit (HCL/DWS), Hardhat (retired into Thinkerbell), IE Digital (likely >100), Digital Garden (~16, Platform.sh), Klyp (no AWS/Azure evidence).
- **E-commerce too big:** Lyka (201–500, excellent AWS evidence — first reconsider if ceiling relaxed), Culture Kings, My Muscle Chef, Adore Beauty, Temple & Webster, Redbubble. **Wrong cloud:** Pet Circle (GCP). **Shopify/SaaS:** Nutrition Warehouse, Koala, Oz Hair & Beauty, Sparesbox, Mr Vitamins. **No concrete AWS/Azure evidence:** Booktopia, Vinomofo peers (Good Pair Days, Just Wines, Wine Selectors etc.), Miss Amara, Lounge Lovers, Pillow Talk, pharmacies, meal-kit firms, Dresden Vision (custom platform, no cloud named).
- **IT services competitor/too big/absorbed:** TechPath (Azure cost-saving content), Sentrian (51–200 + Azure consulting), Calibre One (~110 group), Huon IT (Kyocera), Powernet (Virtual IT Group), Correct Solutions (Orro), Milnsbridge (~17), Xenex (1–10), Maxsum/Stanfield (size unconfirmed ≥20).

## Shortfall & next step (for Mo)
- Composition met on paper (7/5/4/4 = 20), **clean-fit count is ~11**, not 20. Weakest slots: Deepend (#19, competitor), BikeExchange (#20), Cargo Crew (#18), PropertyMe (#17), foundU (#16).
- Options: (a) approve Clean tier only for batch 1 (~11) and run a second research pass to refill; (b) approve Flagged with qualification-first approach; (c) relax one constraint (e.g. e-commerce ceiling to 500 would admit Lyka; parent-owned AU units would firm up foundU/Mwave).
- **No outreach authorised by this document.**
