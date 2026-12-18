import asyncio, os, sys
from urllib.parse import urlparse, unquote
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright
EXE=os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
async def main():
    u=urlparse(os.environ["https_proxy"])
    proxy={"server": f"{u.scheme}://{u.hostname}:{u.port}", "username": unquote(u.username or ""), "password": unquote(u.password or "")}
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox"], proxy=proxy)
        p=await b.new_page()
        r=await p.goto("https://jsmglobal.xyz/", wait_until="domcontentloaded", timeout=30000)
        print("OK", r.status if r else None, await p.title())
        await b.close()
asyncio.run(main())
