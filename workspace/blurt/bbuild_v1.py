import asyncio, sys, importlib, re
from playwright.async_api import async_playwright
sys.path.insert(0, "/home/claude/blurt")
arg = sys.argv[1]
if ":" in arg:
    _m, _k = arg.split(":"); import types; _src = importlib.import_module(_m); mod = types.SimpleNamespace(META=_src.BL[_k][0], ITEMS=_src.BL[_k][1])
else: mod = importlib.import_module(arg)
M = mod.META
src = open("/home/claude/ucheck/build.py").read()
CSS = src[src.index('CSS = f"""') + 10: src.index('"""', src.index('CSS = f"""') + 10)].replace("{{", "{").replace("}}", "}")
CSS = CSS.replace("{FT}", "/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files") + """
.how{background:#F1EFE8;border-radius:8px;padding:8px 12px;font-size:12.5px;line-height:1.4}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1}
.box{border:1.5px solid #16181D;border-radius:8px;padding:8px 10px;display:flex;flex-direction:column;gap:3px}
.box h4{margin:0;font-size:13.5px;display:flex;gap:7px;align-items:baseline} .box h4 b{font-family:'Space Grotesk';font-size:15px}
.box p{margin:0;font-size:11.5px;color:#4A4E57;line-height:1.35}
.cols{column-count:2;column-gap:14px;flex:1}
.ans{break-inside:avoid;border:1px solid #C9C6BA;border-radius:8px;padding:7px 10px;margin:0 0 9px;font-size:11.5px;line-height:1.42;display:block}
.ans::after{content:none}
.ans h4{margin:0 0 3px;font-size:12.5px} .ans.wide{column-span:all} .ans.wide img{max-width:480px} .ans ul{margin:0;padding-left:15px} .ans li{margin:1px 0}
.ex{border-collapse:collapse;margin:3px 0;width:100%} .ex td{border:1px solid #16181D;text-align:center;padding:3px 2px;font-size:12px}
.ex td.h{background:#F1EFE8;font-weight:700}
.big .rt{font-size:1.18em}
.flag{background:#9A3412;color:#fff;border-radius:4px;padding:1px 7px;font-size:11px;font-weight:700;letter-spacing:.05em}
"""
CSS += M.get("css", "")
def header(sub, pg, tot):
    return (f'<header><div style="display:flex;flex-direction:column;gap:4px"><p class="kick">Odds On · {M["tier"]} · Blurt{sub} · page {pg} of {tot}</p>'
            f'<h1>{M["title"]}</h1></div><div class="name">Name ____________________</div></header>')
HOW = ('<div class="how"><b>How to blurt.</b> Set a timer for 10 minutes. Without looking at notes, write everything you can remember in each box: rules, formulas, sketches, examples. '
       'Then turn over, check in a <b>different colour</b>, and add anything you missed. Blurt the same page again in a week: the different-colour bits should shrink.' + (f' {M["note"]}' if M.get("note") else "") + '</div>')
def front():
    boxes = "".join(f'<div class="box"><h4><b>{i+1}</b>{h}</h4><p>{p}</p></div>' for i, (h, p, a) in enumerate(mod.ITEMS))
    return f'<div class="pg">{header("", 1, 2)}{HOW}<div class="grid" style="grid-template-rows:repeat({(len(mod.ITEMS)+1)//2},1fr)">{boxes}</div><footer><span>Odds On · {M["title"]}</span><span>Answers on the back</span></footer></div>'
def back():
    WIDE = ("angle_facts.png", "parallel.png", "theorems.png", "shapes.png", "shapes_f.png", "e_trans.png")
    cards = "".join(f'<div class="ans{" wide" if any(w in a for w in WIDE) else ""}"><h4>{i+1}. {h}</h4>{a}</div>' for i, (h, p, a) in enumerate(mod.ITEMS))
    return f'<div class="pg">{header(": answers", 2, 2)}<div class="cols">{cards}</div><footer><span>Odds On · {M["title"]}</span><span>Check in a different colour</span></footer></div>'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 794, "height": 1123})
        html = f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{front()}{back()}</body></html>"
        open("/home/claude/blurt/b.html", "w").write(html)
        await pg.goto("file:///home/claude/blurt/b.html"); await pg.wait_for_timeout(400)
        ov = await pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>p.scrollHeight>p.clientHeight+1)")
        cols = await pg.evaluate("(()=>{const c=document.querySelector('.cols');return [c.scrollHeight,c.clientHeight,c.scrollWidth,c.clientWidth]})()")
        out = f"/home/claude/blurt/pdf/{M['file']}.pdf"
        import os; os.makedirs("/home/claude/blurt/pdf", exist_ok=True)
        await pg.pdf(path=out, width="794px", height="1123px", print_background=True)
        print(out, "overflow", ov, "cols", cols); await b.close()
asyncio.run(main())
