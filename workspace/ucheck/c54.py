from qh import *
from sympy import sin, cos, tan, pi, sqrt, simplify, Rational as R, nsimplify
META = {"tier": "Higher", "part": "Part 2", "num": 54, "name": "Exact trig values", "calc": False}
d = lambda x: x*pi/180
E = lambda a, b: simplify(a - b) == 0
assert sin(d(30)) == R(1, 2) and cos(d(60)) == R(1, 2) and tan(d(45)) == 1 and cos(0) == 1
assert E(sin(d(60)), sqrt(3)/2) and E(tan(d(30)), sqrt(3)/3) and E(cos(d(30)), sqrt(3)/2)
assert 10*sin(d(30)) == 5 and E(3/cos(d(60)), 6)
assert E(sin(d(30)) + cos(d(60)), 1) and E(tan(d(45))*sin(d(90)), 1) and E(2*cos(d(30)), sqrt(3))
assert E(4/cos(d(60)), 8) and E(8*sin(d(60)), 4*sqrt(3))
assert E(sin(d(60))**2 + cos(d(60))**2, 1) and E(sin(d(60))/cos(d(60)), tan(d(60)))
assert E(6*sqrt(2)*cos(d(45)), 6) and R(1, 2)*36 == 18 and E(12 + 6*sqrt(2), 6 + 6 + 6*sqrt(2))
assert E(R(1, 2)*4*4*sin(d(60)), 4*sqrt(3)) and E(4*sin(d(60)), 2*sqrt(3))
assert E((tan(d(60)) - tan(d(30)))/(1 + tan(d(60))*tan(d(30))), sqrt(3)/3)
F = fr
Q = [
 Q("Good", [1,1,1,1], stem("Write down the exact value of"), part("a", "sin 30°", 1, sp=0), part("b", "cos 60°", 1, sp=0), part("c", "tan 45°", 1, sp=0), part("d", "cos 0°", 1, sp=0)),
 Q("Good", [1,1,1], stem("Write down the exact value of"), part("a", "sin 60°", 1, sp=0), part("b", "tan 30°", 1, sp=0), part("c", "cos 30°", 1, sp=0)),
 Q("Good", [2,2], part("a", "A right-angled triangle has hypotenuse 10 cm and an angle of 30°. Work out the exact length of the side opposite the 30° angle.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm"),
   part("b", "A right-angled triangle has an angle of 60°. The side adjacent to it is 3 cm. Work out the length of the hypotenuse.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm")),
 Q("Great", [1,1,1], stem("Work out the exact value of"), part("a", "sin 30° + cos 60°", 1, sp=0), part("b", "tan 45° × sin 90°", 1, sp=0), part("c", "2 cos 30°", 1, sp=0)),
 Q("Great", [2,2], stem("A right-angled triangle has an angle of 60°. The side adjacent to this angle is 4 cm."),
   part("a", "Work out the length of the hypotenuse.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm"),
   part("b", "Work out the exact length of the side opposite the 60° angle. Give your answer as a surd.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm")),
 Q("Great", [1,1,1,1], stem("Find x, where 0° ≤ x ≤ 90°."), part("a", "sin x = " + F("1", "2"), 1, ans="x =", sp=0), part("b", "tan x = " + rt("3"), 1, ans="x =", sp=0),
   part("c", "cos x = " + F(rt("2"), "2"), 1, ans="x =", sp=0), part("d", "cos x = 0", 1, ans="x =", sp=0)),
 Q("Killer", [2,2], part("a", "Show that sin² 60° + cos² 60° = 1", 2, ans="", sp=2), part("b", "Show that " + F("sin 60°", "cos 60°") + " = tan 60°", 2, ans="", sp=2)),
 Q("Killer", [3,1,1], stem("A right-angled triangle has an angle of 45° and hypotenuse 6" + rt("2") + " cm."),
   part("a", "Show that the other two sides are each 6 cm.", 3, ans="", sp=2), part("b", "Work out the area of the triangle.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm²", sp=0),
   part("c", "Work out the exact perimeter of the triangle.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0)),
 Q("Killer", [3,1], stem("An equilateral triangle has sides of 4 cm."), part("a", "Show that its area is 4" + rt("3") + " cm².", 3, ans="", sp=2),
   part("b", "Work out the exact height of the triangle.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0)),
 Q("Killer", [5], whole("Work out the exact value of &nbsp; " + F("tan 60° − tan 30°", "1 + tan 60° × tan 30°") + "<br>Give your answer with a rational denominator.", 5, sp=3)),
]
MS = [
 (1,"(a)",F("1","2"),"1",""), (1,"(b)",F("1","2"),"1",""), (1,"(c)","1","1",""), (1,"(d)","1","1",""),
 (2,"(a)",F(rt("3"),"2"),"1",""), (2,"(b)",F(rt("3"),"3") + " (or " + F("1", rt("3")) + ")","1",""), (2,"(c)",F(rt("3"),"2"),"1",""),
 (3,"(a)","5 cm","2","M1 10 × sin 30°. A1 cao."), (3,"(b)","6 cm","2","M1 3 ÷ cos 60°. A1 cao."),
 (4,"(a)","1","1",""), (4,"(b)","1","1",""), (4,"(c)",rt("3"),"1",""),
 (5,"(a)","8 cm","2","M1 cos 60° = " + F("4","h") + ". A1 cao."), (5,"(b)","4" + rt("3") + " cm","2","M1 8 sin 60° or 4 tan 60°. A1 cao."),
 (6,"(a)","30°","1",""), (6,"(b)","60°","1",""), (6,"(c)","45°","1",""), (6,"(d)","90°","1",""),
 (7,"(a)","Shown","2","M1 " + F("3","4") + " + " + F("1","4") + ". A1 = 1."), (7,"(b)","Shown","2","M1 " + F(rt("3"),"2") + " ÷ " + F("1","2") + ". A1 = " + rt("3") + " = tan 60°."),
 (8,"(a)","Shown","3","M1 6" + rt("2") + " × cos 45°. M1 6" + rt("2") + " × " + F(rt("2"),"2") + ". A1 = 6 (and the triangle is isosceles)."),
 (8,"(b)","18 cm²","1",""), (8,"(c)","12 + 6" + rt("2") + " cm","1",""),
 (9,"(a)","Shown","3","M1 ½ × 4 × 4 × sin 60° (or height 2" + rt("3") + "). M1 8 × " + F(rt("3"),"2") + ". A1 4" + rt("3") + "."), (9,"(b)","2" + rt("3") + " cm","1",""),
 (10,"",F(rt("3"),"3"),"5","B1 tan 60° = " + rt("3") + " and tan 30° = " + F("1", rt("3")) + ". M1 numerator " + F("2", rt("3")) + ". M1 denominator 2. M1 " + F("1", rt("3")) + " rationalised. A1 cao."),
]
check(Q, MS)
