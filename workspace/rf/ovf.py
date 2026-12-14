import asyncio,sys,re,pathlib
from playwright.async_api import async_playwright
P=pathlib.Path(sys.argv[1])
def body(fn):
    h=(P/fn).read_text(); b=re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1); return re.sub(r"<helmet>.*?</helmet>","",b,flags=re.S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for fn in sys.argv[2:]:
            await pg.set_content(f"<html><head><link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@700&display=swap' rel='stylesheet'></head><body style='margin:0'>{body(fn)}</body></html>")
            await pg.wait_for_timeout(300)
            r=await pg.evaluate("""()=>{const root=document.body.querySelector('div');const f=root.querySelector('footer').getBoundingClientRect();
              let worst=0;for(const k of root.querySelectorAll('section *')){const r=k.getBoundingClientRect();if(r.bottom>worst)worst=r.bottom;}
              return {footTop:Math.round(f.top),footBottom:Math.round(f.bottom),lowestQ:Math.round(worst),h:root.scrollHeight}}""")
            print(fn,r,"OVERFLOW" if r['footBottom']>1123 or r['h']>1123 or r['lowestQ']>r['footTop'] else "ok")
        await b.close()
asyncio.run(main())
