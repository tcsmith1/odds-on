from qh import *
from sympy import symbols, expand, factor, solve
x, y, a, b = symbols("x y a b")
META = {"tier": "Foundation", "part": "Part 2", "num": 35, "name": "Expanding & factorising", "calc": False,
        "route": "Single brackets: Q1 → <b>Good</b>, Q4 → <b>Great</b>, Q7–8 → <b>Killer</b>. &nbsp; Double brackets: Q2–3 → <b>Good</b>, Q5–6 → <b>Great</b>, Q9–10 → <b>Killer</b>"}
E = lambda p, q: expand(p - q) == 0
assert E(4*(x + 3), 4*x + 12) and E(5*(2*y - 1), 10*y - 5) and E(x*(x + 6), x**2 + 6*x) and str(factor(6*x + 9)) == "3*(2*x + 3)" and factor(x**2 - 7*x) == x*(x - 7)
assert E((x + 4)*(x + 2), x**2 + 6*x + 8) and E((x + 5)*(x - 3), x**2 + 2*x - 15) and E((x - 6)*(x - 1), x**2 - 7*x + 6)
assert E(3*(x + 5) + 2*(x - 4), 5*x + 7) and E(6*(2*a + 1) - 4*(a + 3), 8*a - 6) and factor(12*x**2 + 8*x) == 4*x*(3*x + 2)
assert factor(x**2 + 9*x + 20) == (x + 4)*(x + 5) and factor(x**2 - 3*x - 10) == (x - 5)*(x + 2) and sorted(solve(x**2 + 2*x - 15)) == [-5, 3]
assert E(5*(3*x - 2), 15*x - 10) and E(2*5 + 2*(3*x - 2), 6*x + 6) and solve(6*x + 6 - 36) == [5]
assert E(4*(3*x + 2) - 3*(2*x + 1), 6*x + 5) and factor(15*a**2*b - 10*a*b**2) == 5*a*b*(3*a - 2*b)
assert E((x + 5)*(x - 5), x**2 - 25) and factor(x**2 - 49) == (x - 7)*(x + 7) and sorted(solve(x**2 - 7*x + 12)) == [3, 4]
assert E((x + 3)**2, x**2 + 6*x + 9) and 5 + 3 == 8
Q = [
 Q("Good", [1,1,1,1,1], part("a", "Expand 4(x + 3)", 1, sp=0), part("b", "Expand 5(2y − 1)", 1, sp=0), part("c", "Expand x(x + 6)", 1, sp=0),
   part("d", "Factorise 6x + 9", 1, sp=0), part("e", "Factorise x² − 7x", 1, sp=0)),
 Q("Good", [2,2], stem("Expand and simplify"), part("a", "(x + 4)(x + 2)", 2), part("b", "(x + 5)(x − 3)", 2)),
 Q("Good", [2], whole("Expand and simplify (x − 6)(x − 1)", 2, sp=1)),
 Q("Great", [2,2,2], part("a", "Expand and simplify 3(x + 5) + 2(x − 4)", 2), part("b", "Expand and simplify 6(2a + 1) − 4(a + 3)", 2), part("c", "Factorise fully 12x² + 8x", 2)),
 Q("Great", [2,2], stem("Factorise"), part("a", "x² + 9x + 20", 2), part("b", "x² − 3x − 10", 2)),
 Q("Great", [2], whole("Solve x² + 2x − 15 = 0", 2, ans="x = ________ or x =", sp=2)),
 Q("Killer", [1,2,1], stem("A rectangle is 5 cm wide and (3x − 2) cm long."), part("a", "Write an expression for its area. Expand the brackets.", 1, sp=0),
   part("b", "Write an expression for its perimeter. Simplify your answer.", 2), part("c", "The perimeter is 36 cm. Work out x.", 1, ans="x =", sp=0)),
 Q("Killer", [2,2], part("a", "Show that 4(3x + 2) − 3(2x + 1) = 6x + 5", 2, ans="", sp=2), part("b", "Factorise fully 15a²b − 10ab²", 2)),
 Q("Killer", [2,1,2], part("a", "Show that (x + 5)(x − 5) = x² − 25", 2, ans="", sp=2), part("b", "Factorise x² − 49", 1, sp=0), part("c", "Solve x² − 7x + 12 = 0", 2, ans="x = ________ or x =")),
 Q("Killer", [2,2], stem("A square has sides of length (x + 3) cm."), part("a", "Show that its area is (x² + 6x + 9) cm².", 2, ans="", sp=2),
   part("b", "The area of the square is 64 cm². Work out the value of x.", 2, ans="x =")),
]
MS = [
 (1,"(a)","4x + 12","1",""), (1,"(b)","10y − 5","1",""), (1,"(c)","x² + 6x","1",""), (1,"(d)","3(2x + 3)","1",""), (1,"(e)","x(x − 7)","1",""),
 (2,"(a)","x² + 6x + 8","2","M1 four terms with three correct. A1 cao."), (2,"(b)","x² + 2x − 15","2","M1 four terms with three correct. A1 cao."),
 (3,"","x² − 7x + 6","2","M1 four terms with three correct. A1 cao."),
 (4,"(a)","5x + 7","2","M1 3x + 15 + 2x − 8. A1 cao."), (4,"(b)","8a − 6","2","M1 12a + 6 − 4a − 12. A1 cao."), (4,"(c)","4x(3x + 2)","2","B2 cao. B1 partly factorised, e.g. 2x(6x + 4)."),
 (5,"(a)","(x + 4)(x + 5)","2","B2 cao. B1 brackets that give two correct terms."), (5,"(b)","(x − 5)(x + 2)","2","B2 cao. B1 brackets that give two correct terms."),
 (6,"","x = 3 or x = −5","2","M1 (x + 5)(x − 3). A1 both."),
 (7,"(a)","15x − 10","1",""), (7,"(b)","6x + 6","2","M1 2 × 5 + 2(3x − 2). A1 cao."), (7,"(c)","x = 5","1","Ft their (b)."),
 (8,"(a)","Shown","2","M1 12x + 8 − 6x − 3. A1 = 6x + 5."), (8,"(b)","5ab(3a − 2b)","2","B2 cao. B1 partly factorised."),
 (9,"(a)","Shown","2","M1 x² − 5x + 5x − 25. A1 = x² − 25."), (9,"(b)","(x + 7)(x − 7)","1",""), (9,"(c)","x = 3 or x = 4","2","M1 (x − 3)(x − 4). A1 both."),
 (10,"(a)","Shown","2","M1 (x + 3)(x + 3) with four terms. A1 x² + 6x + 9."), (10,"(b)","x = 5","2","M1 x + 3 = 8 (or x² + 6x − 55 = 0). A1 cao."),
]
check(Q, MS)
