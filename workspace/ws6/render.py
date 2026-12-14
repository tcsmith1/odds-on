import re, pathlib, asyncio, sys
from playwright.async_api import async_playwright
P=pathlib.Path("/home/claude/ws6/project"); OUT=pathlib.Path("/home/claude/ws6/pdf")
F="/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
FONTS=f"@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{F}/space-grotesk-latin-700-normal.woff2')}}"
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
exec(open('/home/claude/ws6/content3.py').read())
SETS={"Rearranging formulae worksheet.pdf":["rearrange.dc.html","rearrange-answers.dc.html"],"6-star crossover worksheets.pdf":[f"{s}.dc.html" for s in ORDER],"6-star crossover worksheets - answers.pdf":[f"{s}-answers.dc.html" for s in ORDER]}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for name,pages in SETS.items():
            html="".join(f"<div class='pg' style='page-break-after:always;width:794px;height:1123px;overflow:hidden'>{body(f)}</div>" for f in pages)
            (OUT/"tmp.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS} body{{margin:0}} @page{{size:794px 1123px;margin:0}}</style></head><body>{html}</body></html>")
            await pg.goto(f"file://{OUT}/tmp.html"); await pg.wait_for_timeout(400)
            over=await pg.evaluate("""()=>[...document.querySelectorAll('.pg > div')].map(d=>{const r=d.getBoundingClientRect();let m=0;d.querySelectorAll('p,span').forEach(e=>{const q=e.getBoundingClientRect();m=Math.max(m,q.bottom-r.top)});return Math.round(m)})""")
            cells=await pg.evaluate("""()=>[...document.querySelectorAll('.pg section > div:last-child > div')].filter(c=>c.scrollHeight>c.clientHeight+1).length""")
            print(name,over,"overflowing cells:",cells)
            await pg.pdf(path=str(OUT/name),width="794px",height="1123px",print_background=True)
        await b.close()
asyncio.run(main())
