import skills
exec(open('ta.py').read()); exec(open('tb.py').read())
S=skills.SERIES; SK=skills.SK
def parse(t):
    out={}
    for tok in t.split():
        if ':' not in tok: continue
        k,q=tok.split(':',1)
        if k in SK: out.setdefault(k,set()).update(q.split(','))
    return out
PA={p:{s:parse(A[p][s]) for s in S} for p in A}
PB={p:{s:parse(B[p][s]) for s in S} for p in B}
