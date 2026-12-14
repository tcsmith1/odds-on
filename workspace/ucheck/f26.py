from qh import *
import math
import ufigs; ufigs.f26_L()
META = {"tier": "Foundation", "num": 26, "name": "Perimeter", "calc": True}
pi = math.pi
assert 2*(9+4) == 26 and 4*7.5 == 30 and 5+6+8 == 19 and 42/6 == 7 and 30/2-9 == 6 and 27/3 == 9
assert 2*(15+8)-1 == 45 and 45*12.5 == 562.5
assert 12+3+3+2+9+5 == 34 and 12*5-3*2 == 54
assert round(10*pi, 1) == 31.4 and round(12*pi, 1) == 37.7 and round(50/(2*pi), 1) == 8.0
assert 2*(11+7)/4 == 9 and 9*9 == 81 > 11*7
assert round(5*pi+10, 1) == 25.7
assert 54/6 == 9 and 9*18 == 162
c = 65*pi; assert round(c, 1) == 204.2 and int(100000/c) == 489
assert round(200+64*pi, 1) == 401.1 and math.ceil(5000/(200+64*pi)) == 13
Q = [
 Q("Good", [1,1,1], stem("Work out the perimeter of"), part("a", "a rectangle 9 cm long and 4 cm wide", 1, ans="Answer ________ cm", sp=0), part("b", "a square with sides of 7.5 cm", 1, ans="Answer ________ cm", sp=0),
   part("c", "a triangle with sides 5 cm, 6 cm and 8 cm", 1, ans="Answer ________ cm", sp=0)),
 Q("Good", [1,2,1], part("a", "A regular hexagon has a perimeter of 42 cm. Work out the length of one side.", 1, ans="Answer ________ cm", sp=0),
   part("b", "A rectangle has a perimeter of 30 cm. Its length is 9 cm. Work out its width.", 2, ans="Answer ________ cm"), part("c", "An equilateral triangle has a perimeter of 27 cm. Work out the length of one side.", 1, ans="Answer ________ cm", sp=0)),
 Q("Good", [2,1], stem("A rectangular garden is 15 m long and 8 m wide. A fence goes all the way round, except for a 1 m gap for a gate."), part("a", "Work out the length of the fence.", 2, ans="Answer ________ m"),
   part("b", "Fencing costs £12.50 per metre. Work out the cost of the fence.", 1, ans="Answer £", sp=0)),
 Q("Great", [3,1], stem("The diagram shows a shape made from a rectangle with a corner cut out. All the corners are right angles."), img("f26_L", 135), part("a", "Work out the perimeter of the shape.", 3, ans="Answer ________ cm", sp=2),
   part("b", "Work out the area of the shape.", 1, ans="Answer ________ cm²", sp=1)),
 Q("Great", [2,1,2], stem("Give your answers to 1 decimal place."), part("a", "Work out the circumference of a circle with radius 5 cm.", 2, ans="Answer ________ cm"),
   part("b", "Work out the circumference of a circle with diameter 12 cm.", 1, ans="Answer ________ cm", sp=0), part("c", "A circle has a circumference of 50 cm. Work out its radius.", 2, ans="Answer ________ cm")),
 Q("Great", [2,1,1], stem("A square has the same perimeter as a rectangle measuring 11 cm by 7 cm."), part("a", "Work out the length of a side of the square.", 2, ans="Answer ________ cm"),
   part("b", "Work out the area of the square.", 1, ans="Answer ________ cm²", sp=0), part("c", "Which has the larger area, the square or the rectangle?", 1, sp=0)),
 Q("Killer", [4], stem("A shape is a semicircle with a diameter of 10 cm."), whole("Work out the perimeter of the shape. Give your answer to 1 decimal place.", 4, ans="Answer ________ cm", sp=3)),
 Q("Killer", [4], stem("The length of a rectangle is twice its width. Its perimeter is 54 cm."), whole("Work out the area of the rectangle.", 4, ans="Answer ________ cm²", sp=3)),
 Q("Killer", [4], stem("A bicycle wheel has a diameter of 65 cm."), whole("How many complete turns does the wheel make when the bicycle travels 1 km?", 4, sp=3)),
 Q("Killer", [4,1], stem("A running track has two straight sides of 100 m and two semicircular ends, each with a diameter of 64 m."), part("a", "Work out the length of one lap. Give your answer to 1 decimal place.", 4, ans="Answer ________ m", sp=3),
   part("b", "How many complete laps must Zoe run to cover at least 5 km?", 1, sp=0)),
]
MS = [
 (1,"(a)","26","1",""), (1,"(b)","30","1",""), (1,"(c)","19","1",""),
 (2,"(a)","7","1",""), (2,"(b)","6","2","M1 (30 − 18) ÷ 2. A1 cao."), (2,"(c)","9","1",""),
 (3,"(a)","45","2","M1 2 × (15 + 8) = 46. A1 cao."), (3,"(b)","£562.50","1",""),
 (4,"(a)","34","3","M1 missing sides 3 cm and 2 cm. M1 adding all six sides. A1 cao."), (4,"(b)","54","1",""),
 (5,"(a)","31.4","2","M1 2 × π × 5. A1 31.4 (31.41…)."), (5,"(b)","37.7","1",""), (5,"(c)","8.0","2","M1 50 ÷ (2π). A1 7.96 or 8.0."),
 (6,"(a)","9","2","M1 2 × (11 + 7) = 36. A1 cao."), (6,"(b)","81","1",""), (6,"(c)","The square (81 cm² against 77 cm²)","1",""),
 (7,"","25.7","4","M1 π × 10 (= 31.4…). M1 ÷ 2 (= 15.7…). M1 + 10. A1 25.7."),
 (8,"","162","4","M1 w + 2w + w + 2w = 54. A1 w = 9. M1 9 × 18. A1 cao."),
 (9,"","489","4","M1 π × 65 (= 204.2…). M1 1 km = 100 000 cm. M1 100 000 ÷ 204.2. A1 489 (must round down)."),
 (10,"(a)","401.1","4","M1 two semicircles make a full circle. M1 π × 64 (= 201.06…). M1 + 200. A1 401.1."), (10,"(b)","13","1","5000 ÷ 401.1 = 12.5 …"),
]
check(Q, MS)
