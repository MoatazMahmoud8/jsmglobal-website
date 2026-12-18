# JSM Global — Merchant Listings Fix: Release Note

**Date:** 10 Dec 2026 · **Approved by Mo:** "جهز الإصلاح وانشره بسياسة استرجاع 30 يوم" (prepare and publish, 30-day return policy)
**Source audit:** `MERCHANT-LISTINGS-AUDIT-2026-12-10.md` (fixes F1–F8)
**Repo:** MoatazMahmoud8/jsmglobal-website (GitHub Pages), branch `main`
**Main head before:** bf4c59469e56ec28ef959bdd270a4db33fb0c353 · **Main head after:** e314cf6aed5161c984b29ddb052a48d81dabb385

## What was published (22 files, via GitHub Contents API)

| File | API result | Commit |
|---|---|---|
| sitemap.xml | 200 (updated) | 31848137b635659adb9bb6b8b3f688594e3cd4c8 |
| index.html | 200 (updated) | 08a4278f24c9424c2daa7d8be643b55897cbf6c0 |
| digital-products.html | 200 (updated) | 64ad289796705bdaa2a3b9a5986139bbed7edda3 |
| bundles.html | 200 (updated) | eab653b0844e3bc42fe3a7cc611b7709df3bfef0 |
| ndis-budget-tracker.html | 200 (updated) | f41a9820690a539aceb14b0aedabdc2c4dafd98a |
| images/products/*.jpg ×17 | 201 (created) | per-file commits, final e314cf6aed5161c984b29ddb052a48d81dabb385 |

Images: 1200×630 branded cards (navy/teal site palette, product name + price), generated with PIL, slugs: ace-citizenship-arabic, nnoruo, ndis-budget-tracker, btzvl, qyxwcp, pirdfz, wotiy, cliwon, xtqnoj, wqmacm, vivqrg, bvrude, pemgqm, candle-soap-maker-pricing-bundle, medicare-safety-net-tracker, small-business-operations-bundle, aussie-tax-money-admin-bundle.

## Fixes applied

- **F1 images:** every Product on all 4 pages now carries `image` pointing at a hosted card above.
- **F2 MigrateAU:** ALL offers deleted (including the removed A$199.99 Lifetime). `199.99` appears nowhere in any published file.
- **F3 PharmaPass:** `PreOrder` → `InStock`; offers labelled "Monthly subscription" (19.99) and "Exam Pass (3 months)" (44.99); URL = real Play listing **https://play.google.com/store/apps/details?id=com.jsmglobal.pharmapassau** (package verified from memory records — live JSMglobal-account app, published 7 Dec 2026 — and the URL returned HTTP 200 before use).
- **F4 shipping/returns:** every Product offer gained digital-delivery `shippingDetails` (A$0, AU, 0-day handling/transit) and `hasMerchantReturnPolicy` with **merchantReturnDays: 30** (Mo-confirmed), free returns by mail.
- **F5 canonical URLs:** the 5 products whose offers pointed at the Gumroad store root were checked against the live Gumroad profile (https://jsmglobal.gumroad.com) — none of the 5 is listed there, so each product's existing Etsy listing (already its "Buy on Etsy" button) became the single canonical `offers.url` on every page:
  - NDIS Budget Tracker → https://www.etsy.com/au/listing/4632788233
  - Candle & Soap Maker Pricing Bundle → https://www.etsy.com/au/listing/4630522584
  - Medicare Safety Net Tracker Australia → https://www.etsy.com/au/listing/4630518609
  - Small Business Operations Bundle → https://www.etsy.com/au/listing/4632784605
  - Aussie Tax & Money Admin Bundle → https://www.etsy.com/au/listing/4632786039
  The broken visible "Buy on Gumroad" buttons for these 5 (which linked to the store root) now link to the same canonical URL and are labelled "Buy on Etsy". No visible prices changed.
- **F6:** `priceValidUntil: 2027-06-30`, `itemCondition: NewCondition`, `sku` (= image/store slug) and the missing `description`s added on digital-products.html (text reused from the homepage markup).
- **Brand fix (Search Console "Invalid object type for field brand"):** every Product's brand is now an explicit `{"@type":"Brand","name":"JSM Global"}` object (was a bare `{"@id": ".../#org"}` reference); apps carry an explicit Organization brand object.
- **F7:** `applicationCategory` + `operatingSystem` added to all 4 SoftwareApplications.
- **F8 sitemap:** `review-replies-waitlist.html` added; lastmod set to 2026-12-10 on the 4 changed pages.
- Privacy/Terms pages untouched. No ratings/reviews invented.

## Test gate (run before publishing, on the local mirror)

- All JSON-LD blocks parse as JSON; 37 Product instances checked: image present, shippingDetails present, return policy = 30 days, brand explicit object, offer URL product-level (no store root), description + sku present. **ALL PASSED.**
- No `TODO`, no `199.99`, no `PreOrder`, no root-Gumroad buttons in any edited file.
- Local HTTP serve: all 4 pages + sitemap 200; all 17 image URLs 200; all JPEGs valid, 1200×630 (>50,000 px); one card eyeballed (branded, legible, correct price).

## Live verification (after Pages rebuild, ~60 s)

- Live-fetched copies of all 4 pages re-ran the same assertion suite: **37 Products, ALL PASSED**; live index contains the PharmaPass Play URL ×2 and both offer labels, and zero occurrences of `199.99`/`PreOrder`.
- All 17 live image URLs returned **HTTP 200**.
- Live sitemap contains `review-replies-waitlist.html` and the 2026-12-10 lastmods.

## Unresolved / follow-ups

- **Search Console "Validate fix"** was not clicked (requires Search Console UI access) — Google will also re-detect on recrawl; clicking Validate Fix in the Merchant listings report would speed it up.
- The sitemap's long-standing "Couldn't fetch" status in Search Console is a console-side issue from before this fix (sitemap itself serves 200 and is now updated); monitor on next Search Console check.
- `priceValidUntil` is 2027-06-30 — diarise a review before that date.
- Etsy returns HTTP 403 to automated fetches (bot protection), so the 5 Etsy canonical URLs were verified from the site's own existing Buy buttons / known listing IDs rather than by fetching them; they are the same URLs the site already sold through.
