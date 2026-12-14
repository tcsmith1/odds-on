from qh import *
META = {"tier": "Foundation", "num": 21, "name": "Proportion, recipes & exchange rates", "calc": True}
r2 = lambda v: round(v + 1e-9, 2)
assert r2(3.20/4*7) == 5.60 and r2(3.20/4) == 0.80
assert (200/4*6, 2/4*6, 300/4*6, 200/4*2) == (300, 3, 450, 100)
assert r2(200*1.15) == 230 and r2(46/1.15) == 40
assert 150/12*30 == 375 and 500/150*12 == 40
assert r2(110/1.25) == 88 and 88-85 == 3 and r2(85*1.25) == 106.25
assert 5*12/6 == 10 and 5*12/4 == 15
assert min(10/4*8, 600/200*8, 5/1.6*8) == 20 and 600 - 20/8*200 == 100
d = 500*1.27; assert d == 635 and r2((635-480)/1.31) == 118.32
assert r2(4.50/3*5 + 3.80/2*3) == 13.20 and 12/(4.50/3) == 8
assert 270/45 == 6 and r2(6*4.55) == 27.3 and r2(27.3*1.49) == 40.68
Q = [
 Q("Good", [2,1], stem("4 pens cost £3.20"), part("a", "Work out the cost of 7 pens.", 2, ans="Answer £"), part("b", "Work out the cost of 1 pen.", 1, ans="Answer £", sp=0)),
 Q("Good", [1,1,1,1], stem("Here is a recipe for pancakes for 4 people.", "200 g flour &nbsp;&nbsp;&nbsp; 2 eggs &nbsp;&nbsp;&nbsp; 300 ml milk"),
   part("a", "How much flour is needed for 6 people?", 1, ans="Answer ________ g", sp=0), part("b", "How many eggs are needed for 6 people?", 1, sp=0), part("c", "How much milk is needed for 6 people?", 1, ans="Answer ________ ml", sp=0),
   part("d", "How much flour is needed for 2 people?", 1, ans="Answer ________ g", sp=0)),
 Q("Good", [1,2], stem("The exchange rate is £1 = €1.15"), part("a", "Change £200 into euros.", 1, ans="Answer €", sp=0), part("b", "Change €46 into pounds.", 2, ans="Answer £")),
 Q("Great", [2,2], stem("A recipe for 12 biscuits uses 150 g of butter."), part("a", "How much butter is needed for 30 biscuits?", 2, ans="Answer ________ g"),
   part("b", "Jo has 500 g of butter. What is the greatest number of biscuits she can make?", 2)),
 Q("Great", [3,1], stem("A jacket costs £85 in the UK. The same jacket costs $110 in the USA. The exchange rate is £1 = $1.25"), part("a", "Where is the jacket cheaper, and by how much in pounds?", 3, sp=2),
   part("b", "Change £85 into dollars.", 1, ans="Answer $", sp=0)),
 Q("Great", [2,1,1], stem("It takes 5 workers 12 days to paint a building. All the workers work at the same rate."), part("a", "How long would it take 6 workers?", 2, ans="Answer ________ days"),
   part("b", "Write down one assumption you have made.", 1, ans="", lines=1), part("c", "How many workers would be needed to paint the building in 4 days?", 1, sp=0)),
 Q("Killer", [4,1], stem("Lemonade for 8 people needs 4 lemons, 200 g of sugar and 1.6 litres of water.", "Sam has 10 lemons, 600 g of sugar and 5 litres of water."),
   part("a", "What is the greatest number of people Sam can make lemonade for?", 4, sp=3), part("b", "How much sugar will he have left over?", 1, ans="Answer ________ g", sp=0)),
 Q("Killer", [4], stem("Raj changes £500 into dollars when the rate is £1 = $1.27. He spends $480 on holiday.", "He changes the rest back into pounds when the rate is £1 = $1.31"), whole("How many pounds does he get back?", 4, ans="Answer £", sp=3)),
 Q("Killer", [3,1], stem("3 kg of apples cost £4.50. 2 kg of pears cost £3.80"), part("a", "Work out the cost of 5 kg of apples and 3 kg of pears.", 3, ans="Answer £", sp=2), part("b", "How many kilograms of apples can be bought for £12?", 1, ans="Answer ________ kg", sp=0)),
 Q("Killer", [5], stem("Mia's car travels 45 miles on 1 gallon of fuel. 1 gallon = 4.55 litres. Fuel costs £1.49 per litre."), whole("Work out the cost of the fuel for a journey of 270 miles.", 5, ans="Answer £", sp=3)),
]
MS = [
 (1,"(a)","£5.60","2","M1 3.20 ÷ 4 × 7. A1 cao."), (1,"(b)","£0.80 (80p)","1",""),
 (2,"(a)","300","1",""), (2,"(b)","3","1",""), (2,"(c)","450","1",""), (2,"(d)","100","1",""),
 (3,"(a)","€230","1",""), (3,"(b)","£40","2","M1 46 ÷ 1.15. A1 cao."),
 (4,"(a)","375","2","M1 150 ÷ 12 × 30 or 150 × 2.5. A1 cao."), (4,"(b)","40","2","M1 500 ÷ 150 × 12. A1 cao."),
 (5,"(a)","UK, by £3","3","M1 110 ÷ 1.25. A1 £88. A1 UK, £3. Or M1 85 × 1.25 = $106.25. A1. A1 UK, $3.75 = £3."), (5,"(b)","$106.25","1",""),
 (6,"(a)","10","2","M1 5 × 12 = 60 worker-days. A1 cao."), (6,"(b)","All workers work at the same rate (oe)","1",""), (6,"(c)","15","1",""),
 (7,"(a)","20","4","M1 lemons: 10 ÷ 4 × 8 = 20. M1 sugar: 24. M1 water: 25. A1 20."), (7,"(b)","100","1",""),
 (8,"","£118.32","4","M1 500 × 1.27 = 635. M1 635 − 480 = 155. M1 155 ÷ 1.31. A1 118.32."),
 (9,"(a)","£13.20","3","M1 1.50 per kg apples. M1 1.90 per kg pears. A1 cao."), (9,"(b)","8","1",""),
 (10,"","£40.68","5","M1 270 ÷ 45 = 6 gallons. M1 6 × 4.55 = 27.3 litres. M1 27.3 × 1.49. A1 40.677. A1 £40.68."),
]
check(Q, MS)
