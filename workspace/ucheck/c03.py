from qh import *
from fractions import Fraction as F
import ufigs; ufigs.u03_line()
META = {"tier": "Higher", "num": 3, "name": "Straight-line graphs: y = mx + c", "calc": False}
assert -2*5 + 3 == -7
assert F(13 - 1, 4 + 2) == 2 and ((-2 + 4)/2, (1 + 13)/2) == (1, 7) and 2*2 + 5 == 9
assert F(11 - 7, 5 - 3) == 2 and 7 - 2*3 == 1 and F(-1, 2) == -0.5
assert -2 + 0 and (2*0 + 4) == 4 and F(-4, 2) == -2
assert 5 - 3*2 == -1 and 3*5 - 1 == 14
c = 3 - F(-1, 2)*4; assert c == 5 and -F(1,2)*6 + 5 == 2
x = F(4, F(5, 2)); assert x == F(8, 5) and 2*x + 1 == F(21, 5)
m = F(-1 - 7, 3 + 1); assert m == -2 and 3 - F(1, 2)*1 == F(5, 2)
assert F(-2, 5) and F(1, 2)*10*4 == 20
assert (3*2 - 2, -2*2 + 8) == (4, 4) and F(1, 2)*10*2 == 10
fr12 = fr(1, 2)
Q = [
 Q("Good", [1,1,1], stem("The graph shows the straight line L."), img("u03_line", 230),
   part("a", "Work out the gradient of L.", 1, sp=0), part("b", "Write down the equation of L.", 1, sp=0),
   part("c", "Does the point (5, −7) lie on L? Show how you decide.", 1, lines=1)),
 Q("Good", [1,1,1], stem("Line L has equation y = 4x − 5"), part("a", "Write down the gradient of L.", 1, sp=0),
   part("b", "Write down the coordinates of the point where L crosses the y-axis.", 1, sp=0),
   part("c", "Line M is parallel to L and passes through (0, 2).<br>Write down the equation of line M.", 1, sp=0)),
 Q("Good", [2,1,1], stem("A is the point (−2, 1). B is the point (4, 13)."), part("a", "Work out the gradient of the line AB.", 2),
   part("b", "Work out the coordinates of the midpoint of AB.", 1, sp=0), part("c", "The point C(k, 9) lies on the line AB. Work out the value of k.", 1, sp=1)),
 Q("Great", [3,1], part("a", "Find the equation of the line that passes through (3, 7) and (5, 11).", 3, sp=2),
   part("b", "Where does this line cross the x-axis?", 1, sp=0)),
 Q("Great", [2,1,1], stem("A line has equation 3y − 6x = 12"), part("a", "Find the gradient and the y-intercept of the line.", 2, ans="Gradient ________ &nbsp; y-intercept"),
   part("b", "Is the line y = 2x − 1 parallel to 3y − 6x = 12? Give a reason.", 1, lines=1),
   part("c", "Where does 3y − 6x = 12 cross the x-axis?", 1, sp=0)),
 Q("Great", [2,2], part("a", "Find the equation of the line that is parallel to y = 3x − 4 and passes through (2, 5).", 2),
   part("b", "The point (k, 14) lies on this line. Work out the value of k.", 2)),
 Q("Killer", [3,2], stem("Line L has equation y = 2x + 1"),
   part("a", "Find the equation of the line that is perpendicular to L and passes through (4, 3).", 3, sp=2),
   part("b", "Work out the coordinates of the point where the two lines meet.", 2)),
 Q("Killer", [4], stem("A is the point (−1, 7). B is the point (3, −1)."),
   whole("Line l passes through the midpoint of AB and is perpendicular to AB.<br>Find the equation of line l.", 4, sp=3)),
 Q("Killer", [2,1,1], stem("The line 2x + 5y = 20 crosses the x-axis at P and the y-axis at Q."),
   part("a", "Work out the coordinates of P and Q.", 2, ans="P ( ____ , ____ ) &nbsp;&nbsp; Q"), part("b", "Work out the gradient of PQ.", 1, sp=0),
   part("c", "O is the origin. Work out the area of triangle OPQ.", 1, sp=1)),
 Q("Killer", [3,2], stem("Line L<sub>1</sub> has equation y = 3x − 2", "Line L<sub>2</sub> has gradient −2 and passes through (0, 8)."),
   part("a", "Work out the coordinates of the point where L<sub>1</sub> and L<sub>2</sub> meet.", 3, sp=2),
   part("b", "Work out the area of the triangle formed by L<sub>1</sub>, L<sub>2</sub> and the y-axis.", 2)),
]
MS = [
 (1,"(a)","−2","1","B1 cao."), (1,"(b)","y = −2x + 3","1","Ft their gradient."), (1,"(c)","Yes: −2 × 5 + 3 = −7","1","Must show the substitution."),
 (2,"(a)","4","1",""), (2,"(b)","(0, −5)","1",""), (2,"(c)","y = 4x + 2","1",""),
 (3,"(a)","2","2","M1 (13 − 1) ÷ (4 − (−2)). A1 2."), (3,"(b)","(1, 7)","1",""), (3,"(c)","2","1","Ft their gradient: y = 2x + 5 gives 9 = 2k + 5."),
 (4,"(a)","y = 2x + 1","3","M1 gradient (11 − 7) ÷ (5 − 3) = 2. M1 7 = 2 × 3 + c. A1 y = 2x + 1."), (4,"(b)","(−0.5, 0)","1","Ft their (a)."),
 (5,"(a)","Gradient 2, y-intercept (0, 4)","2","M1 y = 2x + 4. A1 both."), (5,"(b)","Yes: both have gradient 2","1",""), (5,"(c)","(−2, 0)","1",""),
 (6,"(a)","y = 3x − 1","2","M1 5 = 3 × 2 + c. A1 cao."), (6,"(b)","5","2","M1 3k − 1 = 14. A1 5. Ft their (a)."),
 (7,"(a)",f"y = −{fr12}x + 5","3",f"B1 gradient −{fr12}. M1 3 = −{fr12} × 4 + c. A1 cao."),
 (7,"(b)","(1.6, 4.2)","2",f"M1 2x + 1 = −{fr12}x + 5. A1 both coordinates. Ft their (a)."),
 (8,"",f"y = {fr12}x + 2.5","4",f"B1 midpoint (1, 3). B1 gradient AB = −2. M1 perpendicular gradient {fr12} used with their midpoint. A1 y = {fr12}x + {fr(5,2)} oe."),
 (9,"(a)","P(10, 0) and Q(0, 4)","2","B1 each."), (9,"(b)",f"−{fr(2,5)}","1","Ft their P and Q."), (9,"(c)","20","1","Ft ½ × their 10 × their 4."),
 (10,"(a)","(2, 4)","3","B1 L<sub>2</sub>: y = −2x + 8. M1 3x − 2 = −2x + 8. A1 (2, 4)."),
 (10,"(b)","10","2","M1 base 8 − (−2) = 10 on the y-axis, height 2. A1 10."),
]
check(Q, MS)
