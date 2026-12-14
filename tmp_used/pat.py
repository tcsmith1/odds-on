import sys, json, re, html as H
sys.path.insert(0,'/home/claude/kt'); sys.path.insert(0,'/home/claude/kt/verify')
from final2 import FINAL as FH; from tags import SERIES as SH; from fine import F as FFH
import os; os.chdir('/home/claude/fd'); sys.path.insert(0,'/home/claude/fd')
g={}; src=open('/home/claude/fd/gen_f.py').read(); exec(src[:src.index('STYLE=')],g)
FF, SF = g['FINAL'], g['S']
def htitle(sh):
    for f in (f"/home/claude/hw/project/{sh}.dc.html", f"/home/claude/hw/project/{sh}-p2.dc.html"):
        if os.path.exists(f): return H.unescape(re.sub(r"<[^>]+>","",re.search(r'<h1[^>]*>(.*?)</h1>',open(f).read(),re.S).group(1))).strip()
    return sh
out={}
for tier,FIN,S,rk in (("H",FH,SH,'/home/claude/pos/higher_rank.json'),("F",FF,SF,'/home/claude/fpos/frank.json')):
    R=sorted([r for r in json.load(open(rk)) if r['part']!='OUT'],key=lambda r:r['rank'])
    rows=[]
    for r in R:
        l=r['lead']; t=r.get('title') or htitle(r['sheet'])
        any_=[s for s in S if any(l in FIN[p][s] for p in ('P1','P2','P3'))]
        p1=[s for s in S if l in FIN['P1'][s]]
        rows.append(dict(rank=r['rank'],part=r['part'],sheet=r['sheet'],title=t,lead=l,any=len(any_),p1=len(p1),
                         p1miss_else=sum(1 for s in S if s not in p1 and s in any_), missing=[s for s in S if s not in any_]))
    out[tier]=rows
json.dump(out,open('/tmp/pat.json','w'),indent=0)
for tier in "HF":
    print("=====",tier)
    for r in out[tier][:60]:
        print(f"{r['rank']:3d} {r['part'][:6]:6s} {r['title'][:38]:38s} any {r['any']:2d}  P1 {r['p1']:2d}  notP1-but-elsewhere {r['p1miss_else']:2d}  missing {r['missing']}")
print("=== nonright trig per series (H)")
order=["J17","N17","J18","N18","J19","N19","J20","J21","J22","N22","J23","N23","J24","N24","J25"]
for s in order:
    hits=[(k,p) for k in ("sine_rule","cosine_rule","area_sinc") for p in ("P1","P2","P3") if k in FH[p][s]]
    print(s, hits)
order=["J17","N17","J18","N18","J19","N19","J20","J21","J22","N22","J23","N23","J24","N24","J25"]
def strip(FIN,l): return "".join("1" if l in FIN['P1'][s] else ("o" if any(l in FIN[p][s] for p in ('P2','P3')) else "." ) for s in order)
P={}
for tier,FIN in (("H",FH),("F",FF)):
    P[tier]={r['title']:strip(FIN,r['lead']) for r in out[tier]}
json.dump(dict(order=order,strips=P,rows=out),open('/tmp/pat2.json','w'))
for t in ["Probability essentials","Surds","Laws of indices","Fraction arithmetic","Combining & changing ratios","Negative, zero & fractional indices","Exact trig values","Pythagoras' theorem","Compound interest, growth & decay","Bounds & error intervals","Units & conversions","Functions"]:
    print("H",t,P["H"][t])
for t in ["Money & best buys","Calculating with decimals","Written methods","Negative numbers","Algebraic notation & simplifying","Probability","Percentages of amounts","Writing & simplifying ratios","Index laws","Fraction operations","Metric units","Percentage change","Proportion, recipes & exchange rates"]:
    print("F",t,P["F"][t])
