from tags import P1,P2,P3,SERIES,NAMES
from tags_b import B1,B2,B3
pairs=(("P1",P1,B1),("P2",P2,B2),("P3",P3,B3))
onlyA=[];onlyB=[]
for p,A,B in pairs:
    for s in SERIES:
        for k in sorted(A[s]-B[s]): onlyA.append((k,s,p))
        for k in sorted(B[s]-A[s]): onlyB.append((k,s,p))
print("paper-level tags: mine only",len(onlyA)," second-pass only",len(onlyB))
# series-level effect: which topic/series presence would change
def pres(D1,D2,D3,k,s): return k in D1[s] or k in D2[s] or k in D3[s]
chg={}
for k in NAMES:
    for s in SERIES:
        a=pres(P1,P2,P3,k,s); b=pres(B1,B2,B3,k,s)
        if a!=b: chg.setdefault(k,[]).append((s,"mine" if a else "second")) 
for k,v in sorted(chg.items(), key=lambda x:-len(x[1])):
    print(f"{k:15}", " ".join(f"{s}:{w[0]}" for s,w in v))
