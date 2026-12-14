from qh import *
def G(sheet, marks, *html): return (marks, "".join(html), sheet)
def chk(A, B, MS):
    ta = sum(sum(q[0]) for q in A); tb = sum(sum(q[0]) for q in B)
    assert ta == 40 and tb == 40, (ta, tb)
    from collections import defaultdict
    d = defaultdict(int)
    for q, pt, a, m, g in MS: d[q] += int(m)
    for i, q in enumerate(A + B): assert d[i + 1] == sum(q[0]), (i + 1, d[i + 1], q[0])
