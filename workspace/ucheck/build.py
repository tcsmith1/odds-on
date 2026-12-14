import asyncio, sys, importlib, pathlib
from playwright.async_api import async_playwright
mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "prob")
TOT = sum(sum(q[1]) for q in mod.Q); PASS = round(TOT * 0.9); MINS = {40: 45, 30: 35}.get(TOT, TOT)
SUFFIX = getattr(mod, "SUFFIX", "")
M = getattr(mod, "META", {"tier": "Higher", "num": 1, "name": "Probability essentials", "calc": False})
TIER, NUM, NAME, CALC = M["tier"], M["num"], M["name"], M["calc"]
PART = M.get("part", "Top 30")
OUT = pathlib.Path("/home/claude/ucheck")
FT = "/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
CSS = f"""
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url('file://{FT}/space-grotesk-latin-700-normal.woff2')}}
@page{{size:794px 1123px;margin:0}} body{{margin:0;font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#16181D}}
.pg{{width:794px;height:1123px;box-sizing:border-box;padding:36px 46px 28px;display:flex;flex-direction:column;gap:14px;page-break-after:always;overflow:hidden;position:relative}}
header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #16181D;padding-bottom:10px;gap:16px}}
.kick{{margin:0;font-size:12px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#4A4E57}}
h1{{margin:0;font-family:'Space Grotesk',sans-serif;font-size:30px;line-height:1.05}}
.name{{font-size:13px;color:#4A4E57;white-space:nowrap}}
.info{{display:flex;gap:10px}} .info div{{background:#F1EFE8;border-radius:8px;padding:8px 12px;font-size:13px;line-height:1.4;flex:1}}
.q{{display:grid;grid-template-columns:34px 1fr;gap:12px;border-top:1px solid #E4E2DA;padding-top:12px}}
.qn{{width:30px;height:30px;border:2px solid #16181D;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center}}
.qb{{display:flex;flex-direction:column;gap:8px;font-size:14px;line-height:1.45}} .qb p{{margin:0}}
.part{{display:grid;grid-template-columns:28px 1fr auto;gap:6px;align-items:start;margin-top:4px}} .part>span:first-child{{font-weight:600}}
.mk{{font-weight:700;font-size:12.5px;white-space:nowrap}} .mkrow{{display:flex;justify-content:flex-end}}
.ans{{align-self:flex-end;font-size:13.5px;font-weight:600;display:flex;align-items:flex-end;gap:8px;margin:6px 0 2px}}
.ans.nl::after{{content:none;display:none}}
.bl{{display:inline-block;width:100px;border-bottom:1.5px solid #16181D;height:22px}}
.ans::after{{content:"";display:inline-block;width:170px;border-bottom:1.5px solid #16181D;height:22px}}
.space.s1{{height:40px}} .space.s2{{height:80px}} .space.s3{{height:130px}}
.lines div{{border-bottom:1px solid #9A9890;height:28px}}
.t{{border-collapse:collapse;margin:4px 0 2px 28px}} .t td{{border:1.2px solid #16181D;height:30px;text-align:center;font-size:14px;padding:0 6px}}
.t td.h{{background:#F1EFE8;font-weight:700}} .t td.h:first-child{{text-align:left}}
.fr{{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:1.02em;line-height:1.18;margin:1px 3px}} .fr .fr{{font-size:.9em}}
.fr>span:first-child{{border-bottom:1.2px solid currentColor;padding:0 2px}}
.fr>span:last-child{{padding-top:3px}}
footer{{margin-top:auto;display:flex;justify-content:space-between;font-size:11px;color:#4A4E57;border-top:1px solid #E4E2DA;padding-top:6px}}
.rt{{white-space:nowrap;display:inline-flex;align-items:stretch;line-height:1.15}}
.rt .rs{{display:inline-block;transform:scale(1,1.18);transform-origin:bottom;margin-right:-0.5px;padding-top:1px}}
.rt .rr{{border-top:1.2px solid currentColor;padding:0 2px 0 1px;margin-top:1px}}
.cv{{display:inline-flex;align-items:center;vertical-align:middle;margin:0 2px}} .cv .pl{{font-size:2.3em;font-weight:200;line-height:1;transform:scaleX(.7);margin-top:-3px}} .cv .cvn{{display:inline-flex;flex-direction:column;text-align:center;line-height:1.15;padding:0 1px}}
.res{{border:2px solid #16181D;border-radius:10px;padding:9px 14px;display:flex;flex-direction:column;gap:4px;font-size:13px;line-height:1.4}}
.res h3{{margin:0;font-family:'Space Grotesk',sans-serif;font-size:18px}} .res table{{border-collapse:collapse}} .res td{{padding:3px 10px 3px 0;vertical-align:top}}
.tot{{margin-left:auto;font-weight:700;font-size:15px;border:2px solid #16181D;padding:6px 12px;border-radius:6px;white-space:nowrap}}
.ms{{border-collapse:collapse;width:100%;font-size:11.5px;line-height:1.3}} .ms td,.ms th{{border:1px solid #C9C6BA;padding:3px 6px;vertical-align:top;text-align:left}} .ms th{{background:#F1EFE8}} .ms .fr{{font-size:.92em;line-height:1.05}} .ms .fr>span:last-child{{padding-top:1px}}
"""
def header(sub, page, total, name=True):
    return (f'<header><div style="display:flex;flex-direction:column;gap:4px"><p class="kick">{TIER} {PART} · No. {NUM} · Exam-style check{sub} · page {page} of {total}</p>'
            f'<h1>{NAME}</h1></div>' + ('<div class="name">Name ____________________</div>' if name else "") + '</header>')
INFO = ('<div class="info"><div><b>' + ('Calculator allowed.' if CALC else 'No calculator.') + '</b> Answer every question in the space provided. Show your working: marks are given for method.</div>'
        f'<div><b>10 questions, {TOT} marks.</b> Most students take 25–45 minutes. Mark it with the mark scheme on the back page, then use the box at the end.</div></div>')
import re
def fixans(t):
    def r(m):
        inner = m.group(1)
        if "___" not in inner: return m.group(0)
        inner = inner.rstrip()
        if re.search(r'(=|£|,|\bor|\band|value|term|LCM|y-intercept|order|vertices|edges|perpendicular|&nbsp;)$', inner): inner += " ________"
        return '<div class="ans nl">' + re.sub(r"_{3,}", '<span class="bl"></span>', inner) + "</div>"
    return re.sub(r'<div class="ans">(.*?)</div>', r, t)
def qhtml(i, q): return f'<div class="q"><div class="qn">{i+1}</div><div class="qb">{fixans(q[2])}</div></div>'
RES = ('<div class="res"><div style="display:flex;align-items:center;gap:12px"><h3>How did you do?</h3><div class="tot">Total &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; / '+str(TOT)+'</div></div>'
       f'<table><tr><td><b>{PASS}–{TOT}</b></td><td>You know this topic well. Skip worksheet '+str(NUM)+' for now and come back before the exam.</td></tr>'
       f'<tr><td><b>Under {PASS}</b></td><td>Find the first question where you dropped marks, then start worksheet '+str(NUM)+' at that section:</td></tr>'
       '<tr><td></td><td>' + M.get('route', 'Questions 1–3 → <b>Good</b> &nbsp;·&nbsp; Questions 4–6 → <b>Great</b> &nbsp;·&nbsp; Questions 7–10 → <b>Killer</b>') + '</td></tr></table></div>')
FOOT = f'<footer><span>{TIER} {PART} · No. {NUM} · {NAME} · exam-style check</span><span>Mark scheme on the last page</span></footer>'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 794, "height": 1123})
        async def h(html):
            await pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div style='width:702px;display:flex;flex-direction:column;gap:14px'>{html}</div></body></html>")
            return await pg.evaluate("document.body.firstElementChild.firstElementChild.getBoundingClientRect().height")
        hq = [await h(qhtml(i, q)) for i, q in enumerate(mod.Q)]
        hhead = await h(header("", 1, 9) + "x"); hinfo = await h(INFO); hres = await h(RES); hfoot = 30
        AV = 1123 - 64 - hfoot - 14
        import os
        if os.environ.get('DBG'): print('HQ', [round(v) for v in hq], 'AV', AV, 'first', round(hhead+hinfo+28), 'res', round(hres))
        import itertools
        nq = len(hq); first = hhead + 14 + hinfo + 14; other = hhead + 14
        best = None
        for mask in range(1 << (nq - 1)):
            cuts = [i + 1 for i in range(nq - 1) if mask >> i & 1]
            pg_ = [list(range(a_, b_)) for a_, b_ in zip([0] + cuts, cuts + [nq])]
            if (len(pg_) + 1) % 2: continue
            hs = []
            for k, ids in enumerate(pg_):
                hh = (first if k == 0 else other) + sum(hq[i] + 14 for i in ids) + (hres if k == len(pg_) - 1 else 0)
                hs.append(hh)
            if max(hs) > AV: continue
            key = (len(pg_), max(hs) - min(hs))
            if best is None or key < best[0]: best = (key, pg_)
        pages = best[1]
        n = len(pages) + 1
        body = ""
        for k, qs in enumerate(pages):
            inner = header("", k + 1, n) + (INFO if k == 0 else "") + "".join(qhtml(i, mod.Q[i]) for i in qs) + (RES if k == len(pages) - 1 else "")
            body += f'<div class="pg">{inner}{FOOT}</div>'
        rows = "".join(f"<tr><td><b>{q}</b>{(' ' + pt) if pt else ''}</td><td>{a}</td><td style='text-align:center'>{m}</td><td>{g}</td></tr>" for q, pt, a, m, g in mod.MS)
        body += (f'<div class="pg">{header(": mark scheme", n, n, name=False)}'
                 f'<table class="ms"><tr><th style="width:56px">Q</th><th style="width:210px">Answer</th><th style="width:44px">Marks</th><th>Guidance</th></tr>{rows}'
                 f'<tr><th colspan="2" style="text-align:right">Total</th><th style="text-align:center">{TOT}</th><th></th></tr></table>'
                 '<p style="margin:0;font-size:12px;color:#4A4E57">M = method mark, A = accuracy mark (needs the method), B = independent mark. Ft = follow through from an earlier wrong answer. oe = or equivalent.</p>'
                 f'<footer><span>{TIER} {PART} · No. {NUM} · {NAME} · exam-style check</span><span>Mark scheme</span></footer></div>')
        html = f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
        (OUT / "check.html").write_text(html)
        await pg.goto(f"file://{OUT}/check.html"); await pg.wait_for_timeout(500)
        ov = await pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>p.scrollHeight>p.clientHeight+1)")
        import re as _re
        out = OUT / "pdf" / f"{TIER}-{NUM:02d}-{_re.sub(r'[^A-Za-z0-9]+', '-', NAME.replace('&', 'and')).strip('-')}-exam-style-check{SUFFIX}.pdf"; out.parent.mkdir(exist_ok=True)
        await pg.pdf(path=str(out), width="794px", height="1123px", print_background=True)
        print(out.name, "pages", n, "question pages", [[i + 1 for i in qs] for qs in pages], "overflow", ov)
        await b.close()
asyncio.run(main())
