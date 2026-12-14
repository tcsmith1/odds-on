def f(a,b): return f'<span style="display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; font-size: 0.88em; line-height: 1.12; margin: 0 2px"><span style="border-bottom: 1.5px solid currentColor; padding: 0 3px">{a}</span><span style="padding: 0 3px">{b}</span></span>'
def m(w,a,b): return f"{w}{f(a,b)}"
def sup(b,e): return f"{b}<sup>{e}</sup>"
def sf(a,b,neg=False):
    fr=f'<span style="display: inline-flex; flex-direction: column; align-items: center; line-height: 1.0; font-size: 0.64em; vertical-align: 1.55em; margin-left: 1px"><span style="border-bottom: 1px solid currentColor; padding: 0 1px">{a}</span><span style="padding: 0 1px">{b}</span></span>'
    return ('<span style="font-size: 0.7em; vertical-align: 0.95em">−</span>' if neg else '')+fr
def pw(b,e): return f"{b}<sup>{e}</sup>"
def pf(b,a,c,neg=False): return f"{b}{sf(a,c,neg)}"
def br(x): return f"({x})"
def R(e): return f'<span style="display: inline-block; position: relative; vertical-align: middle; padding-left: 10px; margin: 0 1px"><svg viewBox="0 0 10 100" preserveAspectRatio="none" aria-hidden="true" style="position: absolute; left: 0; top: 0; width: 10px; height: 100%; overflow: visible"><path d="M0.5 62 L3 56 L6 99 L10 0.8" fill="none" stroke="currentColor" stroke-width="1.5" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg><span style="display: inline-block; border-top: 1.5px solid currentColor; padding: 2px 3px 0 2px; line-height: 1.25">{e}</span></span>'
