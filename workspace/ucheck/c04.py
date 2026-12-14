from qh import *
META = {"tier": "Higher", "num": 4, "name": "Percentages of amounts & percentage change", "calc": True}
assert round(0.17*640, 2) == 108.8 and round(85*1.12, 2) == 95.2
assert round(23/40*100, 1) == 57.5 and round((52-46)/46*100, 1) == 13.0
assert round(240*0.85, 2) == 204 and round(18000*0.93, 2) == 16740
assert round((18.70-22)/22*100, 1) == -15.0
assert round(1.06*0.94, 4) == 0.9964 and round((1-0.9964)*100, 2) == 0.36
assert round(0.35*0.6 + 0.4*0.4, 2) == 0.37
assert round(56*0.65, 2) == 36.4 and round(18.70*1.15, 3) == 21.505 and round(0.37*1200) == 444
assert round(1.2*1.15, 2) == 1.38 and round(63.48/1.38, 2) == 46
assert round(450*1.08, 2) == 486 and round(486*0.92, 2) == 447.12
Q = [
 Q("Good", [1,1,1], part("a", "Work out 17% of £640", 1, ans="Answer £", sp=1), part("b", "Increase £85 by 12%", 1, ans="Answer £", sp=1), part("c", "Decrease £56 by 35%", 1, ans="Answer £", sp=1)),
 Q("Good", [2,1], stem("Sam scored 23 out of 40 in a test."), part("a", "Write Sam's score as a percentage.", 2),
   part("b", "In the next test Sam scored 46 out of 80. Did Sam do better, worse or the same? Show how you decide.", 1, lines=1)),
 Q("Good", [2,2], stem("A jacket costs £240. In a sale, prices are reduced by 15%."), part("a", "Work out the sale price of the jacket.", 2, ans="Answer £"),
   part("b", "A car costs £18 000. Its value falls by 7%. Work out its new value.", 2, ans="Answer £")),
 Q("Great", [2,1], stem("The number of members of a club rose from 46 to 52."),
   part("a", "Work out the percentage increase. Give your answer to 1 decimal place.", 2, ans="Answer ________ %"),
   part("b", "Explain why the percentage increase is not 6%.", 1, lines=1)),
 Q("Great", [3,1], stem("The price of a book falls from £22 to £18.70."), part("a", "Work out the percentage decrease.", 3, ans="Answer ________ %", sp=2), part("b", "The new price then increases by 15%. Is the book back to £22? Show how you decide.", 1, lines=1)),
 Q("Great", [2,2], stem("A shop buys a lamp for £450 and sells it for 8% more than it paid."),
   part("a", "Work out the selling price.", 2, ans="Answer £"),
   part("b", "In a sale the selling price is reduced by 8%.<br>Work out the sale price. Is it the same as the original £450? Explain.", 2, ans="Answer £")),
 Q("Killer", [3,1], stem("The price of a bike goes up by 6%. The next month, the new price goes down by 6%."),
   part("a", "Work out the overall percentage change in the price of the bike.", 3, ans="Answer ________ %", sp=2),
   part("b", "Jo says, \"The price ends up where it started.\" Explain why Jo is wrong.", 1, lines=1)),
 Q("Killer", [4,1], stem("In a school, 60% of students are in the lower school and 40% are in the upper school.", "35% of the lower school students walk to school. 40% of the upper school students walk to school."),
   part("a", "What percentage of all the students walk to school?", 4, ans="Answer ________ %", sp=3), part("b", "There are 1200 students. How many walk to school?", 1, sp=0)),
 Q("Killer", [4,1], stem("The price of a phone is increased by 20%. The new price is then increased by a further 15%.", "The phone now costs £63.48."),
   part("a", "Work out the original price of the phone.", 4, ans="Answer £", sp=3), part("b", "Explain why 63.48 ÷ 1.35 does not give the original price.", 1, lines=1)),
 Q("Killer", [3,2], stem("Kate invests £2000. In the first year its value increases by 4%. In the second year its value decreases by 3%."),
   part("a", "Work out the value at the end of the second year.", 3, ans="Answer £", sp=2),
   part("b", "Work out the overall percentage change over the two years.", 2, ans="Answer ________ %", sp=1)),
]
assert round(2000*1.04*0.97, 2) == 2017.6 and round((2017.6-2000)/2000*100, 2) == 0.88
MS = [
 (1,"(a)","£108.80","1","B1 accept 108.8."), (1,"(b)","£95.20","1","B1 accept 95.2."), (1,"(c)","£36.40","1","B1 accept 36.4."),
 (2,"(a)","57.5%","2","M1 23 ÷ 40 × 100. A1 57.5."), (2,"(b)","The same: 46 ÷ 80 = 57.5%","1","B1 57.5% and a conclusion."),
 (3,"(a)","£204","2","M1 240 × 0.85 or 240 − 36. A1 204."), (3,"(b)","£16 740","2","M1 18 000 × 0.93. A1 16 740."),
 (4,"(a)","13.0%","2","M1 6 ÷ 46 × 100. A1 13.0 (accept 13)."), (4,"(b)","6 is the increase in members, not a percentage of the original 46","1","Must refer to dividing by the original."),
 (5,"(a)","15%","3","M1 22 − 18.70 = 3.30. M1 3.30 ÷ 22 × 100. A1 15."), (5,"(b)","No: 18.70 × 1.15 = £21.51","1","B1 21.505 or 21.51 with conclusion."),
 (6,"(a)","£486","2","M1 450 × 1.08. A1 486."), (6,"(b)","£447.12. No: 8% of £486 is more than 8% of £450","2","B1 447.12. B1 explanation (the 8% is of a bigger amount)."),
 (7,"(a)","0.36% decrease","3","M1 1.06 × 0.94. A1 0.9964. A1 0.36% decrease."), (7,"(b)","The 6% decrease is of a larger amount, so it ends lower","1",""),
 (8,"(a)","37%","4","M1 0.6 × 0.35 (= 0.21). M1 0.4 × 0.4 (= 0.16). M1 add. A1 37%."), (8,"(b)","444","1","Ft their (a) × 1200."),
 (9,"(a)","£46","4","M1 1.2 × 1.15 (= 1.38). M1 63.48 ÷ 1.38. A1 46. (M1 only for 63.48 ÷ 1.15 = 55.2 seen.)"), (9,"(b)","The increases multiply (1.2 × 1.15 = 1.38); they don't add to 35%","1",""),
 (10,"(a)","£2017.60","3","M1 2000 × 1.04 (= 2080). M1 × 0.97. A1 2017.60."), (10,"(b)","0.88% increase","2","M1 17.60 ÷ 2000 × 100 or 1.04 × 0.97 = 1.0088. A1 0.88% increase. Ft their (a)."),
]
check(Q, MS)
