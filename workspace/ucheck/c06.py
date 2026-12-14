from qh import *
META = {"tier": "Higher", "num": 6, "name": "Units & conversions", "calc": True}
assert 3.6*1000 == 3600 and 4500/1000 == 4.5 and 250/1000 == 0.25
assert round(2 + 36/60, 2) == 2.6 and 0.45*60 == 27
assert round(75*1.17, 2) == 87.75 and round(130/1.17, 2) == 111.11
assert 2.5*10000 == 25000 and 0.3*1000000 == 300000
assert 90/3.6 == 25 and round(15*3.6, 1) == 54
assert 120*40*35 == 168000 and 168000/1000 == 168
assert round(1.8*1000/(5*60), 1) == 6.0
assert round(4.2*1000*0.8, 0) == 3360
Q = [
 Q("Good", [1,1,1], stem("Convert"), part("a", "3.6 kilograms to grams", 1, sp=0), part("b", "4500 ml to litres", 1, sp=0), part("c", "250 cm to metres", 1, sp=0)),
 Q("Good", [1,2], part("a", "Write 2 hours 36 minutes in hours, as a decimal.", 1, sp=0),
   part("b", "A film lasts 1.45 hours. Write this in hours and minutes.", 2, ans="Answer ______ hours ______ minutes")),
 Q("Good", [2,2], stem("£1 = €1.17"), part("a", "Change £75 to euros.", 2, ans="Answer €"), part("b", "Change €130 to pounds. Give your answer to the nearest penny.", 2, ans="Answer £")),
 Q("Great", [2,2], part("a", "Change 2.5 m² to cm²", 2, ans="Answer ________ cm²"), part("b", "Change 0.3 m³ to cm³", 2, ans="Answer ________ cm³")),
 Q("Great", [2,2], part("a", "Change 90 km/h to m/s", 2, ans="Answer ________ m/s"), part("b", "Change 15 m/s to km/h", 2, ans="Answer ________ km/h")),
 Q("Great", [4], stem("A cyclist rides 1.8 km in 5 minutes."), whole("Work out her average speed in metres per second.", 4, ans="Answer ________ m/s", sp=2)),
 Q("Killer", [5], stem("A fish tank is a cuboid 1.2 m long, 40 cm wide and 35 cm high.", "1 litre = 1000 cm³"),
   whole("Work out how many litres of water the tank holds when it is full.", 5, ans="Answer ________ litres", sp=3)),
 Q("Killer", [4], stem("Fuel costs 152.9p per litre.", "1 gallon = 4.55 litres"), whole("Work out the cost of 12 gallons of fuel. Give your answer in pounds.", 4, ans="Answer £", sp=2)),
 Q("Killer", [4], stem("Usain runs 100 m in 9.58 seconds. A cheetah runs at 110 km/h."), whole("Who is faster? Show how you decide.", 4, ans="", sp=3)),
 Q("Killer", [5], stem("A rectangular field is 0.24 km long and 150 m wide.", "Grass seed costs £3.20 per 10 m². 1 hectare = 10 000 m²"),
   part("a", "Work out the area of the field in hectares.", 2, ans="Answer ________ hectares"), part("b", "Work out the cost of grass seed for the whole field.", 3, ans="Answer £")),
]
assert round(152.9*4.55*12/100, 2) == 83.48
assert round(100/9.58*3.6, 1) == 37.6
assert 240*150 == 36000 and 36000/10000 == 3.6 and 36000/10*3.2 == 11520
MS = [
 (1,"(a)","3600 g","1",""), (1,"(b)","4.5 litres","1",""), (1,"(c)","2.5 m","1",""),
 (2,"(a)","2.6 hours","1",""), (2,"(b)","1 hour 27 minutes","2","M1 0.45 × 60. A1 cao."),
 (3,"(a)","€87.75","2","M1 75 × 1.17. A1 cao."), (3,"(b)","£111.11","2","M1 130 ÷ 1.17. A1 cao."),
 (4,"(a)","25 000 cm²","2","M1 × 10 000 (100²). A1 cao."), (4,"(b)","300 000 cm³","2","M1 × 1 000 000 (100³). A1 cao."),
 (5,"(a)","25 m/s","2","M1 90 000 ÷ 3600 or 90 ÷ 3.6. A1 cao."), (5,"(b)","54 km/h","2","M1 15 × 3600 ÷ 1000 or 15 × 3.6. A1 cao."),
 (6,"","6 m/s","4","M1 1.8 km = 1800 m. M1 5 minutes = 300 s. M1 1800 ÷ 300. A1 6."),
 (7,"","168 litres","5","B1 1.2 m = 120 cm. M1 volume formula used. M1 120 × 40 × 35 (= 168 000 cm³). M1 ÷ 1000. A1 168."),
 (8,"","£83.48","4","M1 12 × 4.55 (= 54.6 litres). M1 × 152.9 (= 8348.34p). M1 ÷ 100. A1 83.48."),
 (9,"","The cheetah: Usain 37.6 km/h (or cheetah 30.6 m/s)","4","M1 100 ÷ 9.58 (= 10.4 m/s). M1 × 3.6 or 110 ÷ 3.6. A1 37.6 km/h or 30.6 m/s. A1 correct conclusion."),
 (10,"(a)","3.6 hectares","2","M1 240 × 150 (= 36 000 m²). A1 3.6."), (10,"(b)","£11 520","3","M1 36 000 ÷ 10 (= 3600 lots). M1 × 3.20. A1 11 520. Ft their area."),
]
check(Q, MS)
