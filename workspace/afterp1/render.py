import re, json, asyncio, pathlib
from playwright.async_api import async_playwright
FT="/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
FONTS=f"@font-face{{font-family:'Space Grotesk';font-weight:600;src:url('file://{FT}/space-grotesk-latin-600-normal.woff2')}}@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{FT}/space-grotesk-latin-700-normal.woff2')}}"
OUT=pathlib.Path("/home/claude/afterp1")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for T,D in [("Higher","kt"),("Foundation","fd")]:
            fs=json.load(open(OUT/f"{T}.json")); bodies=[]
            for f in fs:
                h=open(f"/home/claude/{D}/project/{f}").read()
                bodies.append(re.sub(r"<helmet>.*?</helmet>","",re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1),flags=re.S))
            html="".join(f"<div class=pg style='page-break-after:always;width:794px;height:1123px;overflow:hidden'>{x}</div>" for x in bodies)
            (OUT/"tmp.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{FONTS} body{{margin:0}} @page{{size:794px 1123px;margin:0}}</style></head><body>{html}</body></html>")
            await pg.goto(f"file://{OUT}/tmp.html"); await pg.wait_for_timeout(600)
            r=await pg.evaluate("()=>[...document.querySelectorAll('.pg > div')].map(d=>{const f=d.querySelector('footer');const k=[...d.children].filter(x=>x.tagName!='FOOTER');return [d.scrollHeight,Math.round(k[k.length-1].getBoundingClientRect().bottom%1123),f?Math.round(f.getBoundingClientRect().top%1123):0]})")
            tr=await pg.evaluate("()=>[...document.querySelectorAll('p')].filter(p=>p.scrollWidth>p.clientWidth+1).map(p=>p.textContent)")
            print(T,r,"truncated:",tr)
            await pg.pdf(path=str(OUT/f"{T}-Papers-2-and-3-after-Paper-1-TEACHER-ONLY.pdf"),width="794px",height="1123px",print_background=True,margin={"top":"0","bottom":"0","left":"0","right":"0"})
        await b.close()
asyncio.run(main())
