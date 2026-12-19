import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1100, "height": 900})
        errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8765/common-measure-dec-2026.html", wait_until="networkidle")
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path="/home/claude/charts/web_full.png", full_page=True)
        el = await pg.query_selector("#nickel")
        await el.screenshot(path="/home/claude/charts/web_nickel.png")
        a = await pg.query_selector("sup.fn a")
        await a.hover(); await pg.wait_for_timeout(400)
        await pg.screenshot(path="/home/claude/charts/web_pop.png")
        print("errors:", errs)
        pe = await b.new_page(viewport={"width": 680, "height": 900})
        await pe.goto("file:///home/claude/Parker_CommonMeasure_SampleIssue_v2_19Dec2026.html", wait_until="networkidle")
        await pe.screenshot(path="/home/claude/charts/email_full.png", full_page=True)
        await b.close()
asyncio.run(main())
