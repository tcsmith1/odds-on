from qh import *
import ufigs; ufigs.f27_grid()
META = {"tier": "Foundation", "num": 27, "name": "Coordinates & midpoints", "calc": False}
mid = lambda p, q: ((p[0]+q[0])/2, (p[1]+q[1])/2)
assert mid((3,2),(1,-4)) == (2,-1) and mid((2,4),(6,8)) == (4,6) and mid((-1,3),(5,-7)) == (2,-2)
assert mid((1,1),(5,5)) == (3,3) and 4*4 == 16 and mid((-3,5),(7,-1)) == (2,2) and (2*4-1, 2*5-3) == (7,7)
assert (0+6-4, 0+4-1) == (2,3) and (2*5-8, 2*7-3) == (2,11)
assert 6*4 == 24 and mid((-2,1),(4,5)) == (1,3)
assert (2+(10-2)/4, 1+(5-1)/4) == (4,2) and mid((0,0),(4,0)) == (2,0)
G = 230
Q = [
 Q("Good", [1,1,1,1], img("f27_grid", G), stem("Write down the coordinates of"), part("a", "A", 1, ans="( ______ , ______ )", sp=0), part("b", "B", 1, ans="( ______ , ______ )", sp=0), part("c", "C", 1, ans="( ______ , ______ )", sp=0), part("d", "D", 1, ans="( ______ , ______ )", sp=0)),
 Q("Good", [2,1], stem("Here is the grid from question 1 again."), img("f27_grid", G), part("a", "Plot the points E (−3, 1) and F (4, −2) on the grid.", 2, ans="", sp=0), part("b", "Work out the coordinates of the midpoint of AD.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Good", [2,2], stem("Work out the coordinates of the midpoint of the line joining"), part("a", "(2, 4) and (6, 8)", 2, ans="( ______ , ______ )"), part("b", "(−1, 3) and (5, −7)", 2, ans="( ______ , ______ )")),
 Q("Great", [1,1,1,1], stem("ABCD is a square. A is (1, 1), B is (5, 1) and C is (5, 5)."), part("a", "Write down the coordinates of D.", 1, ans="( ______ , ______ )", sp=0), part("b", "Write down the coordinates of the midpoint of AC.", 1, ans="( ______ , ______ )", sp=0),
   part("c", "Work out the perimeter of the square.", 1, sp=0), part("d", "Work out the area of the square.", 1, sp=0)),
 Q("Great", [2,2], part("a", "Work out the midpoint of (−3, 5) and (7, −1).", 2, ans="( ______ , ______ )"), part("b", "M (4, 5) is the midpoint of PQ. P is (1, 3). Work out the coordinates of Q.", 2, ans="( ______ , ______ )")),
 Q("Great", [2,1,1], part("a", "Which of these points lie on the line x = 3?<br>(3, 0) &nbsp;&nbsp; (0, 3) &nbsp;&nbsp; (3, 5) &nbsp;&nbsp; (−3, 3)", 2, sp=0), part("b", "Write down the point that lies on both x = 3 and y = −2", 1, ans="( ______ , ______ )", sp=0),
   part("c", "Write down the equation of the line through (−2, 4) and (5, 4).", 1, sp=0)),
 Q("Killer", [4], stem("ABCD is a parallelogram. A is (0, 0), B is (4, 1) and C is (6, 4)."), whole("Work out the coordinates of D.", 4, ans="( ______ , ______ )", sp=3)),
 Q("Killer", [4], stem("The midpoint of the line joining (a, 3) and (8, b) is (5, 7)."), whole("Work out the values of a and b.", 4, ans="a = ______ &nbsp; b =", sp=3)),
 Q("Killer", [2,1,1], stem("A rectangle has three of its vertices at (−2, 1), (4, 1) and (4, 5)."), part("a", "Work out the area of the rectangle.", 2), part("b", "Write down the coordinates of the fourth vertex.", 1, ans="( ______ , ______ )", sp=0),
   part("c", "Work out the coordinates of the point where the diagonals cross.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Killer", [4,1], part("a", "A is (2, 1) and B is (10, 5). Point C lies on AB, one quarter of the way from A to B. Work out the coordinates of C.", 4, ans="( ______ , ______ )", sp=3),
   part("b", "P is (0, 0), Q is (4, 0) and R is (2, 5). Explain why triangle PQR is isosceles.", 1, ans="", lines=1)),
]
MS = [
 (1,"(a)","(3, 2)","1",""), (1,"(b)","(−2, 4)","1",""), (1,"(c)","(−4, −3)","1",""), (1,"(d)","(1, −4)","1",""),
 (2,"(a)","E and F plotted correctly","2","B1 each."), (2,"(b)","(2, −1)","1",""),
 (3,"(a)","(4, 6)","2","M1 (2 + 6)/2 or (4 + 8)/2. A1 cao."), (3,"(b)","(2, −2)","2","M1 one coordinate correct. A1 cao."),
 (4,"(a)","(1, 5)","1",""), (4,"(b)","(3, 3)","1",""), (4,"(c)","16","1",""), (4,"(d)","16","1",""),
 (5,"(a)","(2, 2)","2","M1 one coordinate correct. A1 cao."), (5,"(b)","(7, 7)","2","M1 a step of +3 and +2 from P to M. A1 cao."),
 (6,"(a)","(3, 0) and (3, 5)","2","B1 one correct with no wrong ones."), (6,"(b)","(3, −2)","1",""), (6,"(c)","y = 4","1",""),
 (7,"","(2, 3)","4","M1 the step from B to C is +2 across, +3 up. M1 apply the same step from A. A1 2. A1 3."),
 (8,"","a = 2, b = 11","4","M1 (a + 8)/2 = 5. A1 a = 2. M1 (3 + b)/2 = 7. A1 b = 11."),
 (9,"(a)","24","2","M1 6 × 4. A1 cao."), (9,"(b)","(−2, 5)","1",""), (9,"(c)","(1, 3)","1",""),
 (10,"(a)","(4, 2)","4","M1 the step from A to B is +8 across, +4 up. M1 a quarter of the step is +2, +1. M1 adding to A. A1 cao."),
 (10,"(b)","R is directly above the midpoint of PQ, (2, 0), so PR = QR","1",""),
]
check(Q, MS)
