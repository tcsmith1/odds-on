"""Render selected blurt answer cards as large PNGs for mini-blurt slides."""
import asyncio, sys, re
sys.path.insert(0, "/home/claude/blurt"); sys.path.insert(0, "/home/claude/mm")
from playwright.async_api import async_playwright
import bl_all
from sel import MB
src = open("/home/claude/ucheck/build.py").read()
CSS = src[src.index('CSS = f"""') + 10: src.index('"""', src.index('CSS = f"""') + 10)].replace("{{", "{").replace("}}", "}")
CSS = CSS.replace("{FT}", "/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files")
CSS += """
body{margin:0;background:#fff}
.ans{display:block !important;width:1040px;padding:18px 26px;font-size:27px;line-height:1.45;color:#16181D;box-sizing:border-box}
.ans::after{content:none !important} .ans ul{margin:0;padding-left:34px} .ans li{margin:8px 0}
.ans svg{display:block;margin:4px auto 10px;zoom:1.9} .ans img{max-height:380px;width:auto !important;max-width:92%;display:block;margin:4px auto 10px}
.ex{border-collapse:collapse;margin:6px auto 10px} .ex td{border:1.5px solid #16181D;text-align:center;padding:8px 14px;font-size:27px}
.ex td.h{background:#F1EFE8;font-weight:700}
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 1040, "height": 800}, device_scale_factor=2)
        for i, (k, t, d, h) in enumerate(MB, 1):
            it = [x for x in bl_all.BL[k][1] if x[0] == t][0]
            html = f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class='ans' id='c'>{it[2]}</div></body></html>"
            open("/home/claude/mm/c.html", "w").write(html)
            await pg.goto("file:///home/claude/mm/c.html"); await pg.wait_for_timeout(250)
            el = await pg.query_selector("#c"); bb = await el.bounding_box()
            if bb["height"] / bb["width"] > 0.5:
                await pg.set_viewport_size({"width": 1560, "height": 900})
                await pg.evaluate("document.getElementById('c').style.width='1560px'"); await pg.wait_for_timeout(150)
                el = await pg.query_selector("#c")
            await el.screenshot(path=f"/home/claude/mm/cards/mb{i:02d}.png")
            await pg.set_viewport_size({"width": 1040, "height": 800})
        await b.close()
asyncio.run(main()); print("ok")
