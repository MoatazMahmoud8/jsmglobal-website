import asyncio, os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright
OUT=os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/live-logo-swap")
EXE=os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox","--no-proxy-server"], env={**os.environ, "no_proxy":"*"})
        ctx=await b.new_context(viewport={"width":1440,"height":900})
        p=await ctx.new_page()
        await p.goto("http://127.0.0.1:8899/index.html", wait_until="networkidle")
        await p.evaluate("""() => document.querySelectorAll('.card')[1].scrollIntoView()"""); await p.wait_for_timeout(700)
        await p.screenshot(path=os.path.join(OUT,"live-homepage-cards2-desktop.png"))
        await p.evaluate("""() => document.querySelector('#migrate').scrollIntoView()"""); await p.wait_for_timeout(700)
        await p.screenshot(path=os.path.join(OUT,"live-homepage-amg-desktop.png"))
        await p.evaluate("""() => window.scrollTo(0, document.body.scrollHeight)"""); await p.wait_for_timeout(500)
        await p.screenshot(path=os.path.join(OUT,"live-homepage-footer-desktop.png"))
        await b.close(); print("DONE2")
asyncio.run(main())
