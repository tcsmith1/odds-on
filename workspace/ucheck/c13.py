from qh import *
from sympy import symbols, expand, solve, Rational as R
import ufigs; ufigs.u13_sk()
x = symbols("x")
META = {"tier": "Higher", "num": 13, "name": "Recognising graph shapes", "calc": False}
ys = [v**2 - 2*v - 3 for v in range(-2, 5)]; assert ys == [5, 0, -3, -4, -3, 0, 5]
assert sorted(solve((x + 4)*(x - 2))) == [-4, 2] and (0 + 4)*(0 - 2) == -8
assert sorted(solve(x**2 - 6*x + 5)) == [1, 5] and 3**2 - 18 + 5 == -4
assert sorted(solve(x*(x - 1)*(x + 4))) == [-4, 0, 1] and 2*1*6 == 12
assert 3*4**2 == 48 and 3*4**3 == 192
assert expand(-2*(x + 2)*(x - 5)) == -2*x**2 + 6*x + 20
assert expand((x - 2)**2 - 9) == x**2 - 4*x - 5 and sorted(solve(x**2 - 4*x - 5)) == [-1, 5]
assert sorted(solve(1/x - x)) == [-1, 1]
Q = [
 Q("Good", [4], stem("Here are four sketch graphs."), img("u13_sk", 170),
   whole("Match each equation to its graph.<br>y = 4 − x² &nbsp;&nbsp;&nbsp; y = 2<sup>x</sup> &nbsp;&nbsp;&nbsp; y = −x³ &nbsp;&nbsp;&nbsp; y = 2x − 1", 4, ans="", sp=0),
   T(["Equation","y = 4 − x²","y = 2<sup>x</sup>","y = −x³","y = 2x − 1"],["Graph","","","",""], w=[100,100,100,100,100])),
 Q("Good", [1,1,1], stem("Write down the type of graph each equation gives."), part("a", f"y = {fr(5,'x')}", 1, sp=0), part("b", "y = x² − 3x", 1, sp=0), part("c", "y = 7 − x", 1, sp=0)),
 Q("Good", [2,1,1], stem("Here is a table of values for y = x² − 2x − 3"),
   T(["x","−2","−1","0","1","2","3","4"],["y","5","","−3","","","0",""], w=[50,50,50,50,50,50,50,50]),
   part("a", "Complete the table.", 2, ans="", sp=0), part("b", "Write down the solutions of x² − 2x − 3 = 0", 1, sp=0),
   part("c", "Write down the coordinates of the turning point of y = x² − 2x − 3", 1, sp=0)),
 Q("Great", [2,1,1], stem("y = (x + 4)(x − 2)"), part("a", "Write down the coordinates of the points where the graph crosses the x-axis.", 2),
   part("b", "Write down the coordinates of the point where it crosses the y-axis.", 1, sp=0), part("c", "Work out the x-coordinate of the turning point.", 1, sp=0)),
 Q("Great", [2,2], stem("y = x² − 6x + 5"), part("a", "Factorise x² − 6x + 5 and hence write down the roots.", 2), part("b", "Work out the coordinates of the turning point.", 2)),
 Q("Great", [2,1,1], stem("y = x(x − 1)(x + 4)"), part("a", "Write down the x-coordinates of the points where the graph crosses the x-axis.", 2, sp=0),
   part("b", "Write down where the graph crosses the y-axis.", 1, sp=0), part("c", "Does the point (2, 12) lie on the graph? Show how you decide.", 1, lines=1)),
 Q("Killer", [3,1], stem("The graph of y = ab<sup>x</sup> passes through (0, 3) and (2, 48)."), part("a", "Work out the values of a and b.", 3, ans="a = ________ &nbsp; b =", sp=2),
   part("b", "Work out the value of y when x = 3.", 1, sp=0)),
 Q("Killer", [4], stem("A quadratic graph crosses the x-axis at −2 and 5, and crosses the y-axis at 20."),
   whole("Find the equation of the graph in the form y = ax² + bx + c", 4, sp=3)),
 Q("Killer", [2,2], stem("The graph of y = x² + bx + c has a turning point at (2, −9)."), part("a", "Work out the values of b and c.", 2, ans="b = ________ &nbsp; c =", sp=2),
   part("b", "Work out where the graph crosses the x-axis.", 2)),
 Q("Killer", [3,2], part("a", f"Work out the coordinates of the points where y = {fr(1,'x')} meets y = x", 3, sp=2),
   part("b", f"Write down the equations of the two asymptotes of y = {fr(1,'x')}", 2, ans="")),
]
MS = [
 (1,"","y = 4 − x²: C. y = 2<sup>x</sup>: B. y = −x³: A. y = 2x − 1: D","4","B1 each."),
 (2,"(a)","Reciprocal","1",""), (2,"(b)","Quadratic","1",""), (2,"(c)","Straight line (linear)","1",""),
 (3,"(a)","0, −4, −3, 5","2","B2 all four correct. B1 two or three correct."), (3,"(b)","x = −1 and x = 3","1",""), (3,"(c)","(1, −4)","1",""),
 (4,"(a)","(−4, 0) and (2, 0)","2","B1 each."), (4,"(b)","(0, −8)","1",""), (4,"(c)","−1","1","Halfway between the roots."),
 (5,"(a)","(x − 1)(x − 5): roots 1 and 5","2","B1 factorisation. B1 roots."), (5,"(b)","(3, −4)","2","M1 x = 3 (halfway). A1 y = −4."),
 (6,"(a)","0, 1 and −4","2","B1 two correct. B1 all three."), (6,"(b)","(0, 0)","1",""), (6,"(c)","Yes: 2 × 1 × 6 = 12","1",""),
 (7,"(a)","a = 3, b = 4","3","B1 a = 3. M1 3b² = 48. A1 b = 4."), (7,"(b)","192","1","Ft 3 × their b³."),
 (8,"","y = −2x² + 6x + 20","4","M1 y = k(x + 2)(x − 5). M1 −10k = 20. A1 k = −2. A1 cao."),
 (9,"(a)","b = −4, c = −5","2","M1 (x − 2)² − 9 expanded. A1 both."), (9,"(b)","x = 5 and x = −1","2","M1 (x − 2)² = 9 or (x − 5)(x + 1). A1 both."),
 (10,"(a)","(1, 1) and (−1, −1)","3",f"M1 {fr(1,'x')} = x. M1 x² = 1. A1 both points."), (10,"(b)","x = 0 and y = 0","2","B1 each."),
]
check(Q, MS)
