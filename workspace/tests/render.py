import re, pathlib, asyncio, sys, json
from playwright.async_api import async_playwright
P=pathlib.Path("/home/claude/tests/project"); OUT=pathlib.Path("/home/claude/tests/pdf")
F="/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
FONTS=f"@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{F}/space-grotesk-latin-700-normal.woff2')}}"
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
SETS=json.loads(sys.argv[1])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for name,pages in SETS.items():
            html="".join(f"<div class='pg' style='page-break-after:always;width:794px;height:1123px;overflow:hidden'>{body(f)}</div>" for f in pages)
            (OUT/"tmp.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS} body{{margin:0}} @page{{size:794px 1123px;margin:0}}</style></head><body>{html}</body></html>")
            await pg.goto(f"file://{OUT}/tmp.html"); await pg.wait_for_timeout(500)
            await pg.pdf(path=str(OUT/name),width="794px",height="1123px",print_background=True); print("pdf",name)
        await b.close()
asyncio.run(main())
