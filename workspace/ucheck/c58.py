from qh import *
from math import sin, cos, asin, acos, sqrt, pi, radians as r, degrees as dg
META = {"tier": "Higher", "part": "Part 2", "num": 58, "name": "Area of a triangle: ½ab sin C", "calc": True}
s = lambda x: sin(r(x)); R1 = lambda v, d=1: round(v, d)
assert R1(0.5*88*s(40), 2) == 28.28 and R1(0.5*45*s(120), 2) == 19.49 and R1(dg(asin(60/70))) == 59.0
assert R1(0.5*144*s(50), 2) == 55.16 and R1(0.5*100*s(60), 2) == 43.30
b = 90/(14*s(35)); assert R1(b, 2) == 11.21 and R1(sqrt(196 + b*b - 28*b*cos(r(35))), 2) == 8.03
assert R1(8*13*s(70), 2) == 97.73
seg = 100/360*pi*36 - 0.5*36*s(100); assert R1(seg, 2) == 13.69 and R1(100/360*2*pi*6 + 2*6*s(50), 2) == 19.66
C = dg(acos(32/112)); assert R1(C, 2) == 73.40 and R1(0.5*56*s(C), 2) == 26.83
assert R1(sqrt(40), 2) == 6.32
assert R1(6*0.5*25*s(60), 2) == 64.95 and R1(5*0.5*64*s(72), 2) == 152.17
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [3], img("n58_q1", 140), whole("Work out the area of triangle PQR. Give your answer to 2 decimal places.", 3, ans=U("cm²"), sp=2)),
 Q("Good", [3], whole("A triangle has sides of 5 cm and 9 cm with an angle of 120° between them.<br>Work out its area. Give your answer to 2 decimal places.", 3, ans=U("cm²"), sp=2)),
 Q("Good", [3], whole("A triangle has sides of 7 cm and 10 cm and an area of 30 cm².<br>Work out the acute angle between the two sides. Give your answer to 1 decimal place.", 3, ans=U("°"), sp=2)),
 Q("Great", [2,1], part("a", "An isosceles triangle has two sides of 12 cm with an angle of 50° between them. Work out its area to 2 decimal places.", 2, ans=U("cm²")),
   part("b", "Work out the area of an equilateral triangle with sides of 10 cm, to 2 decimal places.", 1, ans=U("cm²"), sp=0)),
 Q("Great", [3,2], stem("Triangle ABC has area 45 cm². AB = 14 cm and angle BAC = 35°."), part("a", "Work out the length of AC. Give your answer to 2 decimal places.", 3, ans=U("cm")),
   part("b", "Work out the length of BC. Give your answer to 2 decimal places.", 2, ans=U("cm"))),
 Q("Great", [3], whole("A parallelogram has sides of 8 cm and 13 cm. One of its angles is 70°.<br>Work out the area of the parallelogram. Give your answer to 2 decimal places.", 3, ans=U("cm²"), sp=2)),
 Q("Killer", [4,2], stem("The diagram shows a circle, centre O, radius 6 cm. Angle AOB = 100°. The shaded region is a segment."), img("n58_seg", 170),
   part("a", "Work out the area of the shaded segment. Give your answer to 2 decimal places.", 4, ans=U("cm²")),
   part("b", "Work out the perimeter of the shaded segment. Give your answer to 2 decimal places.", 2, ans=U("cm"))),
 Q("Killer", [5], whole("A triangle has sides of 7 cm, 8 cm and 9 cm.<br>Work out its area. Give your answer to 2 decimal places.", 5, ans=U("cm²"), sp=3)),
 Q("Killer", [4], whole("A triangle has sides of x cm and 2x cm with an angle of 30° between them. Its area is 20 cm².<br>Work out the value of x. Give your answer to 2 decimal places.", 4, ans="x =", sp=3)),
 Q("Killer", [3,2], part("a", "Work out the area of a regular hexagon with sides of 5 cm. Give your answer to 2 decimal places.", 3, ans=U("cm²")),
   part("b", "A regular pentagon is drawn inside a circle of radius 8 cm, with its vertices on the circle. Work out the area of the pentagon to 2 decimal places.", 2, ans=U("cm²"))),
]
MS = [
 (1,"","28.28 cm²","3","M1 ½ab sin C. M1 ½ × 8 × 11 × sin 40°. A1 28.28."),
 (2,"","19.49 cm²","3","M1 ½ × 5 × 9 × sin 120°. A1 19.48… A1 19.49."),
 (3,"","59.0°","3","M1 ½ × 7 × 10 × sin C = 30. M1 sin C = " + fr("60","70") + ". A1 59.0."),
 (4,"(a)","55.16 cm²","2","M1 ½ × 12 × 12 × sin 50°. A1 cao."), (4,"(b)","43.30 cm²","1",""),
 (5,"(a)","11.21 cm","3","M1 ½ × 14 × AC × sin 35° = 45. M1 AC = 90 ÷ (14 sin 35°). A1 11.21."),
 (5,"(b)","8.03 cm","2","M1 cosine rule with 14, their AC and 35°. A1 8.03 (ft)."),
 (6,"","97.73 cm²","3","M1 two triangles, or 8 × 13 × sin 70°. M1 correct method. A1 97.73."),
 (7,"(a)","13.69 cm²","4","M1 sector " + fr("100","360") + " × π × 6² (31.4…). M1 triangle ½ × 6 × 6 × sin 100° (17.7…). M1 subtracts. A1 13.69."),
 (7,"(b)","19.66 cm","2","M1 arc 10.47… and chord 9.19… (2 × 6 sin 50° or cosine rule). A1 19.66."),
 (8,"","26.83 cm²","5","M1 cosine rule for one angle. M1 e.g. cos C = (49 + 64 − 81) ÷ 112. A1 73.4°. M1 ½ × 7 × 8 × sin C. A1 26.83."),
 (9,"","x = 6.32","4","M1 ½ × x × 2x × sin 30°. M1 " + fr("x²","2") + " = 20. M1 x² = 40. A1 6.32."),
 (10,"(a)","64.95 cm²","3","M1 six equilateral triangles. M1 6 × ½ × 5 × 5 × sin 60°. A1 64.95."),
 (10,"(b)","152.17 cm²","2","M1 5 × ½ × 8 × 8 × sin 72°. A1 152.17."),
]
check(Q, MS)
