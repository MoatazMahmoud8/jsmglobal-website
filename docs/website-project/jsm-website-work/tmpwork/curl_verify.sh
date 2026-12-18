#!/bin/bash
B="https://jsmglobal.xyz"
V="?v=a6ddeb1"
check(){ code=$(curl -s -o /dev/null -w "%{http_code}" "$1"); echo "$code  $1"; }
echo "--- changed/branded pages"
for p in / /contact.html /cyber-security.html /bundles.html /dentready.html /digital-products.html /ndis-budget-tracker.html /review-replies-waitlist.html /ace/ /amg/ /pharmapass/ /forklift/ /bandello/ /dentready/ /get/; do check "$B$p$V"; done
echo "--- assets"
for a in /favicon.ico /favicon-16.png /favicon-32.png /favicon-48.png /apple-touch-icon.png /images/jsm-mark-primary-on-dark-512.png /images/jsm-mark-primary-on-dark.svg /images/jsm-global-logo-primary-on-dark.svg /images/apps/ace.png /images/apps/pharmapass.png /images/apps/amg.png /images/apps/forklift.png; do check "$B$a"; done
echo "--- privacy/terms spot checks (favicon only change)"
for p in /ace-privacy.html /pharmapass-privacy.html /pharmapass-terms.html /forklift-terms.html /migration-privacy.html /selectpath/terms/; do check "$B$p$V"; done
echo "--- content probes per branded page"
for p in / /contact.html /cyber-security.html /bundles.html /dentready.html /digital-products.html /ndis-budget-tracker.html /review-replies-waitlist.html; do
  html=$(curl -s "$B$p$V")
  logo=$(echo "$html" | grep -c "jsm-mark-primary-on-dark-512.png")
  slogan=$(echo "$html" | grep -c "APPS. CLOUD. SECURITY.")
  fav=$(echo "$html" | grep -c "apple-touch-icon")
  old=$(echo "$html" | grep -c 'brand-mark">JSM')
  echo "$p logo=$logo slogan=$slogan faviconlinks=$fav oldtile=$old"
done
echo "--- external store links from homepage"
curl -s "$B/$V" | grep -o 'href="https://apps.apple.com[^"]*"\|href="https://play.google.com[^"]*"' | sort -u | while read -r line; do url=$(echo "$line" | sed 's/href="//;s/"$//'); code=$(curl -s -o /dev/null -w "%{http_code}" -L "$url"); echo "$code  $url"; done
