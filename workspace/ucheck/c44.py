from qh import *
from sympy import symbols, expand, solve, sqrt, Rational as R
x, p, q = symbols("x p q")
META = {"tier": "Higher", "part": "Part 2", "num": 44, "name": "Completing the square", "calc": False}
E = lambda a, b: expand(a - b) == 0
assert E((x + 3)**2 - 7, x**2 + 6*x + 2) and E((x - 5)**2 + 5, x**2 - 10*x + 30)
assert sorted(solve(x**2 + 8*x + 3)) == sorted([-4 - sqrt(13), -4 + sqrt(13)])
assert E(2*(x + 3)**2 - 13, 2*x**2 + 12*x + 5)
assert E((x - R(5, 2))**2 - R(17, 4), x**2 - 5*x + 2)
assert E(3*(x - 2)**2 + 8, 3*x**2 - 12*x + 20)
assert E(9 - (x - 2)**2, 5 + 4*x - x**2)
assert sorted(solve(x**2 - 6*x - 11)) == sorted([3 - 2*sqrt(5), 3 + 2*sqrt(5)]) and E((x - 3)**2 + 3, x**2 - 6*x + 12)
assert E((x - 3)**2 - 4, x**2 - 6*x + 5) and sorted(solve(x**2 - 6*x + 5)) == [1, 5]
Q = [
 Q("Good", [2,1], part("a", "Write x² + 6x + 2 in the form (x + a)² + b.", 2), part("b", "Hence write down the coordinates of the turning point of y = x² + 6x + 2", 1, ans="( ______ , ______ )", sp=0)),
 Q("Good", [2,1], part("a", "Write x² − 10x + 30 in the form (x − a)² + b.", 2), part("b", "Hence explain why x² − 10x + 30 is always positive.", 1, ans="", lines=1)),
 Q("Good", [2,1], stem("Write down the coordinates of the turning point of each curve."), part("a", "y = (x − 5)² + 2", 2, ans="( ______ , ______ )", sp=0),
   part("b", "y = (x + 3)² − 6", 1, ans="( ______ , ______ )", sp=0)),
 Q("Great", [4], whole("By completing the square, solve x² + 8x + 3 = 0<br>Give your answers in surd form.", 4, ans="x =", sp=3)),
 Q("Great", [3,1], part("a", "Write 2x² + 12x + 5 in the form a(x + b)² + c.", 3), part("b", "Hence write down the minimum value of 2x² + 12x + 5", 1, sp=0)),
 Q("Great", [3], whole("Work out the coordinates of the turning point of y = x² − 5x + 2", 3, ans="( ______ , ______ )", sp=2)),
 Q("Killer", [3,1,1], part("a", "Write 3x² − 12x + 20 in the form a(x − b)² + c.", 3), part("b", "Hence show that 3x² − 12x + 20 > 0 for all values of x.", 1, ans="", lines=1),
   part("c", "Write down the maximum value of " + fr("1", "3x² − 12x + 20"), 1, sp=0)),
 Q("Killer", [3,1], part("a", "Write 5 + 4x − x² in the form a − (x − b)².", 3), part("b", "Hence write down the coordinates of the maximum point of y = 5 + 4x − x²", 1, ans="( ______ , ______ )", sp=0)),
 Q("Killer", [4,2], part("a", "By completing the square, solve x² − 6x − 11 = 0<br>Give your answers in the form a ± b" + rt("5") + ".", 4, ans="x =", sp=3),
   part("b", "Use completing the square to explain why x² − 6x + 12 = 0 has no real solutions.", 2, ans="", lines=2)),
 Q("Killer", [3,2], stem("The curve y = x² + px + q has a turning point at (3, −4)."), part("a", "Work out the values of p and q.", 3, ans="p = ________ &nbsp; q =", sp=2),
   part("b", "Work out the coordinates of the points where the curve crosses the x-axis.", 2)),
]
MS = [
 (1,"(a)","(x + 3)² − 7","2","B1 (x + 3)². B1 − 7."), (1,"(b)","(−3, −7)","1","Ft their (a)."),
 (2,"(a)","(x − 5)² + 5","2","B1 (x − 5)². B1 + 5."), (2,"(b)","(x − 5)² ≥ 0, so the expression is at least 5","1",""),
 (3,"(a)","(5, 2)","2","B1 each coordinate."), (3,"(b)","(−3, −6)","1",""),
 (4,"","x = −4 ± " + rt("13"),"4","M1 (x + 4)² − 16 + 3. A1 (x + 4)² = 13. M1 x + 4 = ± " + rt("13") + ". A1 both."),
 (5,"(a)","2(x + 3)² − 13","3","M1 2(x² + 6x) + 5. M1 2[(x + 3)² − 9] + 5. A1 cao."), (5,"(b)","−13","1","Ft their c."),
 (6,"","(" + fr("5","2") + ", −" + fr("17","4") + ")","3","M1 (x − " + fr("5","2") + ")². M1 − " + fr("25","4") + " + 2. A1 oe (2.5, −4.25)."),
 (7,"(a)","3(x − 2)² + 8","3","M1 3(x² − 4x) + 20. M1 3[(x − 2)² − 4] + 20. A1 cao."), (7,"(b)","(x − 2)² ≥ 0, so value ≥ 8 > 0","1",""), (7,"(c)",fr("1","8"),"1",""),
 (8,"(a)","9 − (x − 2)²","3","M1 −(x² − 4x) + 5. M1 −[(x − 2)² − 4] + 5. A1 cao."), (8,"(b)","(2, 9)","1","Ft their (a)."),
 (9,"(a)","x = 3 ± 2" + rt("5"),"4","M1 (x − 3)² − 9 − 11. A1 (x − 3)² = 20. M1 x = 3 ± " + rt("20") + ". A1 cao."),
 (9,"(b)","(x − 3)² + 3 = 0 needs (x − 3)² = −3, impossible","2","M1 (x − 3)² + 3. A1 a square cannot be negative."),
 (10,"(a)","p = −6, q = 5","3","M1 (x − 3)² − 4. M1 expands: x² − 6x + 9 − 4. A1 both."), (10,"(b)","(1, 0) and (5, 0)","2","M1 (x − 1)(x − 5) or (x − 3)² = 4. A1 both."),
]
check(Q, MS)
