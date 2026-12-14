from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 33, "name": "Straight-line graphs", "calc": False}
assert [2*x - 1 for x in (-1, 0, 1, 2, 3)] == [-3, -1, 1, 3, 5] and (4 + 1)/2 == 2.5
assert 3*3 - 1 == 8 and Fr(8, 4) == 2 and Fr(12 - 3, 4 - 1) == 3 and 3 - 3*1 == 0
m = 3; c = 5 - 3*2; assert c == -1
m = Fr(1 - 7, 3 - 1); assert m == -3 and 7 - m*1 == 10
assert 3 - 2*4 == -5
assert 2 + 1 == 7 - 2*2 == 3
Q = [
 Q("Good", [1,1,1,1], stem("The grid shows four straight lines, A, B, C and D."), img("nf33_lines", 260), stem("Write down the equation of each line."),
   part("a", "Line A", 1, sp=0), part("b", "Line B", 1, sp=0), part("c", "Line C", 1, sp=0), part("d", "Line D", 1, sp=0)),
 Q("Good", [2,2,1], part("a", "Complete the table of values for y = 2x − 1", 2, ans="", sp=0),
   T(["x", "−1", "0", "1", "2", "3"], ["y", "", "", "", "", ""]), part("b", "Draw the graph of y = 2x − 1 on the grid.", 2, ans="", sp=0), img("nf33_grid", 280),
   part("c", "Use your graph to find x when y = 4", 1, ans="x =", sp=0)),
 Q("Good", [2], whole("Write down the gradient and the y-intercept of y = 5x − 2", 2, ans="gradient ________ &nbsp; y-intercept", sp=0)),
 Q("Great", [2,2], stem("Write down the gradient and the y-intercept of each line."), part("a", "y = 7 − 2x", 2, ans="gradient ________ &nbsp; y-intercept", sp=0),
   part("b", "y − 3x = 2", 2, ans="gradient ________ &nbsp; y-intercept", sp=1)),
 Q("Great", [2,2], stem("A line passes through (1, 3) and (4, 12)."), part("a", "Work out the gradient of the line.", 2), part("b", "Write down the equation of the line.", 2, ans="y =")),
 Q("Great", [1,2,1], part("a", "Does the point (3, 8) lie on the line y = 3x − 1? Show how you decide.", 1, ans="", lines=1),
   part("b", "Work out the coordinates of the point where y = 4x − 8 crosses the x-axis.", 2, ans="( ______ , ______ )"),
   part("c", "Which two of these lines are parallel? &nbsp; y = 3x + 1 &nbsp;&nbsp; y = 1 − 3x &nbsp;&nbsp; 2y = 6x + 5", 1, sp=0)),
 Q("Killer", [3,1], stem("A line has gradient 3 and passes through (2, 5)."), part("a", "Find the equation of the line.", 3, ans="y ="),
   part("b", "Write down the coordinates of the point where the line crosses the y-axis.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Killer", [4], whole("Find the equation of the line through (1, 7) and (3, 1).", 4, ans="y =", sp=3)),
 Q("Killer", [2,2], part("a", "Find the equation of the line parallel to y = 2x + 5 that passes through (0, −3).", 2, ans="y ="),
   part("b", "Find the equation of the line parallel to y = 2x + 5 that passes through (4, 3).", 2, ans="y =")),
 Q("Killer", [3,1,1], stem("Two lines have equations y = x + 1 and y = 7 − 2x."), part("a", "Work out the coordinates of the point where the lines cross.", 3, ans="( ______ , ______ )"),
   part("b", "Which line is steeper? Give a reason.", 1, ans="", lines=1), part("c", "Write the equation of the line parallel to y = x + 1 that passes through (0, 4).", 1, ans="y =", sp=0)),
]
MS = [
 (1,"(a)","y = 4","1",""), (1,"(b)","x = −3","1",""), (1,"(c)","y = x","1",""), (1,"(d)","y = −x","1",""),
 (2,"(a)","−3, −1, 1, 3, 5","2","B2 all correct. B1 three or four correct."), (2,"(b)","Straight line through (−1, −3) to (3, 5)","2","B2 correct line. B1 points plotted correctly. Ft their table."), (2,"(c)","2.5","1","Ft their graph."),
 (3,"","gradient 5, y-intercept −2","2","B1 B1."),
 (4,"(a)","gradient −2, y-intercept 7","2","B1 B1."), (4,"(b)","gradient 3, y-intercept 2","2","B1 B1 (y = 3x + 2)."),
 (5,"(a)","3","2","M1 (12 − 3) ÷ (4 − 1). A1 cao."), (5,"(b)","y = 3x","2","M1 3 = 3 × 1 + c. A1 cao."),
 (6,"(a)","Yes: 3 × 3 − 1 = 8","1",""), (6,"(b)","(2, 0)","2","M1 4x − 8 = 0. A1 cao."), (6,"(c)","y = 3x + 1 and 2y = 6x + 5","1",""),
 (7,"(a)","y = 3x − 1","3","B1 m = 3. M1 5 = 3 × 2 + c. A1 cao."), (7,"(b)","(0, −1)","1","Ft their c."),
 (8,"","y = −3x + 10","4","M1 (1 − 7) ÷ (3 − 1). A1 −3. M1 7 = −3 × 1 + c. A1 cao."),
 (9,"(a)","y = 2x − 3","2","B1 2x. B1 − 3."), (9,"(b)","y = 2x − 5","2","M1 3 = 2 × 4 + c. A1 cao."),
 (10,"(a)","(2, 3)","3","M1 x + 1 = 7 − 2x. M1 3x = 6. A1 (2, 3)."), (10,"(b)","y = 7 − 2x: its gradient (−2) is bigger in size than 1","1",""), (10,"(c)","y = x + 4","1",""),
]
check(Q, MS)
