from qh import *
from math import cos, sin, acos, asin, sqrt, radians as r, degrees as dg
META = {"tier": "Higher", "part": "Part 2", "num": 57, "name": "The cosine rule", "calc": True}
c = lambda x: cos(r(x)); R1 = lambda v, d=1: round(v, d)
assert R1(sqrt(49 + 81 - 126*c(50)), 2) == 7.00
assert R1(dg(acos((25 + 49 - 81)/70))) == 95.7
assert R1(sqrt(144 + 225 - 360*c(110)), 2) == 22.18
assert R1(dg(acos((100 + 169 - 64)/260))) == 38.0
assert R1(sqrt(900 + 2025 - 2700*c(100)), 2) == 58.26
third = sqrt(36 + 121 - 132*c(40)); assert R1(6 + 11 + third) == 24.5
assert (16 + 25 - 36)/40 == 1/8 and R1(dg(acos(1/8))) == 82.8 and (25 + 36 - 16)/60 == 3/4 and R1(dg(acos(0.75))) == 41.4
cc = sqrt(81 + 121 - 198*c(65)); assert R1(cc, 2) == 10.88 and R1(dg(asin(9*sin(r(65))/cc))) == 48.6
ac2 = 36 + 64 - 96*c(120); assert R1(ac2) == 148 and R1(sqrt(ac2 + 25), 2) == 13.15
x = -1 + sqrt(46); assert R1(x, 2) == 5.78 and abs(x**2 + (x + 2)**2 - 2*x*(x + 2)*0.5 - 49) < 1e-9
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [4], img("n57_q1", 150), whole("Work out the length x. Give your answer to 2 decimal places.", 4, ans=U("cm"), sp=2)),
 Q("Good", [4], img("n57_q2", 160), whole("Work out the size of angle θ. Give your answer to 1 decimal place.", 4, ans=U("°"), sp=2)),
 Q("Good", [3], whole("In triangle ABC, AB = 15 cm, AC = 12 cm and angle BAC = 110°.<br>Work out the length of BC. Give your answer to 2 decimal places.", 3, ans=U("cm"), sp=2)),
 Q("Great", [3], whole("A triangle has sides of 8 cm, 10 cm and 13 cm.<br>Work out the size of its smallest angle. Give your answer to 1 decimal place.", 3, ans=U("°"), sp=2)),
 Q("Great", [4], whole("A ship sails 30 km on a bearing of 070°. It then sails 45 km on a bearing of 150°.<br>Work out how far the ship is from its starting point. Give your answer to 2 decimal places.", 4, ans=U("km"), sp=3)),
 Q("Great", [3], whole("A triangle has two sides of 6 cm and 11 cm, with an angle of 40° between them.<br>Work out the perimeter of the triangle. Give your answer to 1 decimal place.", 3, ans=U("cm"), sp=2)),
 Q("Killer", [3,1,1], stem("A triangle has sides of 4 cm, 5 cm and 6 cm."), part("a", "Show that the cosine of the largest angle is " + fr("1", "8") + ".", 3, ans="", sp=2),
   part("b", "Work out the largest angle to 1 decimal place.", 1, ans=U("°"), sp=0), part("c", "Work out the smallest angle to 1 decimal place.", 1, ans=U("°"), sp=0)),
 Q("Killer", [3,2], stem("In triangle PQR, PQ = 9 cm, PR = 11 cm and angle QPR = 65°."), part("a", "Work out the length of QR.", 3, ans=U("cm")),
   part("b", "Work out the size of angle PRQ.", 2, ans=U("°"))),
 Q("Killer", [4], stem("ABCD is a quadrilateral. AB = 6 cm, BC = 8 cm and angle ABC = 120°.", "CD = 5 cm and angle ACD = 90°."),
   whole("Work out the length of AD. Give your answer to 2 decimal places.", 4, ans=U("cm"), sp=3)),
 Q("Killer", [5], stem("A triangle has sides of x cm, (x + 2) cm and 7 cm.", "The angle between the sides of x cm and (x + 2) cm is 60°."),
   whole("Work out the value of x. Give your answer to 2 decimal places.", 5, ans="x =", sp=3)),
]
MS = [
 (1,"","7.00 cm","4","M1 x² = 7² + 9² − 2 × 7 × 9 × cos 50°. M1 49.0… A1 √ evaluated. A1 7.00 (accept 7)."),
 (2,"","95.7°","4","M1 9² = 5² + 7² − 2 × 5 × 7 cos θ. M1 cos θ = (25 + 49 − 81) ÷ 70. A1 −0.1. A1 95.7."),
 (3,"","22.18 cm","3","M1 15² + 12² − 2 × 15 × 12 cos 110°. A1 492.1… A1 22.18."),
 (4,"","38.0°","3","M1 smallest angle is opposite 8 cm. M1 cos = (100 + 169 − 64) ÷ 260. A1 38.0."),
 (5,"","58.26 km","4","B1 angle between the legs = 100°. M1 30² + 45² − 2 × 30 × 45 cos 100°. A1 3393.9… A1 58.26."),
 (6,"","24.5 cm","3","M1 6² + 11² − 132 cos 40°. A1 third side 7.47… A1 24.5."),
 (7,"(a)","Shown","3","M1 largest angle opposite 6 cm. M1 (16 + 25 − 36) ÷ (2 × 4 × 5). A1 " + fr("5","40") + " = " + fr("1","8") + "."),
 (7,"(b)","82.8°","1",""), (7,"(c)","41.4°","1","cos = " + fr("3","4") + "."),
 (8,"(a)","10.88 cm","3","M1 81 + 121 − 198 cos 65°. A1 118.3… A1 10.88."), (8,"(b)","48.6°","2","M1 sin R = 9 sin 65° ÷ their QR. A1 48.5–48.6."),
 (9,"","13.15 cm","4","M1 AC² = 36 + 64 − 96 cos 120°. A1 AC² = 148. M1 AD² = 148 + 25. A1 13.15."),
 (10,"","x = 5.78","5","M1 49 = x² + (x + 2)² − 2x(x + 2) cos 60°. M1 49 = x² + 2x + 4. A1 x² + 2x − 45 = 0. M1 formula or completing the square. A1 5.78 (rejects negative)."),
]
check(Q, MS)
