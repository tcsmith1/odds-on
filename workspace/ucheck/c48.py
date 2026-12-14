from qh import *
META = {"tier": "Higher", "part": "Part 2", "num": 48, "name": "Angles in polygons", "calc": False}
S = lambda n: (n - 2)*180
assert S(6) == 720 and 720/6 == 120 and 360/5 == 72 and 180 - 72 == 108 and 360/20 == 18 and 360 % 25 != 0
assert 360/(180 - 150) == 12 and S(12) == 1800
x = 36; assert 5*x + 120 + 110 + 130 == 540
assert 720 - 5*115 == 145
assert 360/(180 - (360 - 120 - 90)) == 12 and (360 - 90)/2 == 135 and 360/(180 - 135) == 8
ext = 180*2/9; assert ext == 40 and 360/ext == 9 and S(9) == 1260
assert (180 - 108)/2 == 36 and 108 - 36 == 72
assert S(13) == 1980 and 1000 % 180 != 0 and 360/12*4 == 120
Q = [
 Q("Good", [2,1], part("a", "Work out the sum of the interior angles of a hexagon.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °"),
   part("b", "Write down the size of one interior angle of a regular hexagon.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", sp=0)),
 Q("Good", [1,1,1], stem("A regular pentagon is drawn."), part("a", "Work out the size of one exterior angle.", 1, sp=0), part("b", "Work out the size of one interior angle.", 1, sp=0),
   part("c", "Write down the sum of the exterior angles of any polygon.", 1, sp=0)),
 Q("Good", [2,2], part("a", "A regular polygon has an exterior angle of 20°. How many sides does it have?", 2),
   part("b", "Can a regular polygon have an exterior angle of 25°? Explain your answer.", 2, ans="", lines=2)),
 Q("Great", [2,2], stem("A regular polygon has an interior angle of 150°."), part("a", "How many sides does it have?", 2), part("b", "Work out the sum of its interior angles.", 2)),
 Q("Great", [3,1], stem("The angles of a pentagon are &nbsp; 2x, &nbsp; 3x, &nbsp; 120°, &nbsp; 110° &nbsp; and &nbsp; 130°."), part("a", "Work out the value of x.", 3, ans="x ="),
   part("b", "Is the pentagon regular? Give a reason.", 1, ans="", lines=1)),
 Q("Great", [2,2], part("a", "A hexagon has five angles of 115°. Work out the size of the sixth angle.", 2),
   part("b", "Show that a regular polygon cannot have an interior angle of 125°.", 2, ans="", lines=2)),
 Q("Killer", [3,2], part("a", "A regular hexagon, a square and a regular polygon P meet at a point with no gaps or overlaps. How many sides does P have?", 3),
   part("b", "A square and two identical regular polygons meet at a point with no gaps. Name the regular polygon.", 2)),
 Q("Killer", [3,1], stem("In a regular polygon, the ratio interior angle : exterior angle is 7 : 2."), part("a", "How many sides does the polygon have?", 3),
   part("b", "Work out the sum of its interior angles.", 1, sp=0)),
 Q("Killer", [4], stem("ABCDE is a regular pentagon."), img("n48_pent", 170), whole("Work out the size of angle ACD. Give reasons for your answer.", 4, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", lines=0, sp=3)),
 Q("Killer", [2,2,1], part("a", "The interior angles of a polygon add up to 1980°. How many sides does it have?", 2),
   part("b", "Can the interior angles of a polygon add up to 1000°? Explain.", 2, ans="", lines=2),
   part("c", "The angles of a quadrilateral are in the ratio 2 : 3 : 3 : 4. Work out the largest angle.", 1, sp=0)),
]
MS = [
 (1,"(a)","720°","2","M1 (6 − 2) × 180. A1 cao."), (1,"(b)","120°","1",""),
 (2,"(a)","72°","1",""), (2,"(b)","108°","1",""), (2,"(c)","360°","1",""),
 (3,"(a)","18","2","M1 360 ÷ 20. A1 cao."), (3,"(b)","No: 360 ÷ 25 = 14.4 is not a whole number","2","M1 360 ÷ 25. A1 no, with reason."),
 (4,"(a)","12","2","M1 exterior 30°, 360 ÷ 30. A1 cao."), (4,"(b)","1800°","2","M1 (12 − 2) × 180 or 12 × 150. A1 cao."),
 (5,"(a)","x = 36","3","M1 sum 540°. M1 5x + 360 = 540. A1 cao."), (5,"(b)","No: the angles are not all equal","1",""),
 (6,"(a)","145°","2","M1 720 − 575. A1 cao."), (6,"(b)","Exterior 55°; 360 ÷ 55 is not a whole number","2","M1 180 − 125 = 55. A1 conclusion."),
 (7,"(a)","12","3","M1 120 + 90 = 210. M1 interior of P = 150°. A1 12."), (7,"(b)","Regular octagon","2","M1 (360 − 90) ÷ 2 = 135. A1 octagon."),
 (8,"(a)","9","3","M1 exterior = " + fr("2","9") + " × 180 = 40°. M1 360 ÷ 40. A1 cao."), (8,"(b)","1260°","1",""),
 (9,"","72°","4","B1 interior angle 108°. M1 triangle ABC is isosceles (AB = BC). M1 angle BCA = (180 − 108) ÷ 2 = 36°. A1 72° with reasons."),
 (10,"(a)","13","2","M1 1980 ÷ 180 + 2. A1 cao."), (10,"(b)","No: 1000 is not a multiple of 180","2","M1 1000 ÷ 180 = 5.55… A1 no, with reason."), (10,"(c)","120°","1",""),
]
check(Q, MS)
