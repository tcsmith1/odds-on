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

def _dot(d): return f'<span style="position:relative;display:inline-block">{d}<span style="position:absolute;left:0;right:0;top:-0.5em;text-align:center;font-weight:900;font-size:1.25em;line-height:1">·</span></span>'
def rec(pre, rep):
    """Recurring decimal: pre = non-recurring part (e.g. '0.1'), rep = recurring digits; dots over first and last."""
    if len(rep) == 1: return pre + _dot(rep)
    return pre + _dot(rep[0]) + rep[1:-1] + _dot(rep[-1])

def vec(s): return f'<span style="position:relative;display:inline-block;padding-top:.3em">{s}<span style="position:absolute;left:0;right:0;top:-0.15em;text-align:center;font-size:.75em;line-height:1">→</span></span>'
def bv(s): return f"<b>{s}</b>"

def fm(*parts):
    """Function machine: plain strings are inputs/outputs, strings starting with '|' are operation boxes."""
    out = []
    for p in parts:
        if p.startswith("|"): out.append(f'<span style="display:inline-block;border:1.5px solid #16181D;padding:3px 10px;margin:0 4px;border-radius:3px">{p[1:]}</span>')
        else: out.append(f'<span style="display:inline-block;margin:0 4px;font-weight:600">{p}</span>')
    return " → ".join(out)
