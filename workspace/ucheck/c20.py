from qh import *
from sympy import symbols, expand, solve, Rational as R
META = {"tier": "Higher", "num": 20, "name": "Functions", "calc": False}
x = symbols("x")
f1 = lambda v: 3*v - 5; assert f1(4) == 7 and solve(3*x-5-13) == [6]
assert sorted(solve(x**2+2-27)) == [-5, 5] and (10+4)/2 == 7
f = lambda v: 2*v+1; g = lambda v: v**2; assert f(g(3)) == 19 and expand(g(f(x))) == 4*x**2+4*x+1
assert solve((3*x-2)/5 - 4) == [R(22,3)] and (3*4-2)/5 == 2
assert solve(5-2*x-(5-x)/2) == [R(5,3)]
F = x**2-4*x; G = x+3; fg = expand(F.subs(x, G)); assert fg == x**2+2*x-3 and sorted(solve(fg)) == [-3, 1]
gf = expand(F+3); assert solve(fg-gf) == [1]
assert 2**3 == 8 and R(2)**-4 == R(1,16)
assert solve([2*symbols("a")+symbols("b")-11, -symbols("a")+symbols("b")-5], symbols("a b")) == {symbols("a"): 2, symbols("b"): 7}
assert expand(2*(2*x+7)+7) == 4*x+21
y = symbols("y"); from sympy import simplify; assert simplify(solve(1/(y-2)-x, y)[0] - (2*x+1)/x) == 0
L = lambda n: '<div class="lines">' + "<div></div>"*n + "</div>"
Q = [
 Q("Good", [1,2], stem("f(x) = 3x − 5"), part("a", "Work out f(4).", 1, sp=0), part("b", "Solve f(x) = 13", 2, ans="x =")),
 Q("Good", [1,2], stem("g(x) = x² + 2"), part("a", "Work out g(−3).", 1, sp=0), part("b", "Solve g(x) = 27", 2, ans="x =")),
 Q("Good", [1,2], stem("h(x) = " + fr("x + 4", "2")), part("a", "Work out h(10).", 1, sp=0), part("b", "Find h<sup>−1</sup>(x).", 2, ans="h<sup>−1</sup>(x) =")),
 Q("Great", [2,2], stem("f(x) = 2x + 1 &nbsp;&nbsp;&nbsp; g(x) = x²"), part("a", "Work out fg(3).", 2), part("b", "Find gf(x). Give your answer in its simplest form.", 2, ans="gf(x) =")),
 Q("Great", [1,3], stem("f(x) = " + fr("3x − 2", "5")), part("a", "Show that f(4) = 2", 1, ans="", lines=1), part("b", "Find f<sup>−1</sup>(x).", 3, ans="f<sup>−1</sup>(x) =", sp=2)),
 Q("Great", [4], stem("h(x) = 5 − 2x"), whole("Solve h(x) = h<sup>−1</sup>(x)", 4, ans="x =", sp=3)),
 Q("Killer", [2,2,2], stem("f(x) = x² − 4x &nbsp;&nbsp;&nbsp; g(x) = x + 3"), part("a", "Show that fg(x) = x² + 2x − 3", 2, ans="", lines=2),
   part("b", "Solve fg(x) = 0", 2, ans="x ="), part("c", "Solve fg(x) = gf(x)", 2, ans="x =")),
 Q("Killer", [1,1,1,1], stem("f(x) = 2<sup>x</sup>"), part("a", "Work out f(3).", 1, sp=0), part("b", "Work out f(−1).", 1, sp=0), part("c", "Solve f(x) = " + fr(1, 16), 1, ans="x =", sp=0), part("d", "Work out ff(1).", 1, sp=0)),
 Q("Killer", [3,1], stem("f(x) = " + fr(1, "x − 2")), part("a", "Find f<sup>−1</sup>(x).", 3, ans="f<sup>−1</sup>(x) =", sp=2), part("b", "Which value of x cannot be used as an input for f? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [4,1], stem("f(x) = ax + b, where a and b are constants.", "f(2) = 11 and f<sup>−1</sup>(5) = −1"), part("a", "Work out the values of a and b.", 4, ans="a = ________ &nbsp; b =", sp=3), part("b", "Find ff(x).", 1, ans="ff(x) =", sp=1)),
]
MS = [
 (1,"(a)","7","1",""), (1,"(b)","6","2","M1 3x − 5 = 13 or 3x = 18. A1 cao."),
 (2,"(a)","11","1",""), (2,"(b)","5 and −5","2","M1 x² = 25. A1 both values."),
 (3,"(a)","7","1",""), (3,"(b)","2x − 4","2","M1 x = (y + 4)/2 rearranged to y = 2x − 4, or reversed flowchart. A1 oe."),
 (4,"(a)","19","2","M1 g(3) = 9. A1 cao."), (4,"(b)","4x² + 4x + 1","2","M1 (2x + 1)². A1 cao."),
 (5,"(a)","(12 − 2) ÷ 5 = 2","1","Must show 3 × 4 − 2 = 10."), (5,"(b)",fr("5x + 2", "3"),"3","M1 y = (3x − 2)/5 with x and y swapped, or 5y = 3x − 2. M1 rearranging. A1 oe."),
 (6,"","x = "+fr(5, 3),"4","M1 h<sup>−1</sup>(x) = (5 − x)/2. M1 5 − 2x = (5 − x)/2. M1 10 − 4x = 5 − x. A1 5/3 oe."),
 (7,"(a)","(x + 3)² − 4(x + 3) = x² + 6x + 9 − 4x − 12 = x² + 2x − 3","2","M1 substitution. A1 fully shown."),
 (7,"(b)","x = 1 and x = −3","2","M1 (x + 3)(x − 1). A1 both."), (7,"(c)","x = 1","2","M1 gf(x) = x² − 4x + 3 and equated. A1 cao."),
 (8,"(a)","8","1",""), (8,"(b)",fr(1, 2),"1",""), (8,"(c)","−4","1",""), (8,"(d)","4","1","f(1) = 2, f(2) = 4."),
 (9,"(a)",fr("1", "x")+" + 2 &nbsp;or&nbsp; "+fr("2x + 1", "x"),"3","M1 x = 1/(y − 2). M1 y − 2 = 1/x. A1 oe."), (9,"(b)","x = 2: it would mean dividing by zero","1",""),
 (10,"(a)","a = 2, b = 7","4","B1 2a + b = 11. B1 f(−1) = 5 so −a + b = 5. M1 solving simultaneously. A1 both."), (10,"(b)","4x + 21","1","Ft their a and b."),
]
check(Q, MS)
