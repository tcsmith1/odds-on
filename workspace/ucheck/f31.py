from qh import *
from math import isclose
META = {"tier": "Foundation", "part": "Part 2", "num": 31, "name": "Scale drawings & maps", "calc": True}
assert 4*3 == 12 and 6.5*3 == 19.5 and 21/3 == 7 and 13.5/3 == 4.5 and 1.5/3 == 0.5
assert 7*50/100 == 3.5 and 400/50 == 8 and 25000/100 == 250
assert 8*50000/100000 == 4 and 7*100000/50000 == 14
assert 6/1.5 == 4 and 4.5/1.5 == 3 and 4*3 == 12
assert isclose(3*10000/100000, 0.3)
assert isclose(9.6e5/120000, 8) and isclose(2.4*120000/100, 2880)
assert isclose(18.5*24/100, 4.44) and isclose(150/24, 6.25)
assert isclose(14*25000/100000, 3.5) and isclose(3.5/5*60, 42) and 15 + 42 == 57
assert isclose(6*2*4.5*2*4.8, 518.4)
Q = [
 Q("Good", [1,1,1,1,1], stem("A map uses the scale 1 cm represents 3 km."), part("a", "On the map, two villages are 4 cm apart. How far apart are they in real life?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; km", sp=0),
   part("b", "What real distance is shown by 6.5 cm?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; km", sp=0), part("c", "Two towns are 21 km apart. How far apart are they on the map?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0),
   part("d", "What map distance shows 13.5 km?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0), part("e", "What map distance shows 1.5 km?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0)),
 Q("Good", [2,1], stem("A floor plan uses the scale 1 cm represents 50 cm."), part("a", "A wall is 7 cm long on the plan. How long is the real wall in metres?", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; m"),
   part("b", "A real cupboard is 4 m wide. How wide is it on the plan?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0)),
 Q("Good", [1,1,1], part("a", "Write the scale 1 cm represents 5 m in the form 1 : n.", 1, sp=0), part("b", "Write the scale 1 cm represents 2 km in the form 1 : n.", 1, sp=0),
   part("c", "A map has scale 1 : 25 000. How many metres does 1 cm represent?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; m", sp=0)),
 Q("Great", [2,2], stem("A map has scale 1 : 50 000"), part("a", "Two farms are 8 cm apart on the map. Work out the real distance in km.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; km"),
   part("b", "A road is 7 km long. How long is it on the map?", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm")),
 Q("Great", [2,1], stem("A room is 6 m long and 4.5 m wide. A scale drawing uses 1 cm to represent 1.5 m."),
   part("a", "Work out the length and width of the room on the drawing.", 2, ans="______ cm by ______ cm"), part("b", "Work out the area of the room on the drawing.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm²", sp=0)),
 Q("Great", [2,2], part("a", "Which map shows more detail, one with scale 1 : 10 000 or one with scale 1 : 100 000? Explain.", 2, ans="", lines=2),
   part("b", "A path is 3 cm long on the 1 : 10 000 map. How long is it on the 1 : 100 000 map?", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm")),
 Q("Killer", [3,1], stem("A map has scale 1 : 120 000"), part("a", "Two towns are 9.6 km apart. How far apart are they on the map?", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm"),
   part("b", "A lake is 2.4 cm wide on the map. How wide is the real lake in metres?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; m", sp=0)),
 Q("Killer", [2,2], stem("A model of a van is made using the scale 1 : 24"), part("a", "The model is 18.5 cm long. Work out the length of the real van in metres.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; m"),
   part("b", "The real van is 1.5 m tall. Work out the height of the model in cm.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm")),
 Q("Killer", [4,1], stem("Jo plans a walk using a map with scale 1 : 25 000. On the map, her route is 14 cm long.", "She walks at 5 km/h."),
   part("a", "How many minutes will the walk take?", 4, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; minutes", sp=3),
   part("b", "Jo leaves at 10:15 am. Will she finish before 11:00 am? Show how you decide.", 1, ans="", lines=1)),
 Q("Killer", [5], stem("A garden plan uses the scale 1 cm represents 2 m. On the plan the garden is a rectangle 6 cm by 4.5 cm.", "Turf costs £4.80 per m²."),
   whole("Work out the cost of covering the whole garden with turf.", 5, ans="£", sp=3)),
]
MS = [
 (1,"(a)","12 km","1",""), (1,"(b)","19.5 km","1",""), (1,"(c)","7 cm","1",""), (1,"(d)","4.5 cm","1",""), (1,"(e)","0.5 cm","1",""),
 (2,"(a)","3.5 m","2","M1 7 × 50 = 350 cm. A1 cao."), (2,"(b)","8 cm","1",""),
 (3,"(a)","1 : 500","1",""), (3,"(b)","1 : 200 000","1",""), (3,"(c)","250 m","1",""),
 (4,"(a)","4 km","2","M1 8 × 50 000 = 400 000 cm. A1 cao."), (4,"(b)","14 cm","2","M1 700 000 ÷ 50 000. A1 cao."),
 (5,"(a)","4 cm by 3 cm","2","B1 B1."), (5,"(b)","12 cm²","1",""),
 (6,"(a)","1 : 10 000","2","B1 1 : 10 000. B1 1 cm shows a smaller real distance, so things are drawn bigger."), (6,"(b)","0.3 cm","2","M1 divides by 10 or finds 300 m. A1 cao."),
 (7,"(a)","8 cm","3","M1 9.6 km = 960 000 cm. M1 ÷ 120 000. A1 cao."), (7,"(b)","2880 m","1",""),
 (8,"(a)","4.44 m","2","M1 18.5 × 24 = 444 cm. A1 cao."), (8,"(b)","6.25 cm","2","M1 150 ÷ 24. A1 cao."),
 (9,"(a)","42 minutes","4","M1 14 × 25 000 = 350 000 cm. A1 3.5 km. M1 3.5 ÷ 5 = 0.7 hours. A1 42."), (9,"(b)","Yes, 10:57 am","1","Ft their (a)."),
 (10,"","£518.40","5","M1 real size 12 m and 9 m. A1 both. M1 area 108 m². M1 × 4.80. A1 cao."),
]
check(Q, MS)
