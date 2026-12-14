from qh import *
from sympy import symbols, expand
x, n, a, b = symbols("x n a b")
META = {"tier": "Higher", "num": 5, "name": "Expanding brackets", "calc": False}
assert expand(5*(2*x + 3) - 2*(3*x - 4)) == 4*x + 23
assert expand(x*(x + 7)) == x**2 + 7*x and expand((x + 3)*(x + 8)) == x**2 + 11*x + 24
assert expand((x - 6)*(x + 2)) == x**2 - 4*x - 12 and expand((x - 4)**2) == x**2 - 8*x + 16
assert expand((2*x + 5)*(3*x - 1)) == 6*x**2 + 13*x - 5 and expand((4*x - 3)**2) == 16*x**2 - 24*x + 9
assert expand((x + 3)**2 - (x - 3)**2) == 12*x
assert expand((x + 2)*(x + 3)*(x - 4)) == x**3 + x**2 - 14*x - 24
assert expand((2*x - 1)**3) == 8*x**3 - 12*x**2 + 6*x - 1
assert expand((a*x + 2)*(3*x + b)).subs({a: 2, b: -5}) == expand(6*x**2 - 4*x - 10) and expand((x + 5)*(x - 5)) == x**2 - 25
assert expand((3*x - 2)*(x + 4) - (x + 1)*(x - 3)) == 2*x**2 + 12*x - 5
assert expand(3*(n+1)**2 - 3*(n-1)**2) == 12*n
Q = [
 Q("Good", [2,1], part("a", "Expand and simplify 5(2x + 3) − 2(3x − 4)", 2), part("b", "Expand x(x + 7)", 1, sp=0)),
 Q("Good", [2,2], stem("Expand and simplify"), part("a", "(x + 3)(x + 8)", 2), part("b", "(x − 6)(x + 2)", 2)),
 Q("Good", [2,2], stem("Expand and simplify"), part("a", "(x − 4)²", 2), part("b", "(x + 5)(x − 5)", 2)),
 Q("Great", [2,2], stem("Expand and simplify"), part("a", "(2x + 5)(3x − 1)", 2), part("b", "(4x − 3)²", 2)),
 Q("Great", [4], whole("Show that (x + 3)² − (x − 3)² = 12x", 4, ans="", sp=3)),
 Q("Great", [4], whole("Expand and simplify (3x − 2)(x + 4) − (x + 1)(x − 3)", 4, sp=2)),
 Q("Killer", [4], whole("Expand and simplify (x + 2)(x + 3)(x − 4)", 4, sp=3)),
 Q("Killer", [4], whole("Expand and simplify (2x − 1)³", 4, sp=3)),
 Q("Killer", [4], stem("(ax + 2)(3x + b) ≡ 6x² − 4x − 10"), whole("Work out the values of a and b.", 4, ans="a = ________ &nbsp;&nbsp; b =", sp=3)),
 Q("Killer", [5], stem("n is an integer."), whole("Show that 3(n + 1)² − 3(n − 1)² is always a multiple of 12.", 5, ans="", sp=3)),
]
MS = [
 (1,"(a)","4x + 23","2","M1 10x + 15 − 6x + 8 (three terms correct). A1 cao."), (1,"(b)","x² + 7x","1",""),
 (2,"(a)","x² + 11x + 24","2","M1 four terms with three correct. A1 cao."), (2,"(b)","x² − 4x − 12","2","M1 four terms with three correct. A1 cao."),
 (3,"(a)","x² − 8x + 16","2","M1 (x − 4)(x − 4) with four terms. A1 cao."), (3,"(b)","x² − 25","2","M1 four terms. A1 cao."),
 (4,"(a)","6x² + 13x − 5","2","M1 four terms with three correct. A1 cao."), (4,"(b)","16x² − 24x + 9","2","M1 four terms with three correct. A1 cao."),
 (5,"","Shown","4","M1 x² + 6x + 9. M1 x² − 6x + 9. M1 subtraction with brackets. A1 12x shown."),
 (6,"","2x² + 12x − 5","4","M1 3x² + 12x − 2x − 8. A1 3x² + 10x − 8. M1 − (x² − 2x − 3). A1 cao."),
 (7,"","x³ + x² − 14x − 24","4","M1 two brackets expanded (e.g. x² + 5x + 6). M1 six terms from the third bracket. A1 four terms with at least two correct. A1 cao."),
 (8,"","8x³ − 12x² + 6x − 1","4","M1 (2x − 1)² = 4x² − 4x + 1. M1 multiplied by (2x − 1). A1 six terms. A1 cao."),
 (9,"","a = 2, b = −5","4","M1 3a = 6. A1 a = 2. M1 2b = −10. A1 b = −5. (Check: ab + 6 = −4.)"),
 (10,"","12n, a multiple of 12","5","M1 (n + 1)² = n² + 2n + 1. M1 (n − 1)² = n² − 2n + 1. M1 × 3 and subtract. A1 12n. A1 conclusion: 12 × an integer."),
]
check(Q, MS)
