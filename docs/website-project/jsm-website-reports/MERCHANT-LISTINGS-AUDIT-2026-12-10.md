# JSM Global — Merchant Listings Structured Data Audit

**Date:** 10 Dec 2026 · **Trigger:** Google Search Console email, 10 Dec 2026 15:13 AWST — “New Merchant listings structured data issues detected for jsmglobal.xyz” (screenshot supplied by Mo; the email body was cut off in the screenshot, so the exact issue labels below are derived from the markup itself — cross-check against Search Console → Merchant listings report before deploying fixes).
**Scope:** Every `application/ld+json` block on every page of the local mirror `~/workspace/jsm-website/qa-website/` (15 HTML files) **and** every URL in the live sitemap `https://jsmglobal.xyz/sitemap.xml` (7 URLs). No files were deployed, pushed or edited. Privacy/Terms pages were not touched (they contain no JSON-LD in any case).

---

## 1. Inventory — what markup exists

| Page | JSON-LD blocks | Contents |
|---|---|---|
| `index.html` (homepage) | 1 (`@graph`) | Organization + ItemList of **21 items: 4 SoftwareApplication + 17 Product**, 23 offers total |
| `digital-products.html` | 1 | ItemList of **17 Product**, 17 offers |
| `bundles.html` | 1 | ItemList of **2 Product**, 2 offers |
| `ndis-budget-tracker.html` | 1 | **1 Product** (standalone page), 1 offer |
| `contact.html`, `get/index.html`, all Privacy/Terms pages, `selectpath/*` | 0 | — |
| Live-only: `review-replies-waitlist.html` | 0 | No JSON-LD — not a source of this report |

**Totals: 37 Product entities with offers (17 unique products — the bundles and the NDIS tracker are duplicated across pages), plus 4 SoftwareApplications carrying 6 offers.** Every JSON-LD block on the site parses as valid JSON — there are no syntax errors. All failures are missing/invalid *fields* and wrong *values*.

## 2. Local vs live drift

- **Zero content drift on shared pages.** All 6 pages present in both the local mirror and the live sitemap (`/`, `digital-products.html`, `bundles.html`, `ndis-budget-tracker.html`, `contact.html`, `get/`) are **byte-for-byte identical** to live (verified by direct diff, 10 Dec 2026). Fixes prepared against the local mirror apply cleanly to live.
- **Drift item 1 — sitemap:** the live sitemap lists a 7th URL, `https://jsmglobal.xyz/review-replies-waitlist.html`; the local `sitemap.xml` lists only 6 and omits it.
- **Drift item 2 — missing page:** `review-replies-waitlist.html` does not exist in the local mirror at all. It carries no structured data, so it does not affect this audit, but the mirror is not a complete copy of live.
- Local repo state (for whoever deploys): `migration-privacy.html` has uncommitted local changes and `selectpath/` is untracked — unrelated to this audit, flagged so a future deploy doesn't sweep them in unreviewed.

## 3. Why Google sent this email — the mechanism

Google's **Merchant listings** experience is driven by `Product` + `Offer` markup. The moment a page carries `Product` with an `Offer`, Search Console validates it against the merchant-listing requirements — regardless of whether the seller intended to opt in. `SoftwareApplication` offers are **not** merchant listings and are **not** what triggered this report; the trigger is the 37 `Product` entities. (The apps have their own separate problems — §5.)

Google merchant-listing requirements used for this audit (Google Search Central, Product structured data / merchant listings):

- **Required on Product:** `name`, `image`, `offers`
- **Required on Offer:** `price` (> 0), `priceCurrency`
- **Required/recommended for the shipping & returns enhancements and full eligibility:** `offers.shippingDetails`, `offers.hasMerchantReturnPolicy`
- **Recommended:** Product `description`, `brand`, `gtin`/`mpn`/`sku`; Offer `availability`, `itemCondition`, `priceValidUntil`, `url`

**Headline result: 37 of 37 Products (100%) are missing the REQUIRED `image` field.** That alone generates a Search Console merchant-listings issue for every product on the site, and is almost certainly the bulk of the 10 Dec email. There is a compounding root cause: **the site contains no `<img>` tags and no `og:image` anywhere** — there are currently no hosted product images to reference, so this cannot be fixed by markup alone (see Fix F1).

## 4. Per-page, per-product issue table — Products

Severity: **P0** = factually wrong / sells something that no longer exists · **P1** = required field missing (blocks merchant eligibility, generates the GSC issue) · **P2** = merchant-listing policy fields missing (shipping/returns) · **P3** = recommended field missing.

Fields legend for the 17 unique products (the pattern is identical on every page they appear on, unless noted):

| # | Product (price AUD) | Pages it appears on | image (P1) | shippingDetails (P2) | hasMerchantReturnPolicy (P2) | priceValidUntil (P3) | itemCondition (P3) | gtin/mpn (P3) | description (P3) | Offer URL problem |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Australian Citizenship Test — Practice Workbook for Arabic Speakers (PDF) — 24.00 | index, digital-products | ✗ missing | ✗ missing | ✗ missing | ✗ missing | ✗ missing | ✗ missing (no gtin/mpn/sku) | ✓ on index; ✗ on digital-products | OK — real Gumroad product URL |
| 2 | Support at Home Tracker — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 3 | NDIS Budget Tracker — 29.00 | index, digital-products, ndis-budget-tracker | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index & NDIS page; ✗ digital | **✗✗ Offer URL is the Gumroad store root `https://jsmglobal.gumroad.com` (no product) on index/digital, but an Etsy listing (`4632788233`) on the NDIS page — same product, two different sellers/URLs, one of them not a product page at all** |
| 4 | Landlord EOFY Accountant Pack — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 5 | Dog Grooming Forms Bundle — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 6 | Trucking Bookkeeping Spreadsheet — Owner Operator — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 7 | Reseller Inventory & Profit Tracker — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 8 | PT / Online Coach Business Manager — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 9 | Sourdough / Micro-Bakery Production & Order System — 39.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 10 | Airbnb & Vrbo Profit Tracker — Multi-Property — 24.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 11 | Cleaning Business Quote & Job Profit System — 24.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 12 | Market Stallholder Profit System — 24.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 13 | AU Electricity Plan Re-Player — TOU — 29.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | OK |
| 14 | Candle & Soap Maker Pricing Bundle — 19.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | **✗ Offer URL = Gumroad store root, not a product page** |
| 15 | Medicare Safety Net Tracker Australia — 14.00 | index, digital-products | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ index; ✗ digital | **✗ Offer URL = Gumroad store root** |
| 16 | Small Business Operations Bundle — 4 Spreadsheet Systems — 59.00 | index, digital-products, bundles | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ all pages | **✗ Gumroad root on index/digital, but Etsy listing `4632784605` on bundles page — conflicting offer URLs for the same product** |
| 17 | Aussie Tax & Money Admin Bundle — 4 Spreadsheets — 69.00 | index, digital-products, bundles | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ all pages | **✗ Gumroad root on index/digital, but Etsy listing `4632786039` on bundles page — conflicting** |

Aggregate field failures across all 37 Product instances:

| Field | Status | Count | Severity |
|---|---|---|---|
| `image` | **Missing on every Product — REQUIRED for merchant listings** | 37/37 | **P1** |
| `offers.shippingDetails` | Missing on every Offer | 37/37 | P2 |
| `offers.hasMerchantReturnPolicy` | Missing on every Offer | 37/37 | P2 |
| `offers.priceValidUntil` | Missing on every Offer | 37/37 | P3 |
| `offers.itemCondition` | Missing on every Offer | 37/37 | P3 |
| `gtin` / `mpn` / `sku` | Missing on every Product (digital downloads have no GTIN — do **not** invent one; use `sku` = store slug instead) | 37/37 | P3 |
| `description` | Missing on all 17 Products on `digital-products.html` (present on index/bundles/NDIS pages) | 17/37 | P3 |
| `brand` | Present on all (Organization “JSM Global”) | 0 missing | ✓ |
| `offers.price` / `priceCurrency` / `availability` | Present on all; all prices > 0, all `AUD`, all `InStock` | 0 missing | ✓ (values verified against visible page prices — §6) |
| Offer URL = store root, not a product | 5 products × 2 pages (index + digital-products) = 10 offers; the visible “Buy on Gumroad” buttons for the same 5 products also link to the store root, so this is a site-wide linking gap, not just markup | 10 offers | P2 |

## 5. SoftwareApplication issues (homepage only — NOT merchant listings, separate cleanup)

These do **not** feed the Merchant listings report, but they are wrong data Google also ingests, and two are P0:

| App | Issue | Severity |
|---|---|---|
| **MigrateAU** | **Offer of A$199.99 present in JSON-LD. This is the AMG/MigrateAU “Lifetime” price that Mo had REMOVED from Google Play, Apple and RevenueCat (confirmed removed in the 8 Dec audit). The website markup still advertises it for sale.** | **P0** |
| MigrateAU | The visible homepage section says **“In development”** and shows **no prices at all**, yet the JSON-LD lists 3 purchasable offers (12.99, 79.99, 199.99) all marked `InStock`, all pointing to the anchor `https://jsmglobal.xyz/#migrate` — markup contradicts the visible page and points at no purchasable product. | **P0** |
| **PharmaPass AU** | **Both offers (19.99, 44.99) marked `availability: PreOrder`. PharmaPass is LIVE on Google Play (since 7 Dec 2026) — PreOrder is stale/wrong. (The visible page copy “Launching soon” is equally stale, but copy changes are outside this audit's fix snippets except where noted.)** | **P0** |
| PharmaPass AU | The two offers are indistinguishable — nothing says 19.99 = monthly subscription and 44.99 = 3-month Exam Pass (the visible copy states this; the markup doesn't). Both point to the anchor `https://jsmglobal.xyz/#apps` instead of a store listing. | P1 (data quality) |
| ACE — Aus Citizenship | Offer (9.99) points to the real Play Store listing ✓. Missing recommended SoftwareApplication fields `applicationCategory`, `operatingSystem`. | P3 |
| Forklift Licence Test Prep AU | SoftwareApplication with **no offers** — consistent with visible “Coming soon”, not an error; missing `applicationCategory`/`operatingSystem`. | P3 |
| All apps | No `priceValidUntil` on any app offer; subscription offers carry no name/description distinguishing billing period. | P3 |

## 6. Price accuracy check (markup vs visible page vs known store truth)

- **Digital products:** all 17 JSON-LD prices match the visible prices on `digital-products.html` exactly (24/29/29/29/29/29/29/29/39/24/24/24/29/19/14/59/69 AUD). The A$96 / A$101 figures on the page are “bought separately” strikethroughs, correctly not in markup. ✓ No stale prices found in Product markup.
- **Bundles page:** visible prices (59, 69) match its JSON-LD. ✓ (Offer-URL conflict with the other pages remains — §4.)
- **NDIS page:** visible A$29 matches JSON-LD A$29. ✓
- **Homepage apps:** ACE 9.99 matches visible “A$9.99 — one purchase, both stores” ✓. PharmaPass 19.99/44.99 match visible “A$19.99/month · A$44.99 for 3 months” ✓ on price, ✗ on availability (PreOrder vs live). MigrateAU prices appear **nowhere** in visible copy — markup-only prices, including the removed Lifetime (P0).
- **Duplicate offers:** no product is offered twice on the same page, but the same 17 products are fully duplicated across index + digital-products, the 2 bundles are triplicated (index + digital + bundles), and the NDIS tracker is triplicated (index + digital + its own page) — with **conflicting offer URLs** for the duplicated bundles/NDIS (§4). Google will treat these as separate merchant-listing candidates with inconsistent destinations.

## 7. Structural / eligibility problem (read before “just adding the fields”)

Merchant listings are for pages **where the shopper can buy the product from the merchant on that page**. On jsmglobal.xyz the actual checkout lives on Gumroad/Etsy/app stores; the JSM pages are catalogue pages linking out. Completing every field (Fix set A) makes the markup valid and silences the errors, and product *snippets* can still show, but Google may still decline full merchant-listing treatment for link-out catalogue pages inside ItemLists. Two honest options:

- **Option A (recommended, prepared below):** complete the markup truthfully on all pages — real hosted images, digital-delivery shipping details (A$0, instant), the real return policy, `priceValidUntil`, SKUs — and give each product **one canonical offer URL** everywhere. Valid, snippet-eligible, errors cleared.
- **Option B:** if JSM does not want merchant-listing treatment for link-out products at all, strip `offers` from the ItemList Products and keep Product data as pure catalogue markup — the Merchant listings report then has nothing to validate. This throws away price display in search; not recommended given Mo's discovery/sales push.

## 8. Exact fixes

- **F1 (P1, blocks everything else):** Create and host one product image per product (≥1200px wide recommended; Google minimum ~50,000 px total, crawlable, no login). The corrected snippets reference `https://jsmglobal.xyz/images/products/<slug>.jpg` — **create the images at exactly those paths, or replace the URLs; do not deploy a snippet whose image URLs 404.**
- **F2 (P0):** Delete the MigrateAU A$199.99 offer everywhere. In the corrected homepage snippet, MigrateAU's offers are removed entirely (page says “In development”, no visible price). If/when AMG Premium is sold from the page, re-add only 12.99/mo and 79.99/yr with live store URLs — never 199.99.
- **F3 (P0):** PharmaPass: change both offers `PreOrder` → `InStock`, label them (“Monthly subscription”, “Exam Pass (3 months)”), and replace the `#apps` anchor URL with the real store listing URL (marked TODO in the snippet — the Play listing URL was not verifiable from the website files; do not guess it).
- **F4 (P2):** Add the same `shippingDetails` (digital delivery: A$0 rate, AU destination, 0-day handling/transit) and `hasMerchantReturnPolicy` to every Product offer — included in the snippets. ⚠️ **The return-policy block in the snippets assumes a 30-day return window with free return — Mo/JSM must confirm this matches the actual Gumroad/Etsy refund practice before deploying; if downloads are in fact non-refundable, use `MerchantReturnNotPermitted` instead. Do not publish a return policy the stores don't honour.**
- **F5 (P2):** Fix the 5 root-URL offers (NDIS Budget Tracker, Candle & Soap Maker Pricing Bundle, Medicare Safety Net Tracker, both bundles): get their real Gumroad product URLs (the visible Buy buttons have the same defect — fix both) and use **one** canonical URL per product on every page. For the bundles and NDIS tracker, pick Gumroad *or* Etsy as the markup URL and use it consistently on index, digital-products, bundles and the NDIS page (the other store can stay as a visible button, just not as a competing `offers.url`). Snippets mark these five as `TODO_REPLACE_WITH_REAL_PRODUCT_URL`.
- **F6 (P3):** Add `priceValidUntil` (snippets use 2027-06-30 — diarise a review before then; a past date suppresses display), `itemCondition: NewCondition`, `sku` (= Gumroad slug where known), and the missing `description`s on digital-products.html (text reused verbatim from the visible cards / homepage).
- **F7 (P3):** Add `applicationCategory` + `operatingSystem` to the four SoftwareApplications.
- **F8 (housekeeping):** Add `review-replies-waitlist.html` to the local sitemap/mirror so local == live again; after deploying fixes, use Search Console → Merchant listings → “Validate fix”.

---

## 9. Corrected JSON-LD — homepage (`index.html`)

Replace the entire existing `<script type="application/ld+json">…</script>` block with this. Changes vs current: MigrateAU 199.99 offer **deleted** (all MigrateAU offers removed — see F2), PharmaPass `PreOrder` → `InStock` with labelled offers, every Product gains `image`, `description`, `sku`, `priceValidUntil`, `itemCondition`, `shippingDetails`, `hasMerchantReturnPolicy`; apps gain `applicationCategory`/`operatingSystem`. **Before deploying:** create the images (F1), confirm the return policy (F4), and replace every `TODO_…` value (F3/F5). Note: MigrateAU carries **no offers** in this snippet (F2) — re-add offers (12.99/mo and 79.99/yr only, never the removed 199.99 Lifetime) only when the page itself displays those prices and links to a live store listing.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://jsmglobal.xyz/#org",
      "name": "JSM Global",
      "legalName": "JSM Global Pty Ltd",
      "url": "https://jsmglobal.xyz/",
      "email": "support@jsmglobal.xyz",
      "identifier": {
        "@type": "PropertyValue",
        "propertyID": "ABN",
        "value": "42 692 719 789"
      },
      "address": {
        "@type": "PostalAddress",
        "addressRegion": "QLD",
        "addressCountry": "AU"
      },
      "sameAs": [
        "https://jsmglobal.gumroad.com",
        "https://www.etsy.com/au/shop/ZzAustralia"
      ]
    },
    {
      "@type": "ItemList",
      "name": "JSM Global products",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "SoftwareApplication",
            "name": "ACE — Aus Citizenship",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Android, iOS",
            "description": "Australian Citizenship Test prep app: 496 practice questions and 25 full mock exams built around the official Our Common Bond booklet.",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": [
              {
                "@type": "Offer",
                "price": "9.99",
                "priceCurrency": "AUD",
                "availability": "https://schema.org/InStock",
                "url": "https://play.google.com/store/apps/details?id=xyz.jsmglobal.ace"
              }
            ]
          }
        },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "SoftwareApplication",
            "name": "PharmaPass AU",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Android, iOS",
            "description": "OPRA exam preparation app for overseas pharmacists: 422 clinically audited practice questions, timed mock exams and calculation trainers.",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": [
              {
                "@type": "Offer",
                "name": "Monthly subscription",
                "price": "19.99",
                "priceCurrency": "AUD",
                "availability": "https://schema.org/InStock",
                "url": "TODO_REPLACE_WITH_PHARMAPASS_STORE_LISTING_URL"
              },
              {
                "@type": "Offer",
                "name": "Exam Pass (3 months)",
                "price": "44.99",
                "priceCurrency": "AUD",
                "availability": "https://schema.org/InStock",
                "url": "TODO_REPLACE_WITH_PHARMAPASS_STORE_LISTING_URL"
              }
            ]
          }
        },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "SoftwareApplication",
            "name": "MigrateAU",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Android, iOS",
            "description": "Australia Migration Guide: SkillSelect points calculator (189 / 190 / 491), state nomination tracking and change alerts.",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 4,
          "item": {
            "@type": "SoftwareApplication",
            "name": "Forklift Licence Test Prep AU",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Android, iOS",
            "description": "Practice for the TLILIC0003 forklift licence assessment: safety-first question practice, critical-question drills and timed mock exams.",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 5,
          "item": {
            "@type": "Product",
            "name": "Australian Citizenship Test — Practice Workbook for Arabic Speakers (PDF)",
            "description": "496 practice questions with explanations in English and Arabic, in the format of the real test — the PDF companion to the ACE app.",
            "image": "https://jsmglobal.xyz/images/products/ace-citizenship-arabic.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/ace-citizenship-arabic",
              "price": "24.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "ace-citizenship-arabic"
          }
        },
        {
          "@type": "ListItem",
          "position": 6,
          "item": {
            "@type": "Product",
            "name": "Support at Home Tracker",
            "description": "Track Support at Home funding across all 8 classifications — quarterly budgets, care-management deduction, contributions and carry-over in one workbook.",
            "image": "https://jsmglobal.xyz/images/products/nnoruo.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/nnoruo",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "nnoruo"
          }
        },
        {
          "@type": "ListItem",
          "position": 7,
          "item": {
            "@type": "Product",
            "name": "NDIS Budget Tracker",
            "description": "Plan funding, invoice log and burn-rate dashboard for self-managed and plan-managed NDIS participants — all 20 support categories built in.",
            "image": "https://jsmglobal.xyz/images/products/ndis-budget-tracker.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 8,
          "item": {
            "@type": "Product",
            "name": "Landlord EOFY Accountant Pack",
            "description": "Hand your accountant a clean EOFY summary, not a shoebox — ATO rental-schedule categories, joint-owner split, CGT cost-base register and depreciation summary.",
            "image": "https://jsmglobal.xyz/images/products/btzvl.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/btzvl",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "btzvl"
          }
        },
        {
          "@type": "ListItem",
          "position": 9,
          "item": {
            "@type": "Product",
            "name": "Dog Grooming Forms Bundle",
            "description": "10 ready-to-use, fillable PDF forms written for dog grooming businesses — intake, consent, matted coat release, report card and more, in A4 and US Letter.",
            "image": "https://jsmglobal.xyz/images/products/qyxwcp.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/qyxwcp",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "qyxwcp"
          }
        },
        {
          "@type": "ListItem",
          "position": 10,
          "item": {
            "@type": "Product",
            "name": "Trucking Bookkeeping Spreadsheet — Owner Operator",
            "description": "Know your cost per mile before you say yes to the load — load log, expense log, cost-per-mile dashboard and IFTA summary for single-truck owner operators.",
            "image": "https://jsmglobal.xyz/images/products/pirdfz.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/pirdfz",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "pirdfz"
          }
        },
        {
          "@type": "ListItem",
          "position": 11,
          "item": {
            "@type": "Product",
            "name": "Reseller Inventory & Profit Tracker",
            "description": "Log each item once; when it sells, the platform fee (eBay, Poshmark, Mercari, Etsy, Depop) is worked out automatically and your true net profit shows.",
            "image": "https://jsmglobal.xyz/images/products/wotiy.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/wotiy",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "wotiy"
          }
        },
        {
          "@type": "ListItem",
          "position": 12,
          "item": {
            "@type": "Product",
            "name": "PT / Online Coach Business Manager",
            "description": "Clients, session packs and income in one spreadsheet — with automatic warnings before a client's pack expires or runs dry.",
            "image": "https://jsmglobal.xyz/images/products/cliwon.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/cliwon",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "cliwon"
          }
        },
        {
          "@type": "ListItem",
          "position": 13,
          "item": {
            "@type": "Product",
            "name": "Sourdough / Micro-Bakery Production & Order System",
            "description": "Take the order, plan the bake, weigh the dough, know your profit — order log, bake-day planner with baker's percentages, and cost per loaf.",
            "image": "https://jsmglobal.xyz/images/products/xtqnoj.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/xtqnoj",
              "price": "39.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "xtqnoj"
          }
        },
        {
          "@type": "ListItem",
          "position": 14,
          "item": {
            "@type": "Product",
            "name": "Airbnb & Vrbo Profit Tracker — Multi-Property",
            "description": "Know exactly what each property really earns after platform fees and cleaning costs — booking log, per-property P&L and occupancy dashboard.",
            "image": "https://jsmglobal.xyz/images/products/wqmacm.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/wqmacm",
              "price": "24.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "wqmacm"
          }
        },
        {
          "@type": "ListItem",
          "position": 15,
          "item": {
            "@type": "Product",
            "name": "Cleaning Business Quote & Job Profit System",
            "description": "Quote any residential cleaning job in under a minute, then log the real figures and see your actual profit — and profit-per-hour — on every job.",
            "image": "https://jsmglobal.xyz/images/products/vivqrg.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/vivqrg",
              "price": "24.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "vivqrg"
          }
        },
        {
          "@type": "ListItem",
          "position": 16,
          "item": {
            "@type": "Product",
            "name": "Market Stallholder Profit System",
            "description": "Log each market day once and see your real profit — per market, per month, and per hour — with stall fees, stock log and a best/worst market dashboard.",
            "image": "https://jsmglobal.xyz/images/products/bvrude.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/bvrude",
              "price": "24.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "bvrude"
          }
        },
        {
          "@type": "ListItem",
          "position": 17,
          "item": {
            "@type": "Product",
            "name": "AU Electricity Plan Re-Player — TOU",
            "description": "Replay your actual peak/shoulder/off-peak usage and solar exports against up to 3 plans and see the real cheapest plan for your household.",
            "image": "https://jsmglobal.xyz/images/products/pemgqm.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "https://jsmglobal.gumroad.com/l/pemgqm",
              "price": "29.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            },
            "sku": "pemgqm"
          }
        },
        {
          "@type": "ListItem",
          "position": 18,
          "item": {
            "@type": "Product",
            "name": "Candle & Soap Maker Pricing Bundle",
            "description": "Enter what you actually pay for wax, oils, fragrance, jars and packaging — get true costs per candle and per bar, and prices that leave a profit after fees.",
            "image": "https://jsmglobal.xyz/images/products/candle-soap-maker-pricing-bundle.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
              "price": "19.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 19,
          "item": {
            "@type": "Product",
            "name": "Medicare Safety Net Tracker Australia",
            "description": "A running total of your family's out-of-pocket medical costs, showing how close you are to each Medicare Safety Net threshold.",
            "image": "https://jsmglobal.xyz/images/products/medicare-safety-net-tracker.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
              "price": "14.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 20,
          "item": {
            "@type": "Product",
            "name": "Small Business Operations Bundle — 4 Spreadsheet Systems",
            "description": "Cleaning, Market Stallholder, Candle & Soap Pricing and Reseller Tracker in one download. Bought separately: A$96.",
            "image": "https://jsmglobal.xyz/images/products/small-business-operations-bundle.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
              "price": "59.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            }
          }
        },
        {
          "@type": "ListItem",
          "position": 21,
          "item": {
            "@type": "Product",
            "name": "Aussie Tax & Money Admin Bundle — 4 Spreadsheets",
            "description": "Landlord EOFY, Trucking Bookkeeping, Electricity Plan Re-Player and Medicare Safety Net Tracker in one download. Bought separately: A$101.",
            "image": "https://jsmglobal.xyz/images/products/aussie-tax-money-admin-bundle.jpg",
            "brand": {
              "@id": "https://jsmglobal.xyz/#org"
            },
            "offers": {
              "@type": "Offer",
              "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
              "price": "69.00",
              "priceCurrency": "AUD",
              "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition",
              "priceValidUntil": "2027-06-30",
              "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "AUD"
                },
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "AU"
                },
                "deliveryTime": {
                  "@type": "ShippingDeliveryTime",
                  "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  },
                  "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                  }
                }
              },
              "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "AU",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn"
              }
            }
          }
        }
      ]
    }
  ]
}
</script>
```

## 10. Corrected JSON-LD — `digital-products.html`

Replace the entire existing block with this (same fixes as §9, plus the 17 missing `description`s restored from the page's own visible copy):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "JSM Global Digital Products",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "item": {
        "@type": "Product",
        "name": "Australian Citizenship Test — Practice Workbook for Arabic Speakers (PDF)",
        "description": "496 practice questions with explanations in English and Arabic, in the format of the real test — the PDF companion to the ACE app.",
        "image": "https://jsmglobal.xyz/images/products/ace-citizenship-arabic.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/ace-citizenship-arabic",
          "price": "24.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "ace-citizenship-arabic"
      }
    },
    {
      "@type": "ListItem",
      "position": 2,
      "item": {
        "@type": "Product",
        "name": "Support at Home Tracker",
        "description": "Track Support at Home funding across all 8 classifications — quarterly budgets, care-management deduction, contributions and carry-over in one workbook.",
        "image": "https://jsmglobal.xyz/images/products/nnoruo.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/nnoruo",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "nnoruo"
      }
    },
    {
      "@type": "ListItem",
      "position": 3,
      "item": {
        "@type": "Product",
        "name": "NDIS Budget Tracker",
        "description": "Plan funding, invoice log and burn-rate dashboard for self-managed and plan-managed NDIS participants — all 20 support categories built in.",
        "image": "https://jsmglobal.xyz/images/products/ndis-budget-tracker.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        }
      }
    },
    {
      "@type": "ListItem",
      "position": 4,
      "item": {
        "@type": "Product",
        "name": "Landlord EOFY Accountant Pack",
        "description": "Hand your accountant a clean EOFY summary, not a shoebox — ATO rental-schedule categories, joint-owner split, CGT cost-base register and depreciation summary.",
        "image": "https://jsmglobal.xyz/images/products/btzvl.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/btzvl",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "btzvl"
      }
    },
    {
      "@type": "ListItem",
      "position": 5,
      "item": {
        "@type": "Product",
        "name": "Dog Grooming Forms Bundle",
        "description": "10 ready-to-use, fillable PDF forms written for dog grooming businesses — intake, consent, matted coat release, report card and more, in A4 and US Letter.",
        "image": "https://jsmglobal.xyz/images/products/qyxwcp.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/qyxwcp",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "qyxwcp"
      }
    },
    {
      "@type": "ListItem",
      "position": 6,
      "item": {
        "@type": "Product",
        "name": "Trucking Bookkeeping Spreadsheet — Owner Operator",
        "description": "Know your cost per mile before you say yes to the load — load log, expense log, cost-per-mile dashboard and IFTA summary for single-truck owner operators.",
        "image": "https://jsmglobal.xyz/images/products/pirdfz.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/pirdfz",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "pirdfz"
      }
    },
    {
      "@type": "ListItem",
      "position": 7,
      "item": {
        "@type": "Product",
        "name": "Reseller Inventory & Profit Tracker",
        "description": "Log each item once; when it sells, the platform fee (eBay, Poshmark, Mercari, Etsy, Depop) is worked out automatically and your true net profit shows.",
        "image": "https://jsmglobal.xyz/images/products/wotiy.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/wotiy",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "wotiy"
      }
    },
    {
      "@type": "ListItem",
      "position": 8,
      "item": {
        "@type": "Product",
        "name": "PT / Online Coach Business Manager",
        "description": "Clients, session packs and income in one spreadsheet — with automatic warnings before a client's pack expires or runs dry.",
        "image": "https://jsmglobal.xyz/images/products/cliwon.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/cliwon",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "cliwon"
      }
    },
    {
      "@type": "ListItem",
      "position": 9,
      "item": {
        "@type": "Product",
        "name": "Sourdough / Micro-Bakery Production & Order System",
        "description": "Take the order, plan the bake, weigh the dough, know your profit — order log, bake-day planner with baker's percentages, and cost per loaf.",
        "image": "https://jsmglobal.xyz/images/products/xtqnoj.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/xtqnoj",
          "price": "39.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "xtqnoj"
      }
    },
    {
      "@type": "ListItem",
      "position": 10,
      "item": {
        "@type": "Product",
        "name": "Airbnb & Vrbo Profit Tracker — Multi-Property",
        "description": "Know exactly what each property really earns after platform fees and cleaning costs — booking log, per-property P&L and occupancy dashboard.",
        "image": "https://jsmglobal.xyz/images/products/wqmacm.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/wqmacm",
          "price": "24.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "wqmacm"
      }
    },
    {
      "@type": "ListItem",
      "position": 11,
      "item": {
        "@type": "Product",
        "name": "Cleaning Business Quote & Job Profit System",
        "description": "Quote any residential cleaning job in under a minute, then log the real figures and see your actual profit — and profit-per-hour — on every job.",
        "image": "https://jsmglobal.xyz/images/products/vivqrg.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/vivqrg",
          "price": "24.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "vivqrg"
      }
    },
    {
      "@type": "ListItem",
      "position": 12,
      "item": {
        "@type": "Product",
        "name": "Market Stallholder Profit System",
        "description": "Log each market day once and see your real profit — per market, per month, and per hour — with stall fees, stock log and a best/worst market dashboard.",
        "image": "https://jsmglobal.xyz/images/products/bvrude.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/bvrude",
          "price": "24.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "bvrude"
      }
    },
    {
      "@type": "ListItem",
      "position": 13,
      "item": {
        "@type": "Product",
        "name": "AU Electricity Plan Re-Player — TOU",
        "description": "Replay your actual peak/shoulder/off-peak usage and solar exports against up to 3 plans and see the real cheapest plan for your household.",
        "image": "https://jsmglobal.xyz/images/products/pemgqm.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://jsmglobal.gumroad.com/l/pemgqm",
          "price": "29.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        },
        "sku": "pemgqm"
      }
    },
    {
      "@type": "ListItem",
      "position": 14,
      "item": {
        "@type": "Product",
        "name": "Candle & Soap Maker Pricing Bundle",
        "description": "Enter what you actually pay for wax, oils, fragrance, jars and packaging — get true costs per candle and per bar, and prices that leave a profit after fees.",
        "image": "https://jsmglobal.xyz/images/products/candle-soap-maker-pricing-bundle.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
          "price": "19.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        }
      }
    },
    {
      "@type": "ListItem",
      "position": 15,
      "item": {
        "@type": "Product",
        "name": "Medicare Safety Net Tracker Australia",
        "description": "A running total of your family's out-of-pocket medical costs, showing how close you are to each Medicare Safety Net threshold.",
        "image": "https://jsmglobal.xyz/images/products/medicare-safety-net-tracker.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
          "price": "14.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        }
      }
    },
    {
      "@type": "ListItem",
      "position": 16,
      "item": {
        "@type": "Product",
        "name": "Small Business Operations Bundle — 4 Spreadsheet Systems",
        "description": "Cleaning, Market Stallholder, Candle & Soap Pricing and Reseller Tracker in one download. Bought separately: A$96.",
        "image": "https://jsmglobal.xyz/images/products/small-business-operations-bundle.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
          "price": "59.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        }
      }
    },
    {
      "@type": "ListItem",
      "position": 17,
      "item": {
        "@type": "Product",
        "name": "Aussie Tax & Money Admin Bundle — 4 Spreadsheets",
        "description": "Landlord EOFY, Trucking Bookkeeping, Electricity Plan Re-Player and Medicare Safety Net Tracker in one download. Bought separately: A$101.",
        "image": "https://jsmglobal.xyz/images/products/aussie-tax-money-admin-bundle.jpg",
        "brand": {
          "@type": "Organization",
          "name": "JSM Global"
        },
        "offers": {
          "@type": "Offer",
          "url": "TODO_REPLACE_WITH_REAL_PRODUCT_URL",
          "price": "69.00",
          "priceCurrency": "AUD",
          "availability": "https://schema.org/InStock",
          "itemCondition": "https://schema.org/NewCondition",
          "priceValidUntil": "2027-06-30",
          "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
              "@type": "MonetaryAmount",
              "value": "0",
              "currency": "AUD"
            },
            "shippingDestination": {
              "@type": "DefinedRegion",
              "addressCountry": "AU"
            },
            "deliveryTime": {
              "@type": "ShippingDeliveryTime",
              "handlingTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              },
              "transitTime": {
                "@type": "QuantitativeValue",
                "minValue": 0,
                "maxValue": 0,
                "unitCode": "DAY"
              }
            }
          },
          "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "AU",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 30,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn"
          }
        }
      }
    }
  ]
}
</script>
```

**For `bundles.html` and `ndis-budget-tracker.html`** (snippets not reproduced in full — they are single-product subsets of §10): apply the identical Offer template from §10 to their existing Products, keep their existing `description`s, add `image` (`…/images/products/small-business-operations-bundle.jpg`, `…/images/products/aussie-tax-money-admin-bundle.jpg`, `…/images/products/ndis-budget-tracker.jpg`), and set `offers.url` to the same canonical URL chosen in F5.

---

## 11. What was NOT verified

- The exact issue labels in the Search Console email (body not visible in Mo's screenshot) — read them in Search Console → Merchant listings before/after fixing.
- Live Gumroad/Etsy listing prices and availability at the destination URLs (prices on the JSM pages match JSM's own visible copy; store-side prices were not re-checked in this audit).
- PharmaPass's store listing URL (needed for F3) — not present in the website files.
- Nothing was deployed, pushed or edited. This report and the snippets are the deliverable.
