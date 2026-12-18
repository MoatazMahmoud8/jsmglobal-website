import asyncio, json, os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright
OUT=os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/live-logo-swap")
os.makedirs(OUT, exist_ok=True)
BASE="https://jsmglobal.xyz"
PAGES=["/","/contact.html","/cyber-security.html","/bundles.html","/dentready.html","/digital-products.html","/ndis-budget-tracker.html","/review-replies-waitlist.html","/ace-privacy.html","/pharmapass-terms.html"]
async def main():
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(proxy={"server":"http://hatch-egress-proxy:3128"}, executable_path=os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell"), args=["--no-sandbox"])
        # fresh visitor context, no cache
        ctx=await browser.new_context(viewport={"width":1440,"height":900}, bypass_csp=True)
        await ctx.route("**/*", lambda r: r.continue_(headers={**r.request.headers, "Cache-Control":"no-cache"}))
        page=await ctx.new_page()
        report={}
        for path in PAGES:
            resp=await page.goto(BASE+path+"?v=a6ddeb1", wait_until="networkidle")
            info={"http": resp.status if resp else None}
            info["logo_imgs"]=await page.evaluate("""() => Array.from(document.querySelectorAll('img[src*=\"jsm-mark-primary-on-dark\"]')).map(i=>({src:i.getAttribute('src'), complete:i.complete, naturalWidth:i.naturalWidth, rendered:[i.clientWidth,i.clientHeight]}))""")
            info["slogan_count"]=await page.evaluate("""() => (document.body.innerText.match(/APPS\\. CLOUD\\. SECURITY\\./g)||[]).length""")
            info["favicon_link"]=await page.evaluate("""() => { const l=document.querySelector('link[rel=\"icon\"]'); return l? l.getAttribute('href'): null }""")
            info["title"]=await page.title()
            report[path]=info
            print(path, json.dumps(info), flush=True)
        # homepage app icons
        await page.goto(BASE+"/?v=a6ddeb1", wait_until="networkidle")
        icons=await page.evaluate("""() => Array.from(document.querySelectorAll('img[src*=\"/images/apps/\"]')).map(i=>({src:i.getAttribute('src'), complete:i.complete, naturalWidth:i.naturalWidth, rendered:[i.clientWidth,i.clientHeight]}))""")
        report["app_icons"]=icons; print("app_icons", json.dumps(icons), flush=True)
        body=await page.evaluate("""() => document.body.innerText""")
        for probe in ["Live now","Live on Google Play","546 practice questions","A$19.99 — live on Google Play"]:
            report.setdefault("probes",{})[probe]= probe in body
        for stale in ["Launching soon","Coming soon","In development","496 practice"]:
            report["probes"]["STALE:"+stale]= stale in body
        print("probes", json.dumps(report["probes"]), flush=True)
        # broken images anywhere on homepage
        broken=await page.evaluate("""() => Array.from(document.images).filter(i=>i.complete && i.naturalWidth===0).map(i=>i.getAttribute('src'))""")
        report["broken_images_home"]=broken; print("broken_images_home", broken, flush=True)
        # nav/store links sample check
        links=await page.evaluate("""() => Array.from(document.querySelectorAll('nav a, .card-actions a')).map(a=>a.href)""")
        report["nav_card_links"]=links; print("links", links, flush=True)
        await page.screenshot(path=os.path.join(OUT,"live-homepage-desktop.png"))
        # scroll to apps section for a second shot
        await page.evaluate("""() => document.querySelector('#apps').scrollIntoView()""")
        await page.wait_for_timeout(600)
        await page.screenshot(path=os.path.join(OUT,"live-homepage-apps-desktop.png"))
        # mobile
        mob=await browser.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True, user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        mp=await mob.new_page()
        await mp.goto(BASE+"/?v=a6ddeb1", wait_until="networkidle")
        minfo={}
        minfo["logo"]=await mp.evaluate("""() => Array.from(document.querySelectorAll('img[src*=\"jsm-mark-primary-on-dark\"]')).map(i=>({complete:i.complete, naturalWidth:i.naturalWidth, rendered:[i.clientWidth,i.clientHeight]}))""")
        minfo["icons"]=await mp.evaluate("""() => Array.from(document.querySelectorAll('img[src*=\"/images/apps/\"]')).map(i=>({src:i.getAttribute('src'), complete:i.complete, naturalWidth:i.naturalWidth}))""")
        report["mobile"]=minfo; print("mobile", json.dumps(minfo), flush=True)
        await mp.screenshot(path=os.path.join(OUT,"live-homepage-mobile.png"))
        await mp.evaluate("""() => document.querySelector('#apps').scrollIntoView()""")
        await mp.wait_for_timeout(600)
        await mp.screenshot(path=os.path.join(OUT,"live-homepage-apps-mobile.png"))
        await browser.close()
        with open(os.path.join(OUT,"live-verification.json"),"w") as f: json.dump(report,f,indent=2,ensure_ascii=False)
        print("DONE")
asyncio.run(main())
