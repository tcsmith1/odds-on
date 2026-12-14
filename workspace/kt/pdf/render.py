import re, pathlib, asyncio
from playwright.async_api import async_playwright
P = pathlib.Path("/home/claude/kt/project"); OUT = pathlib.Path("/home/claude/kt/pdf")
F = "/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
FONTS = f"""@font-face{{font-family:'Space Grotesk';font-weight:600;src:url('file://{F}/space-grotesk-latin-600-normal.woff2')}}
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{F}/space-grotesk-latin-700-normal.woff2')}}"""
def plain(fn):
    h = (P/fn).read_text()
    body = re.search(r"<x-dc>(.*)</x-dc>", h, re.S).group(1)
    body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS} body{{margin:0}} @page{{size:794px 1123px;margin:0}}</style></head><body>{body}</body></html>"
SETS = {"AQA Higher Paper 1 (non-calculator) key topics.pdf":["NC1.dc.html","NC2.dc.html"],
        "AQA Higher Papers 2 and 3 (calculator) key topics.pdf":["CA1.dc.html","CA2.dc.html"],
        "AQA Higher every skill ranked.pdf":["AL1.dc.html","AL2.dc.html"]}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page(viewport={"width":794,"height":1123})
        for name, pages in SETS.items():
            html = "".join(f"<div style='page-break-after:always;width:794px;height:1123px;overflow:hidden'>{re.search(r'<body>(.*)</body>', plain(f), re.S).group(1)}</div>" for f in pages)
            doc = plain(pages[0]).split("<body>")[0] + "<body>" + html + "</body></html>"
            (OUT/"tmp.html").write_text(doc)
            await pg.goto(f"file://{OUT}/tmp.html"); await pg.wait_for_timeout(500)
            # report any page whose content overflows the A4 frame
            over = await pg.evaluate("""() => [...document.querySelectorAll('body > div > div')].map(d => d.scrollHeight)""")
            print(name, "content heights:", over)
            await pg.pdf(path=str(OUT/name), width="794px", height="1123px", print_background=True, margin={"top":"0","bottom":"0","left":"0","right":"0"})
        await b.close()
asyncio.run(main())
