from qh import *
from sympy import symbols, simplify, factor, solve, Rational as R
x, y = symbols("x y")
META = {"tier": "Higher", "part": "Part 2", "num": 32, "name": "Algebraic fractions", "calc": False}
eq = lambda a, b: simplify(a - b) == 0
assert eq((4*x + 12)/8, (x + 3)/2) and eq((x**2 + 5*x)/x, x + 5) and eq(6*x**2*y/(9*x*y**2), 2*x/(3*y))
assert eq(x/3 + x/5, 8*x/15) and eq((x + 2)/4 - (x - 1)/3, (10 - x)/12)
assert solve((x + 1)/2 + (x + 4)/3 - 6) == [5]
assert eq((x**2 + 7*x + 12)/(x**2 - 9), (x + 4)/(x - 3))
assert eq(3/(x + 2) - 2/(x - 1), (x - 7)/((x + 2)*(x - 1)))
assert solve((2*x + 1)/(x - 2) - 3) == [7]
assert eq((2*x**2 + 5*x - 3)/(4*x**2 - 1), (x + 3)/(2*x + 1))
assert eq(1/(x - 2) - 1/(x + 2), 4/(x**2 - 4))
assert sorted(solve(6/(x + 3) + 2/(x - 1) - 2)) == [-1, 3]
assert eq((x**2 - 16)/(x**2 + x - 12) / ((x - 4)/(2*x - 6)), 2)
F = fr
Q = [
 Q("Good", [2,1,1], stem("Simplify fully"), part("a", F("4x + 12", "8"), 2), part("b", F("x² + 5x", "x"), 1, sp=0), part("c", F("6x²y", "9xy²"), 1, sp=0)),
 Q("Good", [2,3], stem("Write each as a single fraction in its simplest form."), part("a", F("x", "3") + " + " + F("x", "5"), 2),
   part("b", F("x + 2", "4") + " − " + F("x − 1", "3"), 3)),
 Q("Good", [3], whole("Solve &nbsp; " + F("x + 1", "2") + " + " + F("x + 4", "3") + " = 6", 3, ans="x =", sp=2)),
 Q("Great", [3], whole("Simplify fully &nbsp; " + F("x² + 7x + 12", "x² − 9"), 3, sp=2)),
 Q("Great", [4], whole("Write &nbsp; " + F("3", "x + 2") + " − " + F("2", "x − 1") + " &nbsp; as a single fraction in its simplest form.", 4, sp=2)),
 Q("Great", [3], whole("Solve &nbsp; " + F("2x + 1", "x − 2") + " = 3", 3, ans="x =", sp=2)),
 Q("Killer", [4], whole("Simplify fully &nbsp; " + F("2x² + 5x − 3", "4x² − 1"), 4, sp=3)),
 Q("Killer", [4], whole("Show that &nbsp; " + F("1", "x − 2") + " − " + F("1", "x + 2") + " &nbsp; can be written as &nbsp; " + F("4", "x² − 4"), 4, ans="", sp=3)),
 Q("Killer", [5], whole("Solve &nbsp; " + F("6", "x + 3") + " + " + F("2", "x − 1") + " = 2", 5, ans="x =", sp=3)),
 Q("Killer", [5], whole("Simplify fully &nbsp; " + F("x² − 16", "x² + x − 12") + " ÷ " + F("x − 4", "2x − 6"), 5, sp=3)),
]
MS = [
 (1,"(a)",F("x + 3","2"),"2","M1 4(x + 3) seen. A1 cao."), (1,"(b)","x + 5","1",""), (1,"(c)",F("2x","3y"),"1",""),
 (2,"(a)",F("8x","15"),"2","M1 common denominator 15 with one numerator correct. A1 cao."),
 (2,"(b)",F("10 − x","12"),"3","M1 3(x + 2) and 4(x − 1) over 12. M1 3x + 6 − 4x + 4 (sign of +4 correct). A1 oe."),
 (3,"","x = 5","3","M1 3(x + 1) + 2(x + 4) = 36. M1 5x + 11 = 36. A1 cao."),
 (4,"",F("x + 4","x − 3"),"3","B1 (x + 3)(x + 4). B1 (x + 3)(x − 3). A1 cao."),
 (5,"",F("x − 7","(x + 2)(x − 1)"),"4","M1 common denominator (x + 2)(x − 1). M1 3(x − 1) − 2(x + 2). A1 x − 7 numerator. A1 cao (denominator may be expanded: x² + x − 2)."),
 (6,"","x = 7","3","M1 2x + 1 = 3(x − 2). M1 2x + 1 = 3x − 6. A1 cao."),
 (7,"",F("x + 3","2x + 1"),"4","M1 (2x − 1)(x + 3). M1 (2x − 1)(2x + 1). M1 cancels common factor. A1 cao."),
 (8,"","Shown","4","M1 common denominator (x − 2)(x + 2). M1 (x + 2) − (x − 2). A1 numerator 4. A1 (x − 2)(x + 2) = x² − 4 shown."),
 (9,"","x = 3 or x = −1","5","M1 6(x − 1) + 2(x + 3) = 2(x + 3)(x − 1). M1 8x = 2x² + 4x − 6. A1 x² − 2x − 3 = 0 oe. M1 (x − 3)(x + 1). A1 both."),
 (10,"","2","5","B1 (x − 4)(x + 4). B1 (x + 4)(x − 3). B1 2(x − 3). M1 inverts and multiplies. A1 cao."),
]
check(Q, MS)
