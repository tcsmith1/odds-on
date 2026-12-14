from qh import *
from math import hypot
META = {"tier": "Higher", "part": "Part 2", "num": 53, "name": "Properties of shapes", "calc": False}
assert (5 - 1, 1 - 1) == (6 - 2, 4 - 4) and ((1 + 6)/2, (1 + 4)/2) == (3.5, 2.5)
assert hypot(3, 4) == 5 and 6*8/2 == 24
assert (360 - 70 - 50)/2 == 120
for n in range(3, 12): assert (n + 2) + 2*n - 3*n == 2
assert 21 % 3 == 0 and 21//3 + 2 == 9
assert (5, 8) == (4 + 1, 4 + 4)
Q = [
 Q("Good", [1,1,1,1], stem("Name each quadrilateral."), part("a", "Four equal sides and no right angles.", 1, sp=0), part("b", "Exactly one pair of parallel sides.", 1, sp=0),
   part("c", "Two pairs of equal adjacent sides, and no parallel sides.", 1, sp=0), part("d", "A parallelogram with a right angle and two different side lengths.", 1, sp=0)),
 Q("Good", [2,2], stem("For each shape, write the number of lines of symmetry and the order of rotational symmetry."),
   part("a", "A rectangle (not a square)", 2, ans="lines ________ &nbsp; order", sp=0), part("b", "A regular hexagon", 2, ans="lines ________ &nbsp; order", sp=0)),
 Q("Good", [1,2,1], part("a", "A solid has 6 square faces, 12 edges and 8 vertices. Name the solid.", 1, sp=0),
   part("b", "Write down the number of faces, edges and vertices of a triangular prism.", 2, ans="faces ______ &nbsp; edges ______ &nbsp; vertices", sp=0),
   part("c", "Write down the number of faces and edges of a square-based pyramid.", 1, ans="faces ________ &nbsp; edges", sp=0)),
 Q("Great", [2,2], part("a", "Which special quadrilaterals have diagonals that always cross at right angles?", 2, ans="", lines=1),
   part("b", "Which special quadrilaterals have diagonals that are always equal in length?", 2, ans="", lines=1)),
 Q("Great", [1,1,1,1], stem("Write <b>true</b> or <b>false</b> for each statement."),
   part("a", "Every square is a rectangle.", 1, sp=0), part("b", "Every rhombus is a square.", 1, sp=0),
   part("c", "A parallelogram has rotational symmetry of order 2.", 1, sp=0), part("d", "A kite has two lines of symmetry.", 1, sp=0)),
 Q("Great", [1,1,1], part("a", "Kate says, ‘A quadrilateral with four equal sides must be a square.’ Name a shape that shows she is wrong.", 1, sp=0),
   part("b", "Name a quadrilateral with exactly one line of symmetry.", 1, sp=0), part("c", "Can a trapezium have two right angles? Explain your answer.", 1, ans="", lines=1)),
 Q("Killer", [2,2,1], stem("A is (1, 1), B is (5, 1), C is (6, 4) and D is (2, 4)."),
   part("a", "What type of quadrilateral is ABCD? Give a reason.", 2, ans="", lines=1), part("b", "Work out the coordinates of the point where the diagonals cross.", 2, ans="( ______ , ______ )"),
   part("c", "What extra fact would make a quadrilateral like ABCD a rectangle?", 1, ans="", lines=1)),
 Q("Killer", [3,1], stem("The diagonals of a rhombus are 6 cm and 8 cm long."), part("a", "Work out the length of one side of the rhombus.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm"),
   part("b", "Work out the area of the rhombus.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm²", sp=0)),
 Q("Killer", [4], stem("ABCD is a kite with AB = AD and CB = CD.", "Angle BAD = 70° and angle BCD = 50°."),
   whole("Work out the size of angle ABC. Give reasons for your answer.", 4, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", sp=3)),
 Q("Killer", [3,1], stem("A prism has a cross-section with n sides."),
   part("a", "Write expressions for the number of faces, vertices and edges. Show that faces + vertices − edges = 2", 3, ans="", sp=2),
   part("b", "A prism has 21 edges. How many faces does it have?", 1, sp=0)),
]
MS = [
 (1,"(a)","Rhombus","1",""), (1,"(b)","Trapezium","1",""), (1,"(c)","Kite","1",""), (1,"(d)","Rectangle","1",""),
 (2,"(a)","2 lines, order 2","2","B1 B1."), (2,"(b)","6 lines, order 6","2","B1 B1."),
 (3,"(a)","Cube","1",""), (3,"(b)","5 faces, 9 edges, 6 vertices","2","B2 all three. B1 two."), (3,"(c)","5 faces, 8 edges","1",""),
 (4,"(a)","Square, rhombus, kite","2","B2 all three, no extras. B1 two correct."), (4,"(b)","Square, rectangle, isosceles trapezium","2","B2 all three (accept without trapezium for B1). B1 two correct."),
 (5,"(a)","True","1",""), (5,"(b)","False","1",""), (5,"(c)","True","1",""), (5,"(d)","False","1",""),
 (6,"(a)","Rhombus","1",""), (6,"(b)","Kite or isosceles trapezium","1",""), (6,"(c)","Yes: a right-angled trapezium","1",""),
 (7,"(a)","Parallelogram","2","B1 parallelogram. B1 reason, e.g. AB and DC are both 4 across and parallel (or AD ∥ BC)."),
 (7,"(b)","(3.5, 2.5)","2","M1 midpoint of AC or BD. A1 cao."), (7,"(c)","A right angle (or equal diagonals)","1",""),
 (8,"(a)","5 cm","3","M1 diagonals bisect at right angles: half-diagonals 3 and 4. M1 √(3² + 4²). A1 cao."), (8,"(b)","24 cm²","1",""),
 (9,"","120°","4","M1 angles in a quadrilateral add to 360°. M1 a kite's angles ABC and ADC are equal. M1 (360 − 120) ÷ 2. A1 120° with reasons."),
 (10,"(a)","F = n + 2, V = 2n, E = 3n; (n + 2) + 2n − 3n = 2","3","B1 two correct. B1 all three. B1 simplifies to 2."), (10,"(b)","9","1","n = 7."),
]
check(Q, MS)
