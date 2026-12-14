from qh import *
META = {"tier": "Foundation", "num": 11, "name": "Percentages of amounts", "calc": False}
assert (0.1*60, 0.5*84, 0.25*200, 0.01*600) == (6, 42, 50, 6) and 0.15*80 == 12 and 0.01*350 == 3.5
assert 0.35*240 == 84 and 0.025*400 == 10 and round(60*1.2, 2) == 72 and round(450*0.7, 2) == 315
assert 18/25 == 0.72 and round(0.4*70, 2) == round(0.7*40, 2) == 28 and 30/40 == 0.75
assert round(120*0.85*0.9, 2) == 91.80 and 120*0.75 == 90 and round(340*1.2, 2) == 408 and 96/1.2 == 80
assert 75/0.25 == 300 and 0.4*300 == 120 and 250*0.88 == 220 and 240*0.9 == 216
Q = [
 Q("Good", [1,1,1,1], stem("Work out"), part("a", "10% of 60", 1, sp=0), part("b", "50% of 84", 1, sp=0), part("c", "25% of 200", 1, sp=0), part("d", "1% of 600", 1, sp=0)),
 Q("Good", [2,1], stem("Work out"), part("a", "15% of 80", 2), part("b", "1% of 350", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "Write 0.35 as a percentage.", 1, ans="Answer ________ %", sp=0), part("b", "Write " + fr(3, 4) + " as a percentage.", 1, ans="Answer ________ %", sp=0), part("c", "Write 7% as a decimal.", 1, sp=0)),
 Q("Great", [2,2], stem("Work out"), part("a", "35% of 240", 2), part("b", "2.5% of 400", 2)),
 Q("Great", [2,2], part("a", "Increase £60 by 20%", 2, ans="Answer £"), part("b", "Decrease 450 by 30%", 2)),
 Q("Great", [2,1,2], part("a", "Ella scores 18 out of 25 in a test. What percentage is this?", 2, ans="Answer ________ %"), part("b", "Which is larger, 40% of 70 or 70% of 40? Show how you decide.", 1, ans="", lines=1),
   part("c", "Write 30 as a percentage of 40", 2, ans="Answer ________ %")),
 Q("Killer", [4,1], stem("A coat costs £120. In a sale, the price is reduced by 15%. The sale price is then reduced by a further 10%."), part("a", "Work out the final price of the coat.", 4, ans="Answer £", sp=3),
   part("b", "Kim says, 'That is the same as 25% off.' Is Kim correct? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [2,2], stem("VAT is charged at 20%."), part("a", "A TV costs £340 before VAT. Work out its price including VAT.", 2, ans="Answer £"), part("b", "A lamp costs £96 including VAT. Work out its price before VAT.", 2, ans="Answer £")),
 Q("Killer", [4], stem("In a school, 40% of students walk, 35% come by bus and the rest come by car.", "75 students come by car."), whole("How many students walk?", 4, sp=3)),
 Q("Killer", [4], stem("The same bike is sold in two shops.", "Shop A: £250, with 12% off. &nbsp;&nbsp;&nbsp; Shop B: £240, with " + fr(1, 10) + " off."), whole("Which shop is cheaper, and by how much?", 4, sp=3)),
]
MS = [
 (1,"(a)","6","1",""), (1,"(b)","42","1",""), (1,"(c)","50","1",""), (1,"(d)","6","1",""),
 (2,"(a)","12","2","M1 10% = 8 and 5% = 4. A1 cao."), (2,"(b)","3.5","1",""),
 (3,"(a)","35%","1",""), (3,"(b)","75%","1",""), (3,"(c)","0.07","1",""),
 (4,"(a)","84","2","M1 a correct build-up, eg 10% = 24, 5% = 12. A1 cao."), (4,"(b)","10","2","M1 1% = 4 or 5% = 20. A1 cao."),
 (5,"(a)","£72","2","M1 20% = 12. A1 cao."), (5,"(b)","315","2","M1 30% = 135. A1 cao."),
 (6,"(a)","72%","2","M1 18/25 = 72/100. A1 cao."), (6,"(b)","They are the same: both are 28","1",""), (6,"(c)","75%","2","M1 30/40. A1 cao."),
 (7,"(a)","£91.80","4","M1 15% of 120 = 18. A1 £102. M1 10% of 102 = 10.20. A1 cao."), (7,"(b)","No: 25% off would give £90, not £91.80","1",""),
 (8,"(a)","£408","2","M1 20% = 68. A1 cao."), (8,"(b)","£80","2","M1 96 = 120%, or 96 ÷ 1.2. A1 cao."),
 (9,"","120","4","M1 car = 25%. M1 25% = 75, so 100% = 300. A1 300 students. A1 120."),
 (10,"","Shop B, by £4","4","M1 12% of 250 = 30 (A = £220). M1 ⅒ of 240 = 24 (B = £216). A1 both prices. A1 B, £4."),
]
check(Q, MS)
