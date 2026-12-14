import asyncio,sys,re,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path("/home/claude/tests/project")
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
F="/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for fn in sys.argv[1:]:
            (P.parent/"t.html").write_text(f"<html><head><style>@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{F}/space-grotesk-latin-700-normal.woff2')}}</style></head><body style='margin:0'>{body(fn)}</body></html>")
            await pg.goto(f"file://{P.parent}/t.html"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"/home/claude/tests/shots/{fn.replace('.dc.html','')}.png")
        await b.close()
asyncio.run(main())
