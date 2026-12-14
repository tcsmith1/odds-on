from qh import *
from sympy import symbols, expand, factor, solve, sqrt, simplify, cancel, nsimplify
META = {"tier": "Higher", "num": 28, "name": "Factorising & solving quadratics", "calc": True}
x, y = symbols("x y")
assert expand((x+3)*(x+4)) == x**2+7*x+12 and sorted(solve(x**2-25)) == [-5, 5] and sorted(solve(x**2-6*x)) == [0, 6]
assert expand((x+5)*(x-3)) == x**2+2*x-15 and expand((2*x-1)**2) == 4*x**2-4*x+1
assert expand((2*x+1)*(x+3)) == 2*x**2+7*x+3
r = sorted(float(s) for s in solve(3*x**2-5*x-4)); assert [round(v, 2) for v in r] == [-0.59, 2.26]
assert expand((x+4)**2-11) == x**2+8*x+5
assert expand((2*x-9)*(x+7)) == 2*x**2+5*x-63 and 2*(4.5+3 + 2*4.5-1) == 31
r = sorted(float(s) for s in solve(x**2-4*x-2)); assert [round(v, 2) for v in r] == [-0.45, 4.45] and expand(3*x + 2*(x+1) - x*(x+1)) == -(x**2-4*x-2)
assert simplify((2*x**2+5*x-3)/(4*x**2-1) - (x+3)/(2*x+1)) == 0
assert sorted(solve([y-x**2+3, y-2*x], [x, y])) == [(-1, -2), (3, 6)]
Q = [
 Q("Good", [2,1], part("a", "Factorise x² + 7x + 12", 2), part("b", "Hence solve x² + 7x + 12 = 0", 1, ans="x =", sp=0)),
 Q("Good", [1,2], stem("Solve"), part("a", "x² − 25 = 0", 1, ans="x =", sp=0), part("b", "x² − 6x = 0", 2, ans="x =")),
 Q("Good", [2,2], stem("Expand and simplify"), part("a", "(x + 5)(x − 3)", 2), part("b", "(2x − 1)²", 2)),
 Q("Great", [2,1], part("a", "Factorise 2x² + 7x + 3", 2), part("b", "Hence solve 2x² + 7x + 3 = 0", 1, ans="x =", sp=0)),
 Q("Great", [3], whole("Solve 3x² − 5x − 4 = 0<br>Give your answers to 2 decimal places.", 3, ans="x = ____________ or x =", sp=3)),
 Q("Great", [2,1,2], part("a", "Write x² + 8x + 5 in the form (x + a)² + b", 2), part("b", "Write down the coordinates of the turning point of y = x² + 8x + 5", 1, ans="Answer ( ______ , ______ )", sp=0),
   part("c", "Hence solve x² + 8x + 5 = 0<br>Give your answers in surd form.", 2, ans="x =")),
 Q("Killer", [5], stem("A rectangle has length (2x − 1) cm and width (x + 3) cm. Its area is 60 cm²."), whole("Work out the perimeter of the rectangle.", 5, ans="Answer ________ cm", sp=3)),
 Q("Killer", [5], whole("Solve " + fr(3, "x + 1") + " + " + fr(2, "x") + " = 1<br>Give your answers to 2 decimal places.", 5, ans="x = ____________ or x =", sp=3)),
 Q("Killer", [4], whole("Simplify fully " + fr("2x² + 5x − 3", "4x² − 1"), 4, sp=3)),
 Q("Killer", [5], stem("Solve the simultaneous equations"), '<p style="margin-left:28px">y = x² − 3<br>y = 2x</p>', whole("", 5, ans="x = ______ , y = ______ &nbsp; or &nbsp; x = ______ , y = ______", sp=3)),
]
MS = [
 (1,"(a)","(x + 3)(x + 4)","2","M1 brackets giving two correct terms. A1 cao."), (1,"(b)","−3, −4","1","Ft their factors."),
 (2,"(a)","5, −5","1",""), (2,"(b)","0, 6","2","M1 x(x − 6). A1 both."),
 (3,"(a)","x² + 2x − 15","2","M1 four terms with three correct. A1 cao."), (3,"(b)","4x² − 4x + 1","2","M1 (2x − 1)(2x − 1) with three terms correct. A1 cao."),
 (4,"(a)","(2x + 1)(x + 3)","2","M1 (2x ± a)(x ± b) with ab = 3. A1 cao."), (4,"(b)","−½, −3","1","Ft their factors."),
 (5,"","2.26, −0.59","3","M1 correct substitution into the formula. M1 (5 ± √73)/6. A1 both."),
 (6,"(a)","(x + 4)² − 11","2","B1 (x + 4)². B1 −11."), (6,"(b)","(−4, −11)","1","Ft their (a)."), (6,"(c)","−4 ± √11","2","M1 (x + 4)² = 11. A1 cao."),
 (7,"","31 cm","5","M1 (2x − 1)(x + 3) = 60. M1 2x² + 5x − 63 = 0. M1 (2x − 9)(x + 7) or formula. A1 x = 4.5 (reject −7). A1 31."),
 (8,"","4.45, −0.45","5","M1 3x + 2(x + 1) = x(x + 1). M1 x² − 4x − 2 = 0. M1 formula. A1 4.45. A1 −0.45."),
 (9,"",fr("x + 3", "2x + 1"),"4","B1 (2x − 1)(x + 3). B1 (2x − 1)(2x + 1). M1 cancelling a common factor. A1 cao."),
 (10,"","x = 3, y = 6 and x = −1, y = −2","5","M1 x² − 3 = 2x. M1 x² − 2x − 3 = 0. M1 (x − 3)(x + 1). A1 both x values. A1 both pairs correctly matched."),
]
check(Q, MS)
