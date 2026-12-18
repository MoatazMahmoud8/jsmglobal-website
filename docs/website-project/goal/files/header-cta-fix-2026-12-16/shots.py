import asyncio, os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright

OUT = os.path.expanduser("~/workspace/goals/jsm-global-website-monthly-audit/files/header-cta-fix-2026-12-16")
EXE = os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
BASE = "http://127.0.0.1:8899"

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--no-proxy-server"],
                                     env={**os.environ, "no_proxy": "*"})
        ctx = await b.new_context(viewport={"width": 360, "height": 740}, is_mobile=True, has_touch=True)
        p = await ctx.new_page()
        await p.goto(f"{BASE}/index.html", wait_until="networkidle")
        await p.wait_for_timeout(300)
        await p.screenshot(path=os.path.join(OUT, "home-360-header.png"))
        print("home shot ok", flush=True)
        await p.goto(f"{BASE}/cyber-security.html", wait_until="networkidle")
        await p.wait_for_timeout(300)
        await p.screenshot(path=os.path.join(OUT, "cyber-security-360-header.png"))
        print("cyber shot ok", flush=True)
        await b.close()
    print("SHOTS DONE")

asyncio.run(main())
