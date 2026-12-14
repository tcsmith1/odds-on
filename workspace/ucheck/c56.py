from qh import *
from math import sin, asin, radians as r, degrees as dg
META = {"tier": "Higher", "part": "Part 2", "num": 56, "name": "The sine rule", "calc": True}
s = lambda x: sin(r(x)); R1 = lambda v, d=1: round(v, d)
assert R1(8*s(75)/s(40), 2) == 12.02
assert R1(dg(asin(9*s(52)/10))) == 45.2
assert R1(11*s(35)/s(63), 2) == 7.08
assert R1(15*s(48)/s(65), 2) == 12.30
assert R1(14*s(50)/s(60), 2) == 12.38 and R1(12*s(75)/s(40), 2) == 18.03
B1 = dg(asin(10*0.5/6)); assert R1(B1) == 56.4 and R1(180 - B1) == 123.6
assert R1(9*s(47)/s(58), 2) == 7.76 and R1(9*s(75)/s(58), 2) == 10.25
assert R1(40*s(110)/s(35), 2) == 65.53
bd = 8*s(70)/s(50); assert R1(bd, 2) == 9.81 and R1(bd*s(45)/s(60), 2) == 8.01
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [4], img("n56_q1", 150), whole("Work out the length x. Give your answer to 2 decimal places.", 4, ans=U("cm"), sp=2)),
 Q("Good", [4], img("n56_q2", 150), whole("Work out the size of angle θ. Give your answer to 1 decimal place.", 4, ans=U("°"), sp=2)),
 Q("Good", [3], whole("In triangle ABC, angle A = 35°, angle B = 82° and AB = 11 cm.<br>Work out the length of BC. Give your answer to 2 decimal places.", 3, ans=U("cm"), sp=2)),
 Q("Great", [4], whole("In triangle XYZ, XZ = 15 cm, angle X = 48° and angle Z = 67°.<br>Work out the length of YZ. Give your answer to 2 decimal places.", 4, ans=U("cm"), sp=3)),
 Q("Great", [3], whole("A triangle has angles of 50°, 60° and 70°. The side opposite the 60° angle is 14 cm.<br>Work out the length of the side opposite the 50° angle. Give your answer to 2 decimal places.", 3, ans=U("cm"), sp=2)),
 Q("Great", [3], whole("In triangle PQR, PQ = 12 cm, angle R = 40° and angle Q = 75°.<br>Work out the length of PR. Give your answer to 2 decimal places.", 3, ans=U("cm"), sp=2)),
 Q("Killer", [4,1], stem("In triangle ABC, angle A = 30°, BC = 6 cm and AC = 10 cm."), part("a", "Work out the two possible sizes of angle B. Give your answers to 1 decimal place.", 4, ans="______ ° &nbsp; or", sp=2),
   part("b", "Explain why there are two possible triangles.", 1, ans="", lines=1)),
 Q("Killer", [3,2], stem("In triangle ABC, AB = 9 cm, angle ACB = 58° and angle ABC = 47°."), part("a", "Work out the length of AC.", 3, ans=U("cm")),
   part("b", "Work out the length of BC.", 2, ans=U("cm"))),
 Q("Killer", [4], whole("A boat sails 40 km from port P to port Q. A lighthouse L is positioned so that angle LPQ = 35° and angle PQL = 110°.<br>Work out the distance PL. Give your answer to 2 decimal places.", 4, ans=U("km"), sp=3)),
 Q("Killer", [5], stem("ABCD is a quadrilateral with diagonal BD.", "In triangle ABD: AB = 8 cm, angle BAD = 70° and angle ADB = 50°.",
   "In triangle BCD: angle BCD = 60° and angle CBD = 45°."), whole("Work out the length of CD. Give your answer to 2 decimal places.", 5, ans=U("cm"), sp=3)),
]
MS = [
 (1,"","12.02 cm","4","B1 x is opposite 75°. M1 " + fr("x","sin 75°") + " = " + fr("8","sin 40°") + ". M1 x = 8 sin 75° ÷ sin 40°. A1 12.02."),
 (2,"","45.2°","4","M1 " + fr("sin θ","9") + " = " + fr("sin 52°","10") + ". M1 sin θ = 0.709… A1 θ = sin<sup>−1</sup>(…). A1 45.2."),
 (3,"","7.08 cm","3","B1 angle C = 63°. M1 11 sin 35° ÷ sin 63°. A1 7.08."),
 (4,"","12.30 cm","4","B1 angle Y = 65°. B1 YZ is opposite X. M1 15 sin 48° ÷ sin 65°. A1 12.30 (accept 12.3)."),
 (5,"","12.38 cm","3","M1 correct pairing. M1 14 sin 50° ÷ sin 60°. A1 12.38."),
 (6,"","18.03 cm","3","B1 PR opposite Q, PQ opposite R. M1 12 sin 75° ÷ sin 40°. A1 18.03."),
 (7,"(a)","56.4° or 123.6°","4","M1 sin B = 10 sin 30° ÷ 6. A1 0.833… A1 56.4. A1 123.6."), (7,"(b)","sin B = sin(180° − B); both give a valid triangle","1",""),
 (8,"(a)","7.76 cm","3","M1 AC opposite 47°. M1 9 sin 47° ÷ sin 58°. A1 7.76."), (8,"(b)","10.25 cm","2","M1 angle A = 75°, 9 sin 75° ÷ sin 58°. A1 10.25."),
 (9,"","65.53 cm","4","B1 angle PLQ = 35°. M1 PL opposite 110°. M1 40 sin 110° ÷ sin 35°. A1 65.53 km."),
 (10,"","8.01 cm","5","B1 angle ABD = 60° (not needed) or BD opposite 70°. M1 BD = 8 sin 70° ÷ sin 50° (9.81…). M1 CD opposite 45° in BCD. M1 BD sin 45° ÷ sin 60°. A1 8.01."),
]
check(Q, MS)
