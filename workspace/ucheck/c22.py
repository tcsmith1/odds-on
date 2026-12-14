from qh import *
import math
import ufigs; ufigs.all22()
META = {"tier": "Higher", "num": 22, "name": "Volume & surface area", "calc": True}
pi = math.pi
assert 5*4*3 == 60 and 2*(20+15+12) == 94
assert round(160*pi, 1) == 502.7 and round(80*pi, 1) == 251.3
assert 0.5*6*4*10 == 120 and 2*12 + 10*(5+5+6) == 184
assert round(288*pi, 1) == 904.8 and round(144*pi, 1) == 452.4
assert math.hypot(5, 12) == 13 and round(100*pi, 1) == 314.2 and round(65*pi, 1) == 204.2
assert round(60000/(400*pi), 1) == 47.7
assert 9*8 + 18 == 90 and round(90*pi, 1) == 282.7
r = (375/pi)**(1/3); assert round(r, 2) == 4.92 and round(4*pi*r*r, 0) == 305
assert round((432-16)*pi/3, 1) == 435.6
assert int(1000/(4/3*pi*1.5**3)) == 70
Q = [
 Q("Good", [1,2], stem("A cuboid measures 5 cm by 4 cm by 3 cm."), part("a", "Work out the volume of the cuboid.", 1, ans="Answer ________ cm³", sp=0), part("b", "Work out the total surface area of the cuboid.", 2, ans="Answer ________ cm²")),
 Q("Good", [2,2], stem("A cylinder has radius 4 cm and height 10 cm."), part("a", "Work out the volume of the cylinder. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm³"), part("b", "Work out the area of the curved surface of the cylinder. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm²")),
 Q("Good", [2,3], stem("The diagram shows a prism. Its cross-section is an isosceles triangle with base 6 cm and height 4 cm."), img("u22_prism", 165), part("a", "Work out the volume of the prism.", 2, ans="Answer ________ cm³"), part("b", "Work out the total surface area of the prism.", 3, ans="Answer ________ cm²", sp=2)),
 Q("Great", [2,2], stem("A sphere has radius 6 cm."), part("a", "Work out the volume of the sphere. Give your answer in terms of π.", 2, ans="Answer ________ cm³"), part("b", "Work out the surface area of the sphere. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm²")),
 Q("Great", [1,2,2], stem("A cone has base radius 5 cm and perpendicular height 12 cm."), part("a", "Work out the slant height of the cone.", 1, ans="Answer ________ cm", sp=0), part("b", "Work out the volume of the cone. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm³"), part("c", "Work out the curved surface area of the cone. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm²")),
 Q("Great", [3], stem("A cuboid tank measures 50 cm by 40 cm by 30 cm. It is full of water.", "All the water is poured into an empty cylinder of radius 20 cm."), whole("Work out the depth of the water in the cylinder. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 Q("Killer", [4], stem("A solid is made from a cylinder and a hemisphere. The cylinder has radius 3 cm and height 8 cm."), img("u22_caps", 150), whole("Work out the volume of the solid. Give your answer to 1 decimal place.", 4, ans="Answer ________ cm³", sp=2)),
 Q("Killer", [3,1], stem("A sphere has a volume of 500 cm³."), part("a", "Work out the radius of the sphere. Give your answer to 3 significant figures.", 3, ans="Answer ________ cm", sp=2), part("b", "Work out the surface area of the sphere. Give your answer to the nearest whole number.", 1, ans="Answer ________ cm²", sp=1)),
 Q("Killer", [4], stem("A frustum is made by removing a small cone from a large cone.", "The large cone has base radius 6 cm and height 12 cm. The small cone has base radius 2 cm and height 4 cm."), img("u22_frust", 140),
   whole("Work out the volume of the frustum. Give your answer to 1 decimal place.", 4, ans="Answer ________ cm³", sp=2)),
 Q("Killer", [4], stem("A solid metal cube has sides of 10 cm. It is melted down and made into spheres, each of radius 1.5 cm."), whole("What is the greatest number of complete spheres that can be made?", 4, sp=2)),
]
MS = [
 (1,"(a)","60 cm³","1",""), (1,"(b)","94 cm²","2","M1 2 × (20 + 15 + 12). A1 cao."),
 (2,"(a)","502.7 cm³","2","M1 π × 4² × 10. A1 502.65… rounded (160π)."), (2,"(b)","251.3 cm²","2","M1 2 × π × 4 × 10. A1 251.32… rounded (80π)."),
 (3,"(a)","120 cm³","2","M1 ½ × 6 × 4 × 10. A1 cao."), (3,"(b)","184 cm²","3","B1 sloping side 5 cm (Pythagoras). M1 2 × 12 + 10 × (5 + 5 + 6). A1 cao."),
 (4,"(a)","288π cm³","2","M1 4/3 × π × 6³. A1 cao."), (4,"(b)","452.4 cm²","2","M1 4 × π × 6². A1 452.38… rounded (144π)."),
 (5,"(a)","13 cm","1",""), (5,"(b)","314.2 cm³","2","M1 ⅓ × π × 5² × 12. A1 314.15… rounded (100π)."), (5,"(c)","204.2 cm²","2","M1 π × 5 × 13 (ft their slant height). A1 204.20… rounded (65π)."),
 (6,"","47.7 cm","3","M1 volume 60 000 cm³. M1 60 000 ÷ (π × 20²). A1 47.74… rounded."),
 (7,"","282.7 cm³","4","M1 π × 3² × 8 (= 72π). M1 ½ × 4/3 × π × 3³ (= 18π). M1 adding. A1 282.74… rounded (90π)."),
 (8,"(a)","4.92 cm","3","M1 4/3 πr³ = 500. M1 r³ = 375/π (119.36…). A1 4.92 (4.923…)."), (8,"(b)","305 cm²","1","Ft their radius."),
 (9,"","435.6 cm³","4","M1 ⅓ × π × 6² × 12 (= 144π). M1 ⅓ × π × 2² × 4 (= 16π/3). M1 subtracting. A1 435.63… rounded."),
 (10,"","70","4","B1 cube volume 1000. M1 4/3 × π × 1.5³ (= 14.137…). M1 1000 ÷ their sphere volume (70.7…). A1 70 (must round down)."),
]
check(Q, MS)
