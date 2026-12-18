import asyncio, json, os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright

EXE = os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
BASE = "http://127.0.0.1:8899"
PAGES = ["index.html", "contact.html", "cyber-security.html", "bundles.html",
         "digital-products.html", "ndis-budget-tracker.html", "dentready.html",
         "review-replies-waitlist.html"]
WIDTHS = [360, 390, 412, 430]

SCAN_JS = """() => {
  const cw = document.documentElement.clientWidth;
  const offenders = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > cw + 0.5) {
      offenders.push({tag: el.tagName, cls: el.className && el.className.baseVal !== undefined ? '' : String(el.className).slice(0,40), right: Math.round(r.right), w: Math.round(r.width)});
    }
  });
  const cta = document.querySelector('.nav-cta');
  const brand = document.querySelector('.brand');
  const box = el => el ? (() => { const r = el.getBoundingClientRect(); return {left: Math.round(r.left), right: Math.round(r.right), text: el.innerText.trim().slice(0,30), href: el.getAttribute('href')}; })() : null;
  return {clientWidth: cw, scrollWidth: document.documentElement.scrollWidth,
          offenders: offenders.slice(0, 8), offenderCount: offenders.length,
          cta: box(cta), brand: box(brand)};
}"""

async def main():
    results = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--no-proxy-server"],
                                     env={**os.environ, "no_proxy": "*"})
        for w in WIDTHS:
            ctx = await b.new_context(viewport={"width": w, "height": 844}, is_mobile=True, has_touch=True)
            page = await ctx.new_page()
            for p in PAGES:
                await page.goto(f"{BASE}/{p}", wait_until="networkidle")
                await page.wait_for_timeout(250)
                r = await page.evaluate(SCAN_JS)
                results.setdefault(p, {})[w] = r
                flag = "OK " if (r["scrollWidth"] <= r["clientWidth"] and r["offenderCount"] == 0) else "OVERFLOW"
                cta = r["cta"] or {}
                print(f"{flag} w={w} {p}: cw={r['clientWidth']} sw={r['scrollWidth']} offenders={r['offenderCount']} cta_right={cta.get('right')} cta='{cta.get('text')}' href={cta.get('href')}", flush=True)
                if flag != "OK ":
                    print("   offenders:", json.dumps(r["offenders"]), flush=True)
            await ctx.close()
        await b.close()
    out = os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/header-cta-fix-2026-12-16/scan-results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=1)
    print("SCAN DONE")

asyncio.run(main())
