import re
def _elem_end(h,start):
    m=re.match(r'<(div|p)\b',h[start:]); tag=m.group(1); depth=0; i=start
    pat=re.compile(rf'<{tag}\b[^>]*>|</{tag}>')
    for mm in pat.finditer(h,start):
        depth+=1 if not mm.group(0).startswith('</') else -1
        if depth==0: return mm.end()
def swap(path,n,new,old_contains=None):
    h=open(path).read()
    m=re.search(rf'<p style="margin: 0; font-size: [\d.]+px; font-weight: 700; min-width: \d+px">{n}\.</p>',h)
    assert m,(path,n)
    s=m.end(); e=_elem_end(h,s); el=h[s:e]
    inner_start=el.index('>')+1; inner_end=el.rindex('</')
    old=re.sub('<[^>]+>','',el[inner_start:inner_end])
    if old_contains: assert old_contains in old,(path,n,old)
    # keep any grade chip
    chip=re.match(r'(<span data-gtag="1"[^>]*>[^<]*</span>)',el[inner_start:])
    h=h[:s]+el[:inner_start]+(chip.group(1) if chip else '')+new+el[inner_end:]+h[e:]
    open(path,"w").write(h); return old
