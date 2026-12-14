from qh import *
import math
META = {"tier": "Higher", "num": 27, "name": "Speed, density & pressure", "calc": True}
assert 150/2.5 == 60 and 90/60 == 1.5 and 8*25 == 200 and 120/2.4 == 50
assert 600/1.5 == 400 and 72*1000/3600 == 20
assert 45/60 + 30/40 == 1.5 and 75/1.5 == 50
assert 2.7*1e6/1000 == 2700 and 5*3.6 == 18 and round(750*0.92) == 690
assert (40*9 + 60*4)/100 == 6
assert 300/(0.5*1) == 600 and 300/(2*1) == 150
assert 80/(12-2) == 8 and round((8 - 80/12)*60) == 80
assert 400/5 == 80 and round(8 + 400/5.5, 1) == 80.7 and 19.8/3.6 == 5.5
V = math.pi*0.25*2*1000; assert round(V, 1) == 1570.8 and round(V/15, 1) == 104.7
Q = [
 Q("Good", [2,1], stem("A car travels 150 km in 2.5 hours."), part("a", "Work out its average speed.", 2, ans="Answer ________ km/h"), part("b", "At the same average speed, how long would it take to travel 90 km? Give your answer in hours and minutes.", 1, ans="Answer ______ h ______ min", sp=1)),
 Q("Good", [2,1], part("a", "A metal has a density of 8 g/cm³. Work out the mass of 25 cm³ of the metal.", 2, ans="Answer ________ g"), part("b", "A stone has a mass of 120 g and a density of 2.4 g/cm³. Work out its volume.", 1, ans="Answer ________ cm³", sp=1)),
 Q("Good", [2,2], part("a", "A force of 600 N acts on an area of 1.5 m². Work out the pressure.<br>pressure = " + fr("force", "area"), 2, ans="Answer ________ N/m²"), part("b", "Change 72 km/h into metres per second.", 2, ans="Answer ________ m/s")),
 Q("Great", [4], stem("Fay drives 45 km at an average speed of 60 km/h. She then drives 30 km at an average speed of 40 km/h."), whole("Work out her average speed for the whole journey.", 4, ans="Answer ________ km/h", sp=3)),
 Q("Great", [2,1,2], part("a", "Change 2.7 g/cm³ into kg/m³.", 2, ans="Answer ________ kg/m³"), part("b", "Change 5 m/s into km/h.", 1, ans="Answer ________ km/h", sp=1),
   part("c", "Oil has a density of 0.92 g/cm³. Work out the mass of 750 cm³ of oil.", 2, ans="Answer ________ g")),
 Q("Great", [4], stem("An alloy is made by mixing 40 cm³ of metal A with 60 cm³ of metal B.", "Metal A has a density of 9 g/cm³. Metal B has a density of 4 g/cm³."), whole("Work out the density of the alloy.", 4, ans="Answer ________ g/cm³", sp=3)),
 Q("Killer", [4], stem("A solid cuboid measures 2 m by 0.5 m by 1 m. It has a weight of 300 N. It can rest on any of its faces."), whole("Work out the greatest pressure and the least pressure it can exert on the ground.", 4, ans="Greatest ________ N/m² &nbsp;&nbsp; Least ________ N/m²", sp=3)),
 Q("Killer", [3,1], stem("An empty 80 litre tank is filled from a tap at 12 litres per minute. At the same time, water leaks out at 2 litres per minute."), part("a", "How long does it take to fill the tank?", 3, ans="Answer ________ minutes", sp=2),
   part("b", "The leak is fixed. How much sooner would the tank be full? Give your answer in minutes and seconds.", 1, ans="Answer ______ min ______ s", sp=1)),
 Q("Killer", [4], stem("Gus and Hal run a 400 m race.", "Gus runs at a constant 5 m/s. Hal runs at a constant 19.8 km/h but starts 8 seconds after Gus."), whole("Who finishes first? You must show your working.", 4, sp=3)),
 Q("Killer", [5], stem("A cylindrical tank has radius 0.5 m and height 2 m. It is filled with water at 15 litres per minute.", "1 m³ = 1000 litres"), whole("How long does it take to fill the empty tank? Give your answer in hours and minutes, to the nearest minute.", 5, ans="Answer ______ h ______ min", sp=3)),
]
MS = [
 (1,"(a)","60 km/h","2","M1 150 ÷ 2.5. A1 cao."), (1,"(b)","1 h 30 min","1",""),
 (2,"(a)","200 g","2","M1 8 × 25. A1 cao."), (2,"(b)","50 cm³","1",""),
 (3,"(a)","400 N/m²","2","M1 600 ÷ 1.5. A1 cao."), (3,"(b)","20 m/s","2","M1 72 × 1000 ÷ 3600. A1 cao."),
 (4,"","50 km/h","4","M1 45 ÷ 60 = 0.75 h. M1 30 ÷ 40 = 0.75 h. M1 75 ÷ 1.5. A1 cao. Answer 50 from averaging 60 and 40 scores 0."),
 (5,"(a)","2700 kg/m³","2","M1 × 1 000 000 ÷ 1000. A1 cao."), (5,"(b)","18 km/h","1",""), (5,"(c)","690 g","2","M1 0.92 × 750. A1 cao."),
 (6,"","6 g/cm³","4","M1 40 × 9 = 360. M1 60 × 4 = 240. M1 600 ÷ 100. A1 cao."),
 (7,"","Greatest 600 N/m², least 150 N/m²","4","M1 smallest face 0.5 m². A1 600. M1 largest face 2 m². A1 150."),
 (8,"(a)","8 minutes","3","M1 net rate 10 litres per minute. M1 80 ÷ 10. A1 cao."), (8,"(b)","1 min 20 s","1","80 ÷ 12 = 6 min 40 s."),
 (9,"","Gus finishes first: 80 s against 80.7 s","4","M1 400 ÷ 5 = 80. M1 19.8 km/h = 5.5 m/s. M1 8 + 400 ÷ 5.5 (= 80.7). A1 conclusion from correct times."),
 (10,"","1 h 45 min","5","M1 π × 0.5² × 2. A1 1.5708 m³. M1 × 1000 (1570.8 litres). M1 ÷ 15 (104.7 min). A1 1 h 45 min."),
]
check(Q, MS)
