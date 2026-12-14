from qh import *
from math import pi, sqrt, isclose
META = {"tier": "Higher", "part": "Part 2", "num": 41, "name": "Circles, arcs & sectors", "calc": True}
r1 = lambda v, d=1: round(v, d)
assert r1(pi*36) == 113.1 and r1(12*pi) == 37.7 and r1(5*pi + 10) == 25.7
assert r1(40/(2*pi), 2) == 6.37 and r1(pi*(40/(2*pi))**2) == 127.3
assert r1(75/360*pi*64) == 41.9 and r1(75/360*16*pi) == 10.5 and r1(140/360*24*pi + 24) == 53.3
rr = sqrt(50/pi); assert r1(rr, 2) == 3.99 and r1(2*pi*rr) == 25.1
th = 30*360/(49*pi); assert r1(th) == 70.2 and r1(th/360*14*pi, 2) == 8.57
r8 = 15*360/(60*2*pi); assert r1(r8, 2) == 14.32 and r1(60/360*pi*r8**2) == 107.4
assert isclose(120/360*36, 12) and isclose(120/360*12, 4) and isclose(sqrt(12), 2*sqrt(3))
assert r1(100 - 25*pi, 2) == 21.46 and r1(20 + 5*pi, 2) == 35.71
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [2,2], stem("A circle has radius 6 cm."), part("a", "Work out the area of the circle. Give your answer to 1 decimal place.", 2, ans=U("cm²")),
   part("b", "Work out the circumference of the circle. Give your answer to 1 decimal place.", 2, ans=U("cm"))),
 Q("Good", [3], stem("The diagram shows a semicircle with diameter 10 cm."), img("n41_semi", 120), whole("Work out the perimeter of the semicircle. Give your answer to 1 decimal place.", 3, ans=U("cm"), sp=2)),
 Q("Good", [2,1], stem("A circle has circumference 40 cm."), part("a", "Work out the radius of the circle. Give your answer to 2 decimal places.", 2, ans=U("cm")),
   part("b", "Work out the area of the circle. Give your answer to 1 decimal place.", 1, ans=U("cm²"))),
 Q("Great", [2,2], stem("The diagram shows a sector of a circle, centre O, radius 8 cm, angle 75°."), img("n41_sec", 150),
   part("a", "Work out the area of the sector. Give your answer to 1 decimal place.", 2, ans=U("cm²")), part("b", "Work out the arc length. Give your answer to 1 decimal place.", 2, ans=U("cm"))),
 Q("Great", [3], whole("A sector of a circle has radius 12 cm and angle 140°.<br>Work out the perimeter of the sector. Give your answer to 1 decimal place.", 3, ans=U("cm"), sp=2)),
 Q("Great", [3], whole("A circle has area 50 cm².<br>Work out the circumference of the circle. Give your answer to 1 decimal place.", 3, ans=U("cm"), sp=2)),
 Q("Killer", [3,1], stem("A sector has radius 7 cm and area 30 cm²."), part("a", "Work out the angle of the sector. Give your answer to 1 decimal place.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °"),
   part("b", "Work out the arc length of the sector. Give your answer to 2 decimal places.", 1, ans=U("cm"))),
 Q("Killer", [3,1], stem("A sector has angle 60° and arc length 15 cm."), part("a", "Work out the radius. Give your answer to 2 decimal places.", 3, ans=U("cm")),
   part("b", "Work out the area of the sector. Give your answer to 1 decimal place.", 1, ans=U("cm²"))),
 Q("Killer", [2,2,1], stem("The diagram shows a sector of a circle, centre O, radius 6 cm, angle 120°."), img("n41_sec120", 140),
   part("a", "Work out the area of the sector. Give your answer in terms of π.", 2, ans=U("cm²")), part("b", "Work out the perimeter of the sector. Give your answer in terms of π.", 2, ans=U("cm")),
   part("c", "A circle has the same area as the sector. Work out its radius. Give your answer as a surd in its simplest form.", 1, ans=U("cm"))),
 Q("Killer", [4,3], stem("ABCD is a square of side 10 cm. A quarter circle, centre A, is drawn from B to D.", "The shaded region is inside the square but outside the quarter circle."), img("n41_sq", 170),
   part("a", "Work out the area of the shaded region. Give your answer to 2 decimal places.", 4, ans=U("cm²")),
   part("b", "Work out the perimeter of the shaded region. Give your answer to 2 decimal places.", 3, ans=U("cm"))),
]
MS = [
 (1,"(a)","113.1 cm²","2","M1 π × 6². A1 113.0–113.1."), (1,"(b)","37.7 cm","2","M1 2 × π × 6. A1 cao."),
 (2,"","25.7 cm","3","M1 π × 10 ÷ 2 (15.7…). M1 + 10. A1 25.7."),
 (3,"(a)","6.37 cm","2","M1 40 ÷ (2π). A1 cao."), (3,"(b)","127.3 cm²","1","Ft π × their r² (accept 127.3–127.5 from rounded r)."),
 (4,"(a)","41.9 cm²","2","M1 " + fr("75","360") + " × π × 8². A1 cao."), (4,"(b)","10.5 cm","2","M1 " + fr("75","360") + " × 2 × π × 8. A1 cao."),
 (5,"","53.3 cm","3","M1 " + fr("140","360") + " × 2 × π × 12 (29.3…). M1 + 24. A1 cao."),
 (6,"","25.1 cm","3","M1 r² = 50 ÷ π. M1 r = 3.989… and 2πr. A1 25.0–25.1."),
 (7,"(a)","70.2°","3","M1 " + fr("θ","360") + " × π × 49 = 30. M1 θ = 30 × 360 ÷ (49π). A1 70.1–70.2."), (7,"(b)","8.57 cm","1","Ft their θ."),
 (8,"(a)","14.32 cm","3","M1 " + fr("60","360") + " × 2πr = 15. M1 r = 15 × 6 ÷ (2π). A1 14.32."), (8,"(b)","107.4 cm²","1","Ft their r (accept 107.3–107.5)."),
 (9,"(a)","12π cm²","2","M1 " + fr("120","360") + " × π × 36. A1 cao."), (9,"(b)","4π + 12 cm","2","B1 arc 4π. B1 + 12."), (9,"(c)","2" + rt("3") + " cm","1","r² = 12."),
 (10,"(a)","21.46 cm²","4","M1 10² = 100. M1 " + fr("1","4") + " × π × 10² (78.5…). M1 subtracts. A1 21.46."),
 (10,"(b)","35.71 cm","3","M1 arc = " + fr("1","4") + " × 2π × 10 (15.7…). M1 + 10 + 10. A1 35.71 (accept 35.7)."),
]
check(Q, MS)
