import asyncio, os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from playwright.async_api import async_playwright
EXE=os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")
async def trial(name, **kw):
    async with async_playwright() as pw:
        try:
            b=await pw.chromium.launch(executable_path=EXE, args=["--no-sandbox"], **kw)
            p=await b.new_page()
            r=await p.goto("https://jsmglobal.xyz/", wait_until="domcontentloaded", timeout=20000)
            print(name, "OK", r.status if r else None)
            await b.close()
        except Exception as e:
            print(name, "FAIL", str(e).splitlines()[0][:120])
async def main():
    await trial("no-proxy-arg")
    await trial("proxy-nocreds", proxy={"server":"http://hatch-egress-proxy:3128"})
    hp=os.environ.get("https_proxy","")
    print("env https_proxy host part:", hp.split("@")[-1] if hp else "none", "has-creds:", "@" in hp)
asyncio.run(main())
