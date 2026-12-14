import tags, tags_b, fine
from tags_f import F1,F2,F3
F=fine.F; S=tags.SERIES
par={k:v[1] for k,v in F.items()}
M={"P1":tags.P1,"P2":tags.P2,"P3":tags.P3}; FF={"P1":F1,"P2":F2,"P3":F3}; BB={"P1":tags_b.B1,"P2":tags_b.B2,"P3":tags_b.B3}
missing=[]; extra=[]
for p in M:
    for s in S:
        kids={par[k] for k in FF[p][s]}
        for c in M[p][s]:
            if c=="prob": continue
            if c not in kids: missing.append((p,s,c))
        for k in FF[p][s]:
            if par[k] not in M[p][s] and par[k]!="prob": extra.append((p,s,k, par[k] in BB[p][s]))
print("coarse topic present, no fine child:",len(missing))
print("fine child present, coarse parent absent:",len(extra), " (of which 2nd pass also had parent:", sum(e[3] for e in extra),")")
import collections
print(collections.Counter(c for _,_,c in missing).most_common(40))
print(collections.Counter(par[k] for _,_,k,_ in extra).most_common(40))
