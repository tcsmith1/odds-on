from qh import *
from sympy import Rational as R, Integer as I, solve, Eq, symbols
x = symbols("x")
META = {"tier": "Higher", "num": 16, "name": "Negative, zero & fractional indices", "calc": False}
assert I(7)**0 == 1 and I(3)**-2 == R(1,9) and I(10)**-3 == R(1,1000)
assert R(3,5)**-1 == R(5,3) and R(1,2)**-3 == 8 and R(2,3)**-2 == R(9,4)
assert I(49)**R(1,2) == 7 and I(64)**R(1,3) == 4 and I(32)**R(1,5) == 2
assert I(100)**R(-1,2) == R(1,10) and R(27,125)**R(1,3) == R(3,5)
assert I(27)**R(2,3) == 9 and I(16)**R(3,2) == 64
assert I(8)**R(-2,3) == R(1,4) and R(9,16)**R(-3,2) == R(64,27)
assert solve(Eq(9**x, 27))[0] == R(3,2) and solve(Eq(8**x, R(1,16)))[0] == R(-4,3) and solve(Eq(4**(x+1), 64))[0] == 2
assert I(125)**R(2,3) * I(25)**R(-1,2) == 5 and solve(Eq(32**x, R(1,4)))[0] == R(-2,5)
def p(b, e): return f"{b}<sup>{e}</sup>"
def pf(b, a, c, neg=False): return f"{b}<sup>{'−' if neg else ''}{fr(a,c)}</sup>"
def bf(a, b): return f"({fr(a,b)})"
Q = [
 Q("Good", [1,1,1], stem("Work out the value of"), part("a", p(7,0), 1, sp=0), part("b", p(3,"−2"), 1, sp=0), part("c", p(10,"−3"), 1, sp=0)),
 Q("Good", [1,1,1], stem("Work out the value of"), part("a", f"{bf(3,5)}<sup>−1</sup>", 1, sp=0), part("b", f"{bf(1,2)}<sup>−3</sup>", 1, sp=0), part("c", f"{bf(2,3)}<sup>−2</sup>", 1, sp=0)),
 Q("Good", [1,1,1], stem("Work out the value of"), part("a", pf(49,1,2), 1, sp=0), part("b", pf(64,1,3), 1, sp=0), part("c", pf(32,1,5), 1, sp=0)),
 Q("Great", [2,2], stem("Work out the value of"), part("a", pf(100,1,2,True), 2), part("b", f"{bf(27,125)}<sup>{fr(1,3)}</sup>", 2)),
 Q("Great", [2,2], stem("Work out the value of"), part("a", pf(27,2,3), 2), part("b", pf(16,3,2), 2)),
 Q("Great", [2,2], stem("Simplify"), part("a", f"{pf('x',1,2)} × {pf('x',3,2)}", 2), part("b", f"({p('y',8)})<sup>{fr(3,4)}</sup>", 2)),
 Q("Killer", [2,2], stem("Work out the value of"), part("a", pf(8,2,3,True), 2), part("b", f"{bf(9,16)}<sup>−{fr(3,2)}</sup>", 2)),
 Q("Killer", [1,1,2,1], stem("Write each of these as a power of 2."), part("a", fr(1,8), 1, sp=0), part("b", rt(2), 1, sp=0), part("c", fr("4"+rt(2),"8"), 2), part("d", fr(1,rt(8)), 1, sp=0)),
 Q("Killer", [2,2,1], stem("Solve"), part("a", f"{p(9,'x')} = 27", 2, ans="x ="), part("b", f"{p(8,'x')} = {fr(1,16)}", 2, ans="x ="), part("c", f"{p(4,'x + 1')} = 64", 1, ans="x =", sp=0)),
 Q("Killer", [3,2], part("a", f"Show that {pf(125,2,3)} × {pf(25,1,2,True)} = 5", 3, ans="", sp=3), part("b", f"{p(32,'n')} = {fr(1,4)}. Work out the value of n.", 2, ans="n =")),
]
MS = [
 (1,"(a)","1","1",""), (1,"(b)",fr(1,9),"1",""), (1,"(c)",fr(1,1000),"1",""),
 (2,"(a)",fr(5,3),"1",""), (2,"(b)","8","1",""), (2,"(c)",fr(9,4),"1",""),
 (3,"(a)","7","1",""), (3,"(b)","4","1",""), (3,"(c)","2","1",""),
 (4,"(a)",fr(1,10),"2","M1 √100 = 10 or 1 ÷ √100. A1 cao."), (4,"(b)",fr(3,5),"2","M1 cube roots of 27 and 125. A1 cao."),
 (5,"(a)","9","2","M1 ∛27 = 3. A1 cao."), (5,"(b)","64","2","M1 √16 = 4. A1 cao."),
 (6,"(a)","x²","2","M1 powers added. A1 cao."), (6,"(b)",p('y',6),"2","M1 8 × "+fr(3,4)+". A1 cao."),
 (7,"(a)",fr(1,4),"2","M1 ∛8 = 2 then 2² = 4. A1 cao."), (7,"(b)",fr(64,27),"2","M1 flip to "+fr(16,9)+" or "+fr(4,3)+" seen. A1 cao."),
 (8,"(a)",p(2,"−3"),"1",""), (8,"(b)",pf(2,1,2),"1",""), (8,"(c)",pf(2,1,2,True),"2","M1 "+p(2,2)+" × "+pf(2,1,2)+" ÷ "+p(2,3)+". A1 cao."), (8,"(d)",pf(2,3,2,True),"1",""),
 (9,"(a)","x = "+fr(3,2),"2","M1 "+p(3,"2x")+" = "+p(3,3)+". A1 cao."), (9,"(b)","x = −"+fr(4,3),"2","M1 "+p(2,"3x")+" = "+p(2,"−4")+". A1 cao."), (9,"(c)","x = 2","1",""),
 (10,"(a)","Shown","3","M1 "+pf(125,2,3)+" = 25. M1 "+pf(25,1,2,True)+" = "+fr(1,5)+". A1 25 × "+fr(1,5)+" = 5."),
 (10,"(b)","n = −"+fr(2,5),"2","M1 "+p(2,"5n")+" = "+p(2,"−2")+". A1 cao."),
]
check(Q, MS)
