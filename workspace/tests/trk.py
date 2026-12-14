import asyncio,re,sys
from playwright.async_api import async_playwright
async def m(files):
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for fn in files:
            h=open("project/"+fn).read(); body=re.sub(r"<helmet>.*?</helmet>","",re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1),flags=re.S)
            await pg.set_content(f"<html><body style='margin:0'>{body}</body></html>"); await pg.wait_for_timeout(150)
            r=await pg.evaluate("()=>{const f=document.querySelector('footer');const root=document.body.firstElementChild;return [f.getBoundingClientRect().bottom, root.scrollHeight, root.clientHeight]}")
            print(fn,[round(x) for x in r])
        await b.close()
asyncio.run(m(sys.argv[1:]))
