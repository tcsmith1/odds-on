from qh import *
META = {"tier": "Higher", "part": "Part 2", "num": 50, "name": "Real-life & motion graphs", "calc": True}
assert 15/0.5 == 30 and 15/0.75 == 20 and 30/0.75 == 40 and 0.25*30 == 7.5 and 15 + 15 + 30 == 60 and 60/2.5 == 24
assert 12/4 == 3 and 0.5*4*12 + 6*12 + 0.5*6*12 == 132 and 12/6 == 2 and 132/16 == 8.25
assert (140 - 40)/4 == 25 and 40 + 25*2.5 == 102.5 and all((40 + 25*hh < 30*hh) == (hh > 8) for hh in (7, 9, 10))
vv = lambda tt: 0.25*tt**2; assert 2*0.25*4 == 2
assert 2/2*(vv(0) + 2*(vv(2) + vv(4) + vv(6)) + vv(8)) == 44 and 44 > 0.25*8**3/3
assert 0.5*5*8 + 8*20 == 180
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [1,1,2,1], stem("Leo cycles from home to a lake and back. The graph shows his journey."), img("n50_dt", 230),
   part("a", "How far from home was Leo at 9:15?", 1, ans=U("km"), sp=0), part("b", "For how long did Leo stop?", 1, ans=U("minutes"), sp=0),
   part("c", "Work out Leo's speed, in km/h, between 9:00 and 9:30", 2, ans=U("km/h")), part("d", "At what time did Leo get home?", 1, sp=0)),
 Q("Good", [2,1], stem("Use the graph in question 1."), part("a", "Work out Leo's speed, in km/h, on his way home.", 2, ans=U("km/h")),
   part("b", "Work out the total distance Leo travelled.", 1, ans=U("km"), sp=0)),
 Q("Good", [1,2], stem("Use the graph in question 1."), part("a", "On which part of the journey was Leo fastest? Give a reason.", 1, ans="", lines=1),
   part("b", "Work out Leo's average speed for the whole journey, including the stop.", 2, ans=U("km/h"))),
 Q("Great", [2,3], stem("The velocity–time graph shows the first 16 seconds of a car's journey."), img("n50_vt", 210),
   part("a", "Work out the acceleration of the car in the first 4 seconds.", 2, ans=U("m/s²")), part("b", "Work out the total distance travelled in the 16 seconds.", 3, ans=U("m"))),
 Q("Great", [1,2], stem("Use the graph in question 4."), part("a", "Work out the deceleration of the car between 10 and 16 seconds.", 1, ans=U("m/s²"), sp=0),
   part("b", "Work out the average speed of the car over the 16 seconds.", 2, ans=U("m/s"))),
 Q("Great", [1,1,1,1], stem("A plumber charges a fixed call-out fee plus an hourly rate. The cost is £40 for 0 hours and £140 for 4 hours, and the graph of cost against time is a straight line."),
   part("a", "Work out the hourly rate.", 1, ans="£", sp=0), part("b", "What does the 40 represent?", 1, ans="", lines=1),
   part("c", "Work out the cost of a 2½-hour job.", 1, ans="£", sp=0), part("d", "Another plumber charges £30 per hour with no fee. For which jobs is the first plumber cheaper?", 1, ans="", lines=1)),
 Q("Killer", [3,1], stem("The graph shows the velocity of a particle for the first 8 seconds."), img("n50_curve", 250),
   part("a", "By drawing a tangent, estimate the acceleration of the particle at 4 seconds.", 3, ans=U("m/s²")), part("b", "What does the gradient of a velocity–time graph represent?", 1, ans="", sp=0)),
 Q("Killer", [3,1], stem("Use the graph in question 7."), part("a", "Use 4 strips of equal width to estimate the distance travelled in the first 8 seconds.", 3, ans=U("m")),
   part("b", "Is your answer an overestimate or an underestimate? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [1,2,1], part("a", "What does the gradient of a distance–time graph represent?", 1, sp=0),
   part("b", "What does the area under a velocity–time graph represent? What are its units if time is in seconds and velocity in m/s?", 2, ans="", lines=2),
   part("c", "What does a horizontal line on a velocity–time graph show?", 1, sp=0)),
 Q("Killer", [4,1], stem("A cyclist starts from rest and accelerates steadily to 8 m/s in 5 seconds.", "She then travels at a constant 8 m/s for T seconds.", "She travels 180 m in total."),
   part("a", "Work out the value of T.", 4, ans="T =", sp=3), part("b", "Work out the total time of her journey.", 1, ans=U("s"), sp=0)),
]
MS = [
 (1,"(a)","7.5 km","1",""), (1,"(b)","30 minutes","1",""), (1,"(c)","30 km/h","2","M1 15 ÷ 0.5. A1 cao."), (1,"(d)","11:30","1",""),
 (2,"(a)","40 km/h","2","M1 30 ÷ 0.75. A1 cao."), (2,"(b)","60 km","1",""),
 (3,"(a)","On the way home: steepest line","1",""), (3,"(b)","24 km/h","2","M1 60 ÷ 2.5. A1 cao."),
 (4,"(a)","3 m/s²","2","M1 12 ÷ 4. A1 cao."), (4,"(b)","132 m","3","M1 splits into shapes (24, 72, 36) or trapezium. M1 adds areas. A1 cao."),
 (5,"(a)","2 m/s²","1",""), (5,"(b)","8.25 m/s","2","M1 their 132 ÷ 16. A1 ft."),
 (6,"(a)","£25","1",""), (6,"(b)","The fixed call-out fee","1",""), (6,"(c)","£102.50","1",""), (6,"(d)","Jobs longer than 8 hours","1",""),
 (7,"(a)","2 m/s² (accept 1.6 to 2.4)","3","M1 tangent drawn at t = 4. M1 rise ÷ run from the tangent. A1 in range."), (7,"(b)","Acceleration","1",""),
 (8,"(a)","44 m","3","M1 v at 0, 2, 4, 6, 8 (0, 1, 4, 9, 16). M1 trapezium areas added. A1 cao."), (8,"(b)","Overestimate: the curve lies below the straight tops of the strips","1",""),
 (9,"(a)","Speed","1",""), (9,"(b)","Distance travelled, in metres","2","B1 distance. B1 m."), (9,"(c)","Constant velocity (zero acceleration)","1",""),
 (10,"(a)","T = 20","4","M1 ½ × 5 × 8 = 20 m. M1 20 + 8T = 180. M1 8T = 160. A1 cao."), (10,"(b)","25 s","1","Ft 5 + their T."),
]
check(Q, MS)
