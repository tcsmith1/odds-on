import re, pathlib, asyncio, sys
from playwright.async_api import async_playwright
P=pathlib.Path("/home/claude/tests/project")
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for s in sys.argv[1].split(","):
            for fn in [x for x in (f"{s}.dc.html",f"{s}-p2.dc.html",f"{s}-answers.dc.html") if (P/x).exists()]:
                (P.parent/"t.html").write_text(f"<html><body style='margin:0'>{body(fn)}</body></html>")
                await pg.goto(f"file://{P.parent}/t.html")
                r=await pg.evaluate("""()=>{const root=document.body.firstElementChild;const secs=[...root.querySelectorAll('section')];
                  const sh=secs.map(s=>s.scrollHeight-s.clientHeight);const foot=root.querySelector('footer').getBoundingClientRect().bottom;
                  const wide=[...root.querySelectorAll('section div')].filter(d=>d.scrollWidth>d.clientWidth+1).length;
                  return {sh,foot:Math.round(foot),total:root.scrollHeight,wide}}""")
                print(fn,r)
        await b.close()
asyncio.run(main())
