import asyncio, sys, importlib, pathlib, json, re, os
from playwright.async_api import async_playwright
sys.path.insert(0, "/home/claude/grad")
mod = importlib.import_module(sys.argv[1])
M = mod.META; TIER, MEDAL = M["tier"], M["medal"]
A, B = mod.A, mod.B; QS = A + B; NA = len(A)
TA, TB = sum(sum(q[0]) for q in A), sum(sum(q[0]) for q in B); TOT = TA + TB
OUT = pathlib.Path("/home/claude/grad")
# topic names
if TIER == "Foundation":
    R = {x["sheet"]: (x["rank"], x["title"]) for x in json.load(open("/home/claude/fpos/frank.json"))}
else:
    import html as _H
    def _t(sh):
        try: return _H.unescape(re.sub(r"<[^>]+>", "", re.search(r'<h1[^>]*>(.*?)</h1>', open(f"/home/claude/hw/project/{sh}.dc.html").read(), re.S).group(1))).strip()
        except Exception: return sh
    R = {x["sheet"]: (x["rank"], _t(x["sheet"])) for x in json.load(open("/home/claude/pos/higher_rank.json"))}
def topic(sheet):
    if sheet in R: return f"{R[sheet][0]} · {R[sheet][1]}"
    return sheet  # free text (eg best of the rest)
src = open("/home/claude/ucheck/build.py").read()
CSS = src[src.index('CSS = f"""') + 10: src.index('"""', src.index('CSS = f"""') + 10)].replace("{{", "{").replace("}}", "}")
FT = "/home/claude/kt/pdf/node_modules/@fontsource/space-grotesk/files"
CSS = CSS.replace("{FT}", FT) + """
.sec{background:#16181D;color:#fff;border-radius:8px;padding:8px 14px;display:flex;justify-content:space-between;font-weight:700;font-size:15px}
.sec span{font-weight:500;font-size:13px}
.res td:first-child{white-space:nowrap}
"""
TITLE = f"{TIER} {MEDAL} graduation test"
def header(page, total, name=True, sub=""):
    return (f'<header><div style="display:flex;flex-direction:column;gap:4px"><p class="kick">Odds On · {TITLE}{sub} · page {page} of {total}</p>'
            f'<h1>{TITLE}</h1></div>' + ('<div class="name">Name ____________________</div>' if name else "") + '</header>')
INFO = ('<div class="info"><div><b>Two sections.</b> Section A: no calculator (' + str(TA) + ' marks). Section B: calculator allowed (' + str(TB) + ' marks). Answer every question in the space provided and show your working.</div>'
        f'<div><b>{TOT} marks. Allow about 90 minutes.</b> The topics are not named: part of the test is working out which method each question needs.</div></div>')
SECA = f'<div class="sec">Section A<span>No calculator · {TA} marks</span></div>'
SECB = f'<div class="sec">Section B<span>Calculator allowed · {TB} marks</span></div>'
rows = "".join(f'<tr><td><b>{lo}–{hi}</b></td><td><b>{t}</b> {x}</td></tr>' for lo, hi, t, x in M["bands"])
RES = (f'<div class="res"><div style="display:flex;align-items:center;gap:12px"><h3>How did you do?</h3><div class="tot">Total &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; / {TOT}</div></div>'
       f'<table>{rows}</table></div>')
FOOT = lambda r: f'<footer><span>Odds On · {TITLE}</span><span>{r}</span></footer>'
def fixans(t):
    def r(m):
        inner = m.group(1)
        if "___" not in inner: return m.group(0)
        return '<div class="ans nl">' + re.sub(r"_{3,}", '<span class="bl"></span>', inner) + "</div>"
    return re.sub(r'<div class="ans">(.*?)</div>', r, t)
def qhtml(i): return f'<div class="q"><div class="qn">{i+1}</div><div class="qb">{fixans(QS[i][1])}</div></div>'
def splits(hs, cap0, cap, last_extra):
    """all partitions of contiguous items: return dict npages -> best (balance, parts)"""
    n = len(hs); best = {}
    for mask in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if mask >> i & 1]
        parts = [list(range(a, b)) for a, b in zip([0] + cuts, cuts + [n])]
        used = []
        ok = True
        for k, ids in enumerate(parts):
            u = sum(hs[i] + 14 for i in ids) + (last_extra if k == len(parts) - 1 else 0)
            c = cap0 if k == 0 else cap
            if u > c: ok = False; break
            used.append(u / c)
        if not ok: continue
        key = max(used) - min(used) if len(used) > 1 else 0
        if len(parts) not in best or key < best[len(parts)][0]: best[len(parts)] = (key, parts)
    return best
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 794, "height": 1123})
        async def h(html, w=702):
            await pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div style='width:{w}px;display:flex;flex-direction:column;gap:14px'>{html}</div></body></html>")
            return await pg.evaluate("document.body.firstElementChild.firstElementChild.getBoundingClientRect().height")
        hq = [await h(qhtml(i)) for i in range(len(QS))]
        hhead = await h(header(1, 9)); hinfo = await h(INFO); hsec = await h(SECA); hres = await h(RES)
        AV = 1123 - 64 - 30 - 14
        capA0 = AV - hhead - 14 - hinfo - 14 - hsec - 14; capB0 = AV - hhead - 14 - hsec - 14; cap = AV - hhead - 14
        if os.environ.get("DBG"): print("HQ", [round(x) for x in hq], "caps", round(capA0), round(capB0), round(cap), "res", round(hres))
        SA = splits(hq[:NA], capA0, cap, 0); SB = splits(hq[NA:], capB0, cap, hres + 14)
        # mark scheme rows
        qpart = {}
        rowsms = []
        for q, pt, a, m, g in mod.MS:
            t = topic(QS[q - 1][2]) if q not in qpart else ""
            qpart[q] = 1
            rowsms.append(f"<tr><td><b>{q}</b>{(' ' + pt) if pt else ''}</td><td>{a}</td><td style='text-align:center'>{m}</td><td>{g}</td><td>{t}</td></tr>")
        TH = '<table class="ms"><tr><th style="width:44px">Q</th><th style="width:170px">Answer</th><th style="width:40px">Marks</th><th>Guidance</th><th style="width:130px">Topic (worksheet)</th></tr>'
        hrow = [await h(TH + r + "</table>") - await h(TH + "</table>") for r in rowsms]
        hth = await h(TH + "</table>"); KEY = '<p style="margin:0;font-size:12px;color:#4A4E57">M = method mark, A = accuracy mark (needs the method), B = independent mark. Ft = follow through. oe = or equivalent. The topic column shows the worksheet to go back to for any question where you dropped marks.</p>'
        hkey = await h(KEY); capms = cap - hth - 20 - hkey - 14
        mspages = [[]]; u = 0
        for i, hr in enumerate(hrow):
            if u + hr > capms: mspages.append([]); u = 0
            mspages[-1].append(i); u += hr
        nms = len(mspages)
        best = None
        for na, (ka, pa) in SA.items():
            for nb, (kb, pb) in SB.items():
                n = na + nb + nms
                if n % 2: continue
                key = (n, max(ka, kb))
                if best is None or key < best[0]: best = (key, pa, pb)
        _, pa, pb = best; n = len(pa) + len(pb) + nms
        body = ""; k = 0
        for j, ids in enumerate(pa):
            k += 1
            body += f'<div class="pg">{header(k, n)}' + (INFO + SECA if j == 0 else "") + "".join(qhtml(i) for i in ids) + f'{FOOT("Section A · no calculator")}</div>'
        for j, ids in enumerate(pb):
            k += 1
            body += f'<div class="pg">{header(k, n)}' + (SECB if j == 0 else "") + "".join(qhtml(NA + i) for i in ids) + (RES if j == len(pb) - 1 else "") + f'{FOOT("Section B · calculator allowed")}</div>'
        for j, ids in enumerate(mspages):
            k += 1
            last = j == len(mspages) - 1
            body += (f'<div class="pg">{header(k, n, name=False, sub=": mark scheme")}{TH}' + "".join(rowsms[i] for i in ids)
                     + (f'<tr><th colspan="2" style="text-align:right">Total</th><th style="text-align:center">{TOT}</th><th colspan="2"></th></tr>' if last else "")
                     + f'</table>{KEY if last else ""}{FOOT("Mark scheme")}</div>')
        html = f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
        (OUT / "g.html").write_text(html)
        await pg.goto(f"file://{OUT}/g.html"); await pg.wait_for_timeout(500)
        ov = await pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>p.scrollHeight>p.clientHeight+1)")
        out = OUT / "pdf" / f"{TIER}-{MEDAL}-graduation-test.pdf"
        await pg.pdf(path=str(out), width="794px", height="1123px", print_background=True)
        print(out.name, "pages", n, "A", [[i + 1 for i in x] for x in pa], "B", [[NA + i + 1 for i in x] for x in pb], "ms", nms, "overflow", any(ov), "marks", TA, TB)
        await b.close()
asyncio.run(main())
