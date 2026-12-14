from qh import *
META = {"tier": "Foundation", "num": 10, "name": "Metric units", "calc": True}
assert 3.5*100 == 350 and 2400/1000 == 2.4 and 750/1000 == 0.75 and 0.6*1000 == 600
assert 4*1000+250 == 4250 and 65/10 == 6.5 and 1.5*1000 == 1500
assert sorted([1.2, 1.25, 0.9, 0.999]) == [0.9, 0.999, 1.2, 1.25] and 1.2+0.45 == 1.65
assert divmod(2500, 200) == (12, 100) and 200-100 == 100
assert round(15.6/1.2) == 13 and 13+1 == 14 and round(13*1.3, 1) == 16.9
assert 3*10000 == 30000 and 45000/10000 == 4.5 and 2*1000 == 2000
assert 150/(5*3) == 10 and 150-7*15 == 45
assert 60/5*8 == 96 and 11/2.2 == 5 and 10/5*8 == 16
assert 50*40*30/1000 == 60 and 60000/750 == 80
Q = [
 Q("Good", [1,1,1,1], part("a", "Change 3.5 m into centimetres.", 1, ans="Answer ________ cm", sp=0), part("b", "Change 2400 g into kilograms.", 1, ans="Answer ________ kg", sp=0),
   part("c", "Change 750 ml into litres.", 1, ans="Answer ________ litres", sp=0), part("d", "Change 0.6 km into metres.", 1, ans="Answer ________ m", sp=0)),
 Q("Good", [1,1,1], part("a", "Change 4 km 250 m into metres.", 1, ans="Answer ________ m", sp=0), part("b", "Change 65 mm into centimetres.", 1, ans="Answer ________ cm", sp=0), part("c", "Change 1.5 tonnes into kilograms.", 1, ans="Answer ________ kg", sp=0)),
 Q("Good", [1,1,1], stem("Write down a sensible metric unit to measure"), part("a", "the mass of an apple", 1, sp=0), part("b", "the length of a football pitch", 1, sp=0), part("c", "the amount of water in a bath", 1, sp=0)),
 Q("Great", [2,1], part("a", "Write these masses in order of size. Start with the smallest.<br>1.2 kg &nbsp;&nbsp;&nbsp; 1250 g &nbsp;&nbsp;&nbsp; 0.9 kg &nbsp;&nbsp;&nbsp; 999 g", 2, sp=1), part("b", "Work out 1.2 kg + 450 g. Give your answer in kilograms.", 1, ans="Answer ________ kg", sp=0)),
 Q("Great", [3,1], stem("A jug holds 2.5 litres of lemonade. It is poured into glasses that each hold 200 ml."), part("a", "How many glasses can be filled, and how much lemonade is left over?", 3, ans="Answer ______ glasses, ______ ml left", sp=2),
   part("b", "How much more lemonade is needed to fill one more glass?", 1, ans="Answer ________ ml", sp=0)),
 Q("Great", [3,1], stem("A fence is 15.6 m long. A post is needed at each end and every 120 cm along the fence."), part("a", "How many posts are needed?", 3, sp=2),
   part("b", "Another fence uses 14 posts placed every 1.3 m, with a post at each end. How long is this fence?", 1, ans="Answer ________ m", sp=0)),
 Q("Killer", [2,1,1], part("a", "Change 3 m² into cm².", 2, ans="Answer ________ cm²"), part("b", "Change 45 000 cm² into m².", 1, ans="Answer ________ m²", sp=0), part("c", "Change 2 cm³ into mm³.", 1, ans="Answer ________ mm³", sp=0)),
 Q("Killer", [3,1], stem("A dose of medicine is 5 ml. The dose is taken 3 times a day. A bottle holds 0.15 litres."), part("a", "How many days will a full bottle last?", 3, ans="Answer ________ days", sp=2),
   part("b", "How much medicine is left after 7 days?", 1, ans="Answer ________ ml", sp=0)),
 Q("Killer", [2,2,1], stem("5 miles ≈ 8 km &nbsp;&nbsp;&nbsp;&nbsp; 1 kg ≈ 2.2 pounds"), part("a", "Change 60 miles into kilometres.", 2, ans="Answer ________ km"), part("b", "Change 11 pounds into kilograms.", 2, ans="Answer ________ kg"),
   part("c", "Which is longer, 10 miles or 15 km? Show how you decide.", 1, ans="", lines=1)),
 Q("Killer", [3,2,1], stem("A fish tank is a cuboid 50 cm long, 40 cm wide and 30 cm high. 1 cm³ = 1 ml"), part("a", "How many litres of water does the full tank hold?", 3, ans="Answer ________ litres", sp=2),
   part("b", "The tank is filled using a 750 ml jug. How many full jugs are needed?", 2), part("c", "1 litre of water has a mass of 1 kg. Work out the mass of the water in the full tank.", 1, ans="Answer ________ kg", sp=0)),
]
MS = [
 (1,"(a)","350","1",""), (1,"(b)","2.4","1",""), (1,"(c)","0.75","1",""), (1,"(d)","600","1",""),
 (2,"(a)","4250","1",""), (2,"(b)","6.5","1",""), (2,"(c)","1500","1",""),
 (3,"(a)","grams","1",""), (3,"(b)","metres","1",""), (3,"(c)","litres","1",""),
 (4,"(a)","0.9 kg, 999 g, 1.2 kg, 1250 g","2","M1 all in the same unit. A1 cao in original form."), (4,"(b)","1.65","1",""),
 (5,"(a)","12 glasses, 100 ml left","3","M1 2.5 litres = 2500 ml. M1 2500 ÷ 200. A1 both."), (5,"(b)","100","1",""),
 (6,"(a)","14","3","M1 120 cm = 1.2 m. M1 15.6 ÷ 1.2 = 13. A1 14."), (6,"(b)","16.9","1","13 gaps × 1.3."),
 (7,"(a)","30 000","2","M1 × 10 000 (or 300 × 100). A1 cao."), (7,"(b)","4.5","1",""), (7,"(c)","2000","1",""),
 (8,"(a)","10","3","M1 0.15 litres = 150 ml. M1 15 ml per day. A1 cao."), (8,"(b)","45","1",""),
 (9,"(a)","96","2","M1 60 ÷ 5 × 8. A1 cao."), (9,"(b)","5","2","M1 11 ÷ 2.2. A1 cao."), (9,"(c)","10 miles (= 16 km)","1",""),
 (10,"(a)","60","3","M1 50 × 40 × 30 (= 60 000 cm³). M1 ÷ 1000. A1 cao."), (10,"(b)","80","2","M1 60 000 ÷ 750. A1 cao."), (10,"(c)","60 kg","1",""),
]
check(Q, MS)
