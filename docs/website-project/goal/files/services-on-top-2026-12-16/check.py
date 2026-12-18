import asyncio, os, sys, json
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright
BASE = os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/services-on-top-2026-12-16")
OUT = BASE
EXE = os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
URL = "http://127.0.0.1:8899/"

SCAN = """() => {
  const cw = document.documentElement.clientWidth;
  const bad = [];
  document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width && (r.right > cw + 1 || r.left < -1)) bad.push(e.tagName + '.' + (e.className.baseVal !== undefined ? '' : e.className) + ' right=' + Math.round(r.right) + ' left=' + Math.round(r.left));
  });
  return { clientWidth: cw, scrollWidth: document.documentElement.scrollWidth, offenders: bad.slice(0, 10) };
}"""

async def main():
    results = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--no-proxy-server"], env={**os.environ, "no_proxy": "*"})
        for page_name in ["index.html", "cyber-security.html"]:
            for w in [360, 390, 412, 430]:
                ctx = await b.new_context(viewport={"width": w, "height": 844}, is_mobile=True, has_touch=True)
                p = await ctx.new_page()
                await p.goto(URL + page_name, wait_until="networkidle")
                r = await p.evaluate(SCAN)
                results[f"{page_name}@{w}"] = r
                print(page_name, w, json.dumps(r), flush=True)
                await ctx.close()
        # Desktop homepage: hero -> services screenshot + order check
        ctx = await b.new_context(viewport={"width": 1440, "height": 1000})
        p = await ctx.new_page()
        await p.goto(URL + "index.html", wait_until="networkidle")
        order = await p.evaluate("""() => Array.from(document.querySelectorAll('main section, body > section, header.hero, section')).map(e => e.id || e.className).filter((v,i,a)=>a.indexOf(v)===i)""")
        print("SECTION ORDER:", order, flush=True)
        nav = await p.evaluate("""() => Array.from(document.querySelectorAll('.nav-links a')).map(a => a.innerText.trim())""")
        print("NAV ORDER:", nav, flush=True)
        await p.screenshot(path=os.path.join(OUT, "live-home-desktop-hero-services.png"))
        await p.evaluate("() => document.querySelector('#services').scrollIntoView()")
        await p.wait_for_timeout(800)
        anchor = await p.evaluate("""() => { const h = document.querySelector('#services .section-head'); const bar = document.querySelector('nav'); return { headingTop: Math.round(h.getBoundingClientRect().top), navBottom: Math.round(bar.getBoundingClientRect().bottom) }; }""")
        print("ANCHOR #services:", anchor, flush=True)
        await ctx.close()
        # Mobile 360: top + services
        ctx = await b.new_context(viewport={"width": 360, "height": 844}, is_mobile=True, has_touch=True)
        p = await ctx.new_page()
        await p.goto(URL + "index.html", wait_until="networkidle")
        await p.screenshot(path=os.path.join(OUT, "live-home-360-top.png"))
        await p.evaluate("() => document.querySelector('#services').scrollIntoView()")
        await p.wait_for_timeout(800)
        manchor = await p.evaluate("""() => { const h = document.querySelector('#services .section-head'); const bar = document.querySelector('nav'); return { headingTop: Math.round(h.getBoundingClientRect().top), navBottom: Math.round(bar.getBoundingClientRect().bottom) }; }""")
        print("MOBILE ANCHOR #services:", manchor, flush=True)
        await p.screenshot(path=os.path.join(OUT, "live-home-360-services.png"))
        await ctx.close()
        await b.close()
    with open(os.path.join(OUT, "live-checks.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("DONE")

asyncio.run(main())
