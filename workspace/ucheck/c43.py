from qh import *
from fractions import Fraction as Fr
META = {"tier": "Higher", "part": "Part 2", "num": 43, "name": "Parallel & perpendicular lines", "calc": False}
grad = lambda a, b: Fr(b[1] - a[1], b[0] - a[0])
assert -1/Fr(3) == Fr(-1, 3) and -1/Fr(-4) == Fr(1, 4)
assert 2*0 + 5 == 5 and -1*3 + 5 == 2
m = Fr(-1, 2); c = 1 - m*4; assert c == 3 and -c/m == 6
assert grad((1, 2), (5, 10)) == 2 and -1 - 2*2 == -5
assert Fr(-3, 2)*Fr(2, 3) == -1
A, B = (-2, 1), (4, 5); M = ((A[0] + B[0])/2, (A[1] + B[1])/2); assert M == (1, 3) and grad(A, B) == Fr(2, 3)
assert 3*1 + 2*3 == 9
assert Fr(4, 3)*Fr(-3, 4) == -1 and 3*3 + 4*4 == 25 and Fr(25, 3)*3 == 25
assert grad((0, -2), (3, 4)) == 2 and 0 - Fr(-1, 2)*6 == 3
P, Qp, R = (1, 3), (5, 1), (7, 5); assert grad(P, Qp)*grad(Qp, R) == -1
d2 = lambda a, b: (a[0] - b[0])**2 + (a[1] - b[1])**2; assert d2(P, Qp) == 20 and d2(Qp, R) == 20 and Fr(1, 2)*20 == 10
F = fr
Q = [
 Q("Good", [1,1,1,1], stem("Write down the gradient of"),
   part("a", "a line parallel to y = 3x − 2", 1, sp=0), part("b", "a line perpendicular to y = 3x − 2", 1, sp=0),
   part("c", "a line perpendicular to y = −4x + 1", 1, sp=0), part("d", "a line parallel to 2y = 6x + 5", 1, sp=0)),
 Q("Good", [2,2], part("a", "Find the equation of the line that is parallel to y = 2x + 1 and passes through (0, 5).", 2, ans="y ="),
   part("b", "Find the equation of the line that is parallel to y = −x + 4 and passes through (3, 2).", 2, ans="y =")),
 Q("Good", [3], stem("Here are five lines."),
   T(["A", "y = 4x + 1"], ["B", "2y = 8x − 3"], ["C", "y = 1 − 4x"], ["D", "y − 4x = 7"], ["E", "4y = 8 − x"], w=[40, 160], hr=False),
   whole("Which lines are parallel to line A? Which line is perpendicular to line A?", 3, ans="parallel ________ &nbsp; perpendicular", sp=1)),
 Q("Great", [3,1], stem("Line L has equation y = 2x + 3"), part("a", "Find the equation of the line perpendicular to L that passes through (4, 1).", 3, ans="y ="),
   part("b", "Work out where your line from (a) crosses the x-axis.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Great", [1,2], stem("A is the point (1, 2). B is the point (5, 10)."), part("a", "Work out the gradient of AB.", 1, sp=0),
   part("b", "Find the equation of the line parallel to AB that passes through (2, −1).", 2, ans="y =")),
 Q("Great", [3], whole("Show that the lines 3x + 2y = 6 and 2x − 3y = 12 are perpendicular.", 3, ans="", sp=2)),
 Q("Killer", [5], whole("A is the point (−2, 1). B is the point (4, 5).<br>Find the equation of the perpendicular bisector of AB. Give your answer in the form ax + by = c, where a, b and c are integers.", 5, sp=3)),
 Q("Killer", [3,1], stem("The point P(3, 4) lies on the circle x² + y² = 25"), part("a", "Find the equation of the tangent to the circle at P.", 3),
   part("b", "The tangent crosses the x-axis at Q. Work out the coordinates of Q.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Killer", [4], stem("Line L<sub>1</sub> passes through (0, −2) and (3, 4).", "Line L<sub>2</sub> is perpendicular to L<sub>1</sub> and passes through (6, 0)."),
   whole("Work out the coordinates of the point where L<sub>2</sub> crosses the y-axis.", 4, ans="( ______ , ______ )", sp=3)),
 Q("Killer", [4,2], stem("P is the point (1, 3), Q is (5, 1) and R is (7, 5)."), part("a", "Show that triangle PQR has a right angle at Q.", 4, ans="", sp=2),
   part("b", "Work out the area of triangle PQR.", 2)),
]
MS = [
 (1,"(a)","3","1",""), (1,"(b)","−" + F("1","3"),"1",""), (1,"(c)",F("1","4"),"1",""), (1,"(d)","3","1",""),
 (2,"(a)","y = 2x + 5","2","B1 gradient 2. B1 + 5."), (2,"(b)","y = −x + 5","2","M1 2 = −3 + c. A1 cao."),
 (3,"","Parallel: B and D. Perpendicular: E","3","B1 B. B1 D (no C). B1 E."),
 (4,"(a)","y = −" + F("1","2") + "x + 3","3","B1 gradient −" + F("1","2") + ". M1 1 = −" + F("1","2") + " × 4 + c. A1 oe."), (4,"(b)","(6, 0)","1","Ft their (a)."),
 (5,"(a)","2","1",""), (5,"(b)","y = 2x − 5","2","M1 −1 = 2 × 2 + c. A1 cao."),
 (6,"","Shown","3","M1 rearranges one: y = −" + F("3","2") + "x + 3 or y = " + F("2","3") + "x − 4. A1 both gradients. A1 product −1, so perpendicular."),
 (7,"","3x + 2y = 9","5","M1 midpoint (1, 3). M1 gradient AB = " + F("2","3") + ". M1 perpendicular gradient −" + F("3","2") + ". M1 3 = −" + F("3","2") + " × 1 + c. A1 oe with integers."),
 (8,"(a)","3x + 4y = 25 (y = −" + F("3","4") + "x + " + F("25","4") + ")","3","M1 gradient OP = " + F("4","3") + ". M1 tangent gradient −" + F("3","4") + " and substitutes P. A1 oe."),
 (8,"(b)","(" + F("25","3") + ", 0)","1","Ft their (a)."),
 (9,"","(0, 3)","4","M1 gradient L<sub>1</sub> = 2. M1 gradient L<sub>2</sub> = −" + F("1","2") + ". M1 0 = −" + F("1","2") + " × 6 + c. A1 cao."),
 (10,"(a)","Shown","4","M1 gradient PQ = −" + F("1","2") + ". M1 gradient QR = 2. M1 product = −1. A1 so PQ ⟂ QR: right angle at Q."),
 (10,"(b)","10","2","M1 PQ = QR = " + rt("20") + " or ½ × " + rt("20") + " × " + rt("20") + ". A1 cao."),
]
check(Q, MS)
