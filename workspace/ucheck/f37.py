from qh import *
from math import isclose
META = {"tier": "Foundation", "part": "Part 2", "num": 37, "name": "Speed, density & pressure", "calc": True}
assert 150/3 == 50 and 45*4 == 180 and 210/70 == 3 and 40/0.5 == 80
assert 600/75 == 8 and 20*2.7 == 54 and isclose(156/7.8, 20) and 240/1.5 == 160 and 50*3 == 150
assert 120/1.5 == 80 and isclose(72*50/60, 60) and isclose(35/84*60, 25) and isclose(15*3.6, 54) and round(500/64, 2) == 7.81
assert (9*60 + 40 + 25) == 10*60 + 5
assert 120/80 + 40/40 == 2.5 and 160/2.5 == 64 and (80 + 40)/2 == 60
assert isclose(6/(32/60), 11.25) and isclose(9/(50/60), 10.8) and isclose(9/11.25*60, 48)
assert isclose(180/(0.5*0.6), 600) and isclose(180/(0.3*0.5), 1200)
assert (300*8 + 200*3)/500 == 6
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [1,1,1,1], part("a", "A coach travels 150 km in 3 hours. Work out its average speed.", 1, ans=U("km/h"), sp=0),
   part("b", "A car travels at 45 mph for 4 hours. How far does it travel?", 1, ans=U("miles"), sp=0),
   part("c", "A train travels 210 km at 70 km/h. How long does it take?", 1, ans=U("hours"), sp=0),
   part("d", "A cyclist travels 40 km in 30 minutes. Work out her speed in km/h.", 1, ans=U("km/h"), sp=0)),
 Q("Good", [2,1,1], stem("density = mass ÷ volume"), part("a", "A block has mass 600 g and volume 75 cm³. Work out its density.", 2, ans=U("g/cm³")),
   part("b", "A piece of metal has volume 20 cm³ and density 2.7 g/cm³. Work out its mass.", 1, ans=U("g"), sp=0),
   part("c", "A bar has mass 156 g and density 7.8 g/cm³. Work out its volume.", 1, ans=U("cm³"), sp=0)),
 Q("Good", [2,1], stem("pressure = force ÷ area"), part("a", "A force of 240 N acts on an area of 1.5 m². Work out the pressure.", 2, ans=U("N/m²")),
   part("b", "The pressure is 50 N/m² on an area of 3 m². Work out the force.", 1, ans=U("N"), sp=0)),
 Q("Great", [2,2], part("a", "A car travels 120 km in 1 hour 30 minutes. Work out its average speed.", 2, ans=U("km/h")),
   part("b", "A bus travels for 50 minutes at 72 km/h. How far does it travel?", 2, ans=U("km"))),
 Q("Great", [2,1], stem("A train travels 35 km at an average speed of 84 km/h."), part("a", "How many minutes does the journey take?", 2, ans=U("minutes")),
   part("b", "The train leaves at 09:40. At what time does it arrive?", 1, sp=0)),
 Q("Great", [2,2], part("a", "Change 15 m/s into km/h.", 2, ans=U("km/h")),
   part("b", "A solid cube has sides of 4 cm and a mass of 0.5 kg. Work out its density in g/cm³. Give your answer to 2 decimal places.", 2, ans=U("g/cm³"))),
 Q("Killer", [4,1], stem("Sam drives 120 km at an average speed of 80 km/h.", "He then drives another 40 km at an average speed of 40 km/h."),
   part("a", "Work out his average speed for the whole journey.", 4, ans=U("km/h"), sp=3), part("b", "Explain why the answer is not 60 km/h.", 1, ans="", lines=1)),
 Q("Killer", [3,1], stem("Jo runs 6 km in 32 minutes. Kai runs 9 km in 50 minutes."), part("a", "Who runs at the greater average speed? Show your working.", 3, ans="", sp=2),
   part("b", "At her speed, how many minutes would Jo take to run 9 km?", 1, ans=U("minutes"), sp=0)),
 Q("Killer", [2,2,1], stem("A box has a weight (force) of 180 N. It is a cuboid measuring 0.5 m by 0.6 m by 0.3 m."),
   part("a", "The box rests on its 0.5 m by 0.6 m face. Work out the pressure on the floor.", 2, ans=U("N/m²")),
   part("b", "The box is turned to rest on its 0.3 m by 0.5 m face. Work out the new pressure and say what has happened to it.", 2, ans=U("N/m²")),
   part("c", "What happens to the pressure if the force is doubled and the area stays the same?", 1, ans="", sp=0)),
 Q("Killer", [4], stem("An alloy is made from 300 cm³ of metal A, with density 8 g/cm³, and 200 cm³ of metal B, with density 3 g/cm³."),
   whole("Work out the density of the alloy.", 4, ans=U("g/cm³"), sp=3)),
]
MS = [
 (1,"(a)","50 km/h","1",""), (1,"(b)","180 miles","1",""), (1,"(c)","3 hours","1",""), (1,"(d)","80 km/h","1",""),
 (2,"(a)","8 g/cm³","2","M1 600 ÷ 75. A1 cao."), (2,"(b)","54 g","1",""), (2,"(c)","20 cm³","1",""),
 (3,"(a)","160 N/m²","2","M1 240 ÷ 1.5. A1 cao."), (3,"(b)","150 N","1",""),
 (4,"(a)","80 km/h","2","M1 120 ÷ 1.5. A1 cao. (120 ÷ 1.3 is M0.)"), (4,"(b)","60 km","2","M1 72 × " + fr("50","60") + ". A1 cao."),
 (5,"(a)","25 minutes","2","M1 35 ÷ 84 (0.416… h). A1 cao."), (5,"(b)","10:05","1","Ft their (a)."),
 (6,"(a)","54 km/h","2","M1 15 × 3600 ÷ 1000. A1 cao."), (6,"(b)","7.81 g/cm³","2","M1 500 ÷ 64. A1 7.81 (accept 7.8)."),
 (7,"(a)","64 km/h","4","M1 120 ÷ 80 = 1.5 h. M1 40 ÷ 40 = 1 h. M1 160 ÷ 2.5. A1 cao."), (7,"(b)","He spends longer at 80 km/h than at 40 km/h","1",""),
 (8,"(a)","Jo (11.25 km/h vs 10.8 km/h)","3","M1 one speed in the same units. M1 both. A1 Jo, with values."), (8,"(b)","48 minutes","1",""),
 (9,"(a)","600 N/m²","2","M1 area 0.3 m², 180 ÷ 0.3. A1 cao."), (9,"(b)","1200 N/m²: it has doubled","2","M1 180 ÷ 0.15. A1 1200 and doubled."), (9,"(c)","It doubles","1",""),
 (10,"","6 g/cm³","4","M1 300 × 8 = 2400 g. M1 200 × 3 = 600 g. M1 3000 ÷ 500. A1 cao."),
]
check(Q, MS)
