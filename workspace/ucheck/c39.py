from qh import *
from sympy import symbols, solve, Eq, Rational as R
x, y, m, c = symbols("x y m c")
META = {"tier": "Higher", "part": "Part 2", "num": 39, "name": "Simultaneous equations", "calc": False}
S = lambda *e: solve(e, (x, y), dict=True)
assert S(3*x + y - 11, x - y - 1) == [{x: 3, y: 2}] and S(2*x + 3*y - 13, 2*x + y - 7) == [{x: 2, y: 3}]
assert S(5*x + 2*y - 16, 3*x - 4*y - 20) == [{x: 4, y: -2}] and S(4*x + 3*y - 6, 3*x + 2*y - 5) == [{x: 3, y: -2}]
assert S(3*x + 2*y - R("36.5"), 2*x + 5*y - R("44.5")) == [{x: R("8.5"), y: R("5.5")}]
assert S(y - (2*x - 1), 3*x + 2*y - 19) == [{x: 3, y: 5}]
assert sorted([(d[x], d[y]) for d in S(y - (x**2 - 3), y - 2*x)]) == [(-1, -2), (3, 6)]
assert sorted([(d[x], d[y]) for d in S(x**2 + y**2 - 25, y - (x + 1))]) == [(-4, -3), (3, 4)]
assert solve((m + c - 5, 3*m + c - 11), (m, c)) == {m: 3, c: 2} and solve(3*x + 2) == [R(-2, 3)]
assert solve(x**2 - 3*x - 1 - (3*x - 10)) == [3] and 3*3 - 10 == -1
Q = [
 Q("Good", [3], whole("Solve the simultaneous equations<br>3x + y = 11<br>x − y = 1", 3, ans="x = ________ &nbsp; y =", sp=2)),
 Q("Good", [3], whole("Solve the simultaneous equations<br>2x + 3y = 13<br>2x + y = 7", 3, ans="x = ________ &nbsp; y =", sp=2)),
 Q("Good", [4], whole("Solve the simultaneous equations<br>5x + 2y = 16<br>3x − 4y = 20", 4, ans="x = ________ &nbsp; y =", sp=3)),
 Q("Great", [4], whole("Solve the simultaneous equations<br>4x + 3y = 6<br>3x + 2y = 5", 4, ans="x = ________ &nbsp; y =", sp=3)),
 Q("Great", [4], stem("3 adult tickets and 2 child tickets cost £36.50", "2 adult tickets and 5 child tickets cost £44.50"),
   whole("Work out the cost of one adult ticket and the cost of one child ticket.", 4, ans="adult £________ &nbsp; child £", sp=3)),
 Q("Great", [3], whole("Solve the simultaneous equations<br>y = 2x − 1<br>3x + 2y = 19", 3, ans="x = ________ &nbsp; y =", sp=2)),
 Q("Killer", [5], whole("Solve the simultaneous equations<br>y = x² − 3<br>y = 2x", 5, ans="", sp=3)),
 Q("Killer", [5], whole("Solve the simultaneous equations<br>x² + y² = 25<br>y = x + 1", 5, ans="", sp=3)),
 Q("Killer", [4,1], stem("The straight line y = mx + c passes through the points (1, 5) and (3, 11)."),
   part("a", "Use simultaneous equations to work out the values of m and c.", 4, ans="m = ________ &nbsp; c =", sp=2),
   part("b", "Work out the coordinates of the point where the line crosses the x-axis.", 1, ans="( ______ , ______ )", sp=1)),
 Q("Killer", [4], whole("Show that the line y = 3x − 10 meets the curve y = x² − 3x − 1 at exactly one point.<br>Give the coordinates of this point.", 4, ans="( ______ , ______ )", sp=3)),
]
MS = [
 (1,"","x = 3, y = 2","3","M1 adds to eliminate y: 4x = 12. A1 x = 3. A1 y = 2."),
 (2,"","x = 2, y = 3","3","M1 subtracts: 2y = 6. A1 y = 3. A1 x = 2."),
 (3,"","x = 4, y = −2","4","M1 scales to match a coefficient, e.g. 10x + 4y = 32. M1 eliminates: 13x = 52. A1 x = 4. A1 y = −2."),
 (4,"","x = 3, y = −2","4","M1 scales both, e.g. 8x + 6y = 12 and 9x + 6y = 15. M1 eliminates. A1 x = 3. A1 y = −2."),
 (5,"","Adult £8.50, child £5.50","4","M1 3a + 2c = 36.5 and 2a + 5c = 44.5. M1 correct elimination. A1 one value. A1 both."),
 (6,"","x = 3, y = 5","3","M1 substitutes: 3x + 2(2x − 1) = 19. A1 x = 3. A1 y = 5."),
 (7,"","x = 3, y = 6 and x = −1, y = −2","5","M1 x² − 3 = 2x. M1 x² − 2x − 3 = 0. M1 (x − 3)(x + 1). A1 x values. A1 matching y values."),
 (8,"","x = 3, y = 4 and x = −4, y = −3","5","M1 x² + (x + 1)² = 25. M1 2x² + 2x − 24 = 0. M1 (x − 3)(x + 4). A1 x values. A1 matching y values."),
 (9,"(a)","m = 3, c = 2","4","M1 m + c = 5. M1 3m + c = 11. A1 m = 3. A1 c = 2."), (9,"(b)","(−" + fr("2","3") + ", 0)","1","Ft their m and c."),
 (10,"","(3, −1)","4","M1 x² − 3x − 1 = 3x − 10. M1 x² − 6x + 9 = 0. A1 (x − 3)² = 0, one repeated root, so exactly one point. A1 (3, −1)."),
]
check(Q, MS)
