from qh import *
META = {"tier": "Foundation", "num": 28, "name": "Percentage change", "calc": True}
r2 = lambda v: round(v + 1e-9, 2)
assert r2(80*1.15) == 92 and r2(250*0.88) == 220 and (1.08, 0.65, 1.025)
assert (46-40)/40 == 0.15 and (50-42)/50 == 0.16
assert r2(12500*0.82) == 10250 and r2(240000*1.035) == 248400
assert (2400-2160)/2400 == 0.1 and (21-15)/15 == 0.4
assert r2(1200*0.03*4) == 144 and 1200+144 == 1344 and 300/36 > 8 and 300/36 < 9
assert r2(2000*1.04**3) == 2249.73 and r2(2249.728 - 2000) == 249.73
assert r2(64/0.8) == 80 and r2(54/1.2) == 45
assert round(1.1*0.9, 2) == 0.99
assert r2(360*1.2) == 432 and r2(420*0.95) == 399 and 432-399 == 33
Q = [
 Q("Good", [2,2], part("a", "Increase £80 by 15%", 2, ans="Answer £"), part("b", "Decrease 250 kg by 12%", 2, ans="Answer ________ kg")),
 Q("Good", [1,1,1], stem("Write down the decimal multiplier for"), part("a", "an increase of 8%", 1, sp=0), part("b", "a decrease of 35%", 1, sp=0), part("c", "an increase of 2.5%", 1, sp=0)),
 Q("Good", [2,2], part("a", "The price of a game rises from £40 to £46. Work out the percentage increase.", 2, ans="Answer ________ %"), part("b", "The price of a coat falls from £50 to £42. Work out the percentage decrease.", 2, ans="Answer ________ %")),
 Q("Great", [2,2], part("a", "A car is worth £12 500. Its value falls by 18%. Work out its new value.", 2, ans="Answer £"), part("b", "A house is worth £240 000. Its value rises by 3.5%. Work out its new value.", 2, ans="Answer £")),
 Q("Great", [2,2], part("a", "The population of a village falls from 2400 to 2160. Work out the percentage decrease.", 2, ans="Answer ________ %"),
   part("b", "Ali buys a bike for £15 and sells it for £21. Work out his percentage profit.", 2, ans="Answer ________ %")),
 Q("Great", [2,1,1], stem("Jo invests £1200 at 3% per year simple interest."), part("a", "Work out the interest she earns in 4 years.", 2, ans="Answer £"), part("b", "Work out the total value after 4 years.", 1, ans="Answer £", sp=0),
   part("c", "How many whole years will it take for the interest to be more than £300?", 1, sp=0)),
 Q("Killer", [3,1], stem("Sam invests £2000 at 4% per year compound interest."), part("a", "Work out the value of his investment after 3 years.", 3, ans="Answer £", sp=2), part("b", "Work out the total interest he earns.", 1, ans="Answer £", sp=0)),
 Q("Killer", [3,1], part("a", "In a sale, prices are reduced by 20%. A jacket costs £64 in the sale. Work out the price before the sale.", 3, ans="Answer £", sp=2),
   part("b", "A phone costs £54 including VAT at 20%. Work out the price before VAT.", 1, ans="Answer £", sp=1)),
 Q("Killer", [3,1], stem("The price of a share rises by 10%. The new price then falls by 10%."), part("a", "Work out the overall percentage change.", 3, ans="Answer ________ %", sp=2),
   part("b", "Explain why the price does not end up back where it started.", 1, ans="", lines=1)),
 Q("Killer", [5], stem("The same TV is sold in two shops.", "Shop A: £360 plus VAT at 20% &nbsp;&nbsp;&nbsp; Shop B: £420 with a 5% discount"), whole("Which shop is cheaper, and by how much?", 5, sp=3)),
]
MS = [
 (1,"(a)","£92","2","M1 80 × 1.15 or 15% = 12. A1 cao."), (1,"(b)","220","2","M1 250 × 0.88 or 12% = 30. A1 cao."),
 (2,"(a)","1.08","1",""), (2,"(b)","0.65","1",""), (2,"(c)","1.025","1",""),
 (3,"(a)","15%","2","M1 6 ÷ 40 × 100. A1 cao."), (3,"(b)","16%","2","M1 8 ÷ 50 × 100. A1 cao."),
 (4,"(a)","£10 250","2","M1 12 500 × 0.82. A1 cao."), (4,"(b)","£248 400","2","M1 240 000 × 1.035. A1 cao."),
 (5,"(a)","10%","2","M1 240 ÷ 2400 × 100. A1 cao."), (5,"(b)","40%","2","M1 6 ÷ 15 × 100. A1 cao."),
 (6,"(a)","£144","2","M1 3% of 1200 = 36 per year. A1 cao."), (6,"(b)","£1344","1",""), (6,"(c)","9","1",""),
 (7,"(a)","£2249.73","3","M1 1.04. M1 2000 × 1.04³. A1 cao."), (7,"(b)","£249.73","1",""),
 (8,"(a)","£80","3","M1 £64 = 80%. M1 64 ÷ 0.8 or 64 ÷ 80 × 100. A1 cao. (Not 64 × 1.2.)"), (8,"(b)","£45","1",""),
 (9,"(a)","1% decrease","3","M1 1.1 × 0.9. A1 0.99. A1 1% decrease. Or a worked example with a price."), (9,"(b)","The 10% decrease is of a bigger amount than the 10% increase was","1",""),
 (10,"","Shop B, by £33","5","M1 360 × 1.2. A1 £432. M1 420 × 0.95. A1 £399. A1 B, £33."),
]
check(Q, MS)
