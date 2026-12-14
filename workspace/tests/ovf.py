import asyncio,sys,re,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path("/home/claude/tests/project")
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for fn in sys.argv[1:]:
            await pg.set_content(f"<html><body style='margin:0'>{body(fn)}</body></html>")
            r=await pg.evaluate("""()=>{const root=document.body.firstElementChild;const f=root.querySelector('footer').getBoundingClientRect().top;
              const qs=[...root.querySelectorAll('.qb')];let worst=0;for(const q of qs){const kids=[...q.querySelectorAll('*')];for(const k of kids){const r=k.getBoundingClientRect();if(r.bottom>worst)worst=r.bottom;}}
              const over=qs.some(q=>q.scrollHeight>q.clientHeight+2);return {footTop:Math.round(f),lowest:Math.round(worst),over}}""")
            print(fn,r)
        await b.close()
asyncio.run(main())
