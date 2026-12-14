from tags import *
for d,n in ((P1,"P1"),(P2,"P2"),(P3,"P3")):
    assert set(d)==set(SERIES), n
    for s,t in d.items():
        bad=t-set(NAMES)
        if bad: print("UNKNOWN",n,s,bad)
def anyprob(t): return t | ({"prob"} if t & {"tree","without_rep","rel_freq","freq_tree"} else set())
for d in (P1,P2,P3):
    for s in d: d[s]=anyprob(d[s])
rows=[]
for k in NAMES:
    p1=sum(k in P1[s] for s in SERIES); p2=sum(k in P2[s] for s in SERIES); p3=sum(k in P3[s] for s in SERIES)
    calc=sum((k in P2[s]) or (k in P3[s]) for s in SERIES)
    allp=sum((k in P1[s]) or (k in P2[s]) or (k in P3[s]) for s in SERIES)
    rows.append((k,p1,p2,p3,calc,allp))
print(f"{'topic':16}{'P1':>4}{'P2':>4}{'P3':>4}{'calc':>6}{'all':>5}  P2-P3")
for r in sorted(rows,key=lambda r:-r[5]):
    print(f"{r[0]:16}{r[1]:>4}{r[2]:>4}{r[3]:>4}{r[4]:>6}{r[5]:>5}  {r[2]-r[3]:+d}")
