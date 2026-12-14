"""Grade lists built from the section grade map (gmap/grades2.py).
A topic goes in the list for the grade of its first (Good) section, ordered by exam frequency (rank).
Sections graded above that come back as 'stretch' in the list for their own grade."""
import json, sys
sys.path.insert(0,'/home/claude/gmap')
from grades2 import H as GH, F as GF
CFG={"H":dict(Q='/home/claude/pos/questions.json',R='/home/claude/pos/higher_rank.json',G=GH,grades=(5,6,7,8),BOUND={5:95,6:128,7:162,8:190,9:218},partA=30),
     "F":dict(Q='/home/claude/fpos/fquestions.json',R='/home/claude/fpos/frank.json',G=GF,grades=(3,4,5),BOUND={3:118,4:159,5:188},partA=30)}
SECN=("Good","Great","Killer")
def secs(tier,s):
    g=CFG[tier]["G"][s][0]
    if tier=="H": return [(SECN[i],g[i]) for i in range(3)]
    # Foundation: name sections in order; repeated names get page numbers
    names=SECN_F.get(s)
    return list(zip(names,g))
SECN_F={}
def _fnames():
    import re,os,html
    for s in GF:
        t="".join(open(p).read() for p in (f"/home/claude/fw/project/{s}.dc.html",f"/home/claude/fw/project/{s}-p2.dc.html") if os.path.exists(p))
        n=re.findall(r'<h2[^>]*>(Good|Great|Killer)</h2>',t)[:len(GF[s][0])]
        seen={}; out=[]
        for x in n:
            seen[x]=seen.get(x,0)+1
        cnt={}
        for x in n:
            cnt[x]=cnt.get(x,0)+1
            out.append(x if seen[x]==1 else f"{x} {cnt[x]}")
        SECN_F[s]=out
_fnames()
def build(tier):
    c=CFG[tier]; Q=json.load(open(c['Q']))
    R=[r for r in json.load(open(c['R'])) if r.get('part')!='OUT']
    rank={}; [rank.setdefault(r['sheet'],r['rank']) for r in sorted(R,key=lambda r:r['rank'])]
    sheets=sorted(rank,key=lambda s:(rank[s],s))
    lo=c['grades'][0]
    core={s:max(lo,secs(tier,s)[0][1]) for s in sheets}
    top=c['grades'][-1]
    L={}
    for g in c['grades']:
        topics=[s for s in sheets if (core[s]==g if g>lo else core[s]<=g)] if g<top else [s for s in sheets if core[s]>=g]
        stretch=[(s,[n for n,x in secs(tier,s) if (x==g if g<top else x>=g)]) for s in sheets if core[s]<g]
        stretch=[(s,n) for s,n in stretch if n]
        L[g]=dict(topics=topics,stretch=stretch)
    sits=sorted({q['sit'] for q in Q})
    def cov(S): return sorted(sum(q['marks'] for q in Q if q['sit']==t and set(q['sheets'])&S) for t in sits)
    acc=set()
    for g in c['grades']:
        acc|=set(L[g]['topics']); v=cov(acc); L[g]['worst']=v[0]; L[g]['typical']=v[len(v)//2]; L[g]['bound']=c['BOUND'].get(g)
    return L,rank,core
if __name__=="__main__":
    for t in ("H","F"):
        L,rank,core=build(t)
        for g,d in L.items():
            A=[s for s in d['topics'] if rank[s]<=30]
            print(t,g,len(d['topics']),"A",len(A),"stretch",len(d['stretch']),d['worst'],d['typical'],d['bound'])
            print("   ",[rank[s] for s in d['topics']]); print("    S:",[(rank[s],n) for s,n in d['stretch']])
