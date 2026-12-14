from qh import *
from math import sin, cos, tan, asin, acos, atan, radians as r, degrees as dg
META = {"tier": "Foundation", "part": "Part 2", "num": 47, "name": "Trigonometry: SOH CAH TOA", "calc": True}
R1 = lambda v, d=1: round(v, d)
assert R1(sin(r(35)), 3) == 0.574 and R1(tan(r(62)), 3) == 1.881 and R1(dg(acos(0.4))) == 66.4 and R1(dg(asin(0.75))) == 48.6
assert R1(12*sin(r(40)), 2) == 7.71 and R1(20*cos(r(50)), 2) == 12.86
assert R1(9*tan(r(32)), 2) == 5.62 and R1(15*cos(r(55)), 2) == 8.60
assert R1(dg(asin(0.7))) == 44.4 and R1(dg(atan(8/5))) == 58.0 and R1(6/sin(r(25)), 2) == 14.20
assert R1(5.5*sin(r(72)), 2) == 5.23 and R1(5.5*cos(r(72)), 2) == 1.70
assert R1(dg(atan(0.9/7))) == 7.3
assert R1(35*sin(r(48))) == 26.0 and R1(50*sin(r(48))) == 37.2
assert 14*0.5 == 7 and 18*0.5 == 9
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [1,1,1], img("nf47_name", 140), stem("For the angle θ, which side is"), part("a", "the hypotenuse?", 1, sp=0), part("b", "the opposite side?", 1, sp=0), part("c", "the adjacent side?", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Use your calculator."), part("a", "Work out sin 35° to 3 decimal places.", 1, sp=0), part("b", "Work out tan 62° to 3 decimal places.", 1, sp=0),
   part("c", "Find the angle x if cos x = 0.4. Give your answer to 1 decimal place.", 1, ans="x =", sp=0), part("d", "Find the angle x if sin x = 0.75. Give your answer to 1 decimal place.", 1, ans="x =", sp=0)),
 Q("Good", [3,2], stem("Work out the length x in each triangle. Give your answers to 2 decimal places."), part("a", img("nf47_q3a", 130), 3, ans=U("cm"), sp=1),
   part("b", img("nf47_q3b", 140), 2, ans=U("cm"), sp=1)),
 Q("Great", [2,2], stem("Work out the length x in each triangle. Give your answers to 2 decimal places."), part("a", img("nf47_q4a", 120), 2, ans=U("cm"), sp=1),
   part("b", img("nf47_q4b", 140), 2, ans=U("cm"), sp=1)),
 Q("Great", [2,2], stem("Work out the angle θ in each triangle. Give your answers to 1 decimal place."), part("a", img("nf47_q5a", 140), 2, ans="θ =", sp=1),
   part("b", img("nf47_q5b", 160), 2, ans="θ =", sp=1)),
 Q("Great", [3], img("nf47_q6", 120), whole("Work out the length x. Give your answer to 2 decimal places.", 3, ans=U("cm"), sp=2)),
 Q("Killer", [3,1], stem("A ladder 5.5 m long leans against a vertical wall. It makes an angle of 72° with the horizontal ground."),
   part("a", "How far up the wall does the ladder reach? Give your answer to 2 decimal places.", 3, ans=U("m")), part("b", "How far is the foot of the ladder from the wall?", 1, ans=U("m"), sp=0)),
 Q("Killer", [3,1], stem("A wheelchair ramp rises 0.9 m over a horizontal distance of 7 m."), part("a", "Work out the angle the ramp makes with the horizontal. Give your answer to 1 decimal place.", 3, ans=U("°")),
   part("b", "The angle must be less than 8°. Is the ramp safe? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [3,1], stem("A kite is flying on a straight 35 m string. The string makes an angle of 48° with the horizontal ground."),
   part("a", "How high is the kite above the ground? Give your answer to 1 decimal place.", 3, ans=U("m")), part("b", "The string is let out to 50 m at the same angle. How high is the kite now?", 1, ans=U("m"), sp=0)),
 Q("Killer", [2,2,1], stem("Do not use a calculator for this question. &nbsp; sin 30° = 0.5 &nbsp;&nbsp; tan 45° = 1 &nbsp;&nbsp; cos 60° = 0.5"),
   part("a", "A right-angled triangle has hypotenuse 14 cm and an angle of 30°. Work out the side opposite the 30° angle.", 2, ans=U("cm")),
   part("b", "A right-angled triangle has an angle of 45°. The side adjacent to it is 9 cm. Work out the opposite side.", 2, ans=U("cm")),
   part("c", "A right-angled triangle has hypotenuse 18 cm and an angle of 60°. Work out the side adjacent to the 60° angle.", 1, ans=U("cm"), sp=0)),
]
MS = [
 (1,"(a)","r","1",""), (1,"(b)","p","1",""), (1,"(c)","q","1",""),
 (2,"(a)","0.574","1",""), (2,"(b)","1.881","1",""), (2,"(c)","66.4°","1",""), (2,"(d)","48.6°","1",""),
 (3,"(a)","7.71 cm","3","M1 sin 40° = " + fr("x","12") + ". M1 x = 12 × sin 40°. A1 cao."), (3,"(b)","12.86 cm","2","M1 20 × cos 50°. A1 cao."),
 (4,"(a)","5.62 cm","2","M1 9 × tan 32°. A1 cao."), (4,"(b)","8.60 cm","2","M1 15 × cos 55°. A1 cao (accept 8.6)."),
 (5,"(a)","44.4°","2","M1 sin θ = " + fr("7","10") + ". A1 cao."), (5,"(b)","58.0°","2","M1 tan θ = " + fr("8","5") + ". A1 cao."),
 (6,"","14.20 cm","3","M1 sin 25° = " + fr("6","x") + ". M1 x = 6 ÷ sin 25°. A1 14.20 (accept 14.2)."),
 (7,"(a)","5.23 m","3","M1 sin 72° = " + fr("h","5.5") + ". M1 5.5 × sin 72°. A1 cao."), (7,"(b)","1.70 m","1","5.5 × cos 72°."),
 (8,"(a)","7.3°","3","M1 tan θ = " + fr("0.9","7") + ". M1 tan<sup>−1</sup>. A1 cao."), (8,"(b)","Yes: 7.3° is less than 8°","1","Ft their (a)."),
 (9,"(a)","26.0 m","3","M1 sin 48° = " + fr("h","35") + ". M1 35 × sin 48°. A1 cao."), (9,"(b)","37.2 m","1",""),
 (10,"(a)","7 cm","2","M1 14 × 0.5. A1 cao."), (10,"(b)","9 cm","2","M1 9 × 1. A1 cao."), (10,"(c)","9 cm","1",""),
]
check(Q, MS)
