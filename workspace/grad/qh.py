"""Helpers for exam-style checks."""
from prob import fr, tbl
def mk(m): return f'<span class="mk">[{m} mark{"s" if m != 1 else ""}]</span>'
def stem(*ps): return "".join(f"<p>{p}</p>" for p in ps)
def part(l, text, m, ans="Answer", sp=1, lines=0):
    h = f'<div class="part"><span>({l})</span><div>{text}</div>{mk(m)}</div>'
    if lines: return h + '<div class="lines">' + "<div></div>" * lines + "</div>"
    return h + (f'<div class="space s{sp}"></div>' if sp else "") + (f'<div class="ans">{ans}</div>' if ans else "")
def whole(text, m, ans="Answer", sp=2, lines=0):
    h = f"<p>{text}</p>" + f'<div class="mkrow">{mk(m)}</div>'
    if lines: return h + '<div class="lines">' + "<div></div>" * lines + "</div>"
    return h + (f'<div class="space s{sp}"></div>' if sp else "") + (f'<div class="ans">{ans}</div>' if ans else "")
def img(name, h=200): return f'<img src="file:///home/claude/ucheck/fig/{name}.png" style="height:{h}px;align-self:center;margin:2px 0">'
def T(*rows, w=None, hr=True, hc=True): return tbl([list(r) for r in rows], w, hr, hc)
def Q(level, marks, *html): return (level, marks, "".join(html))
def check(Qs, MS):
    t = sum(sum(q[1]) for q in Qs); assert t == 40, t
    assert sum(int(m[3]) for m in MS) == 40, sum(int(m[3]) for m in MS)
    assert [q[0] for q in Qs] == ["Good"]*3 + ["Great"]*3 + ["Killer"]*4

def rt(x): return f'<span class="rt"><span class="rs">√</span><span class="rr">{x}</span></span>'

def cv(a, b): return f'<span class="cv"><span class="pl">(</span><span class="cvn"><span>{a}</span><span>{b}</span></span><span class="pl">)</span></span>'
