import copy, importlib, re, sys
sys.path.insert(0,'/home/claude/gmap')
from grades2 import H as GH, F as GF
EXTRA={('tf2',16):'Trapezium area',('tf3',27):'Compound interest',('tf5',29):'Prism volume, circle area',('th2',1):'Trapezium area',('th3',2):'Prism volume, circle area',('th4',24):'Circle area',('th3',18):'Pythagoras'}
def pick(mod,i,level=None,refs=None,marks=None):
    q=copy.deepcopy(importlib.import_module(mod).qs[i])
    q['fs']=q.get('fs') or EXTRA.get((mod,i+1))
    if level: q['level']=level
    if refs:
        for p in q['parts']:
            for a,b in refs.items(): p['text']=p['text'].replace(a,b)
    return q
def sgH(names): return {t:dict(zip(("Good","Great","Killer"),GH[t][0])) for t in names if t in GH}
def sgF(names):
    sys.path.insert(0,'/home/claude/gmap'); from lists import secs
    out={}
    for t in names:
        base=t.replace("-pg2","")
        if base not in GF: continue
        S=secs("F",base)
        if t.endswith("-pg2"): S=[(n,g) for n,g in S if n.endswith(" 2")]
        elif any(n.endswith(" 2") for n,_ in S) and t=="f-expand": S=[(n,g) for n,g in S if not n.endswith(" 2")]
        d={}
        for n,g in S:
            n=re.sub(r" \d$","",n)
            d.setdefault(n,g)
        out[t]=d
    return out
def order(qs,rank):
    L=["Good","Great","Killer"]
    return sorted(qs,key=lambda q:(L.index(q['level']),rank(q['topic'])))
