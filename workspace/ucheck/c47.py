from qh import *
from math import isclose
META = {"tier": "Higher", "part": "Part 2", "num": 47, "name": "Reverse percentages", "calc": True}
c = lambda a, b: isclose(a, b, abs_tol=1e-6)
assert c(84/1.2, 70) and c(84 - 70, 14) and c(51/0.85, 60) and c(150/1.2, 125) and c(96/1.2, 80)
assert c(27600/0.92, 30000) and c(31050/1.035, 30000) and c(31050*1.035, 32136.75) and c(12150/0.9**2, 15000)
assert c(36/0.75, 48) and c(34/(2/3), 51)
assert c(5000*1.04**3, 5624.32) and 5624.32*1.04 < 6000 < 5624.32*1.04**2
assert c(84/1.4, 60) and c((63 - 60)/60*100, 5)
assert c(432/(0.8*0.9), 600) and c(1 - 0.8*0.9, 0.28)
Q = [
 Q("Good", [2,1], stem("After a 20% increase, the price of a bike is £84."), part("a", "Work out the price before the increase.", 2, ans="£"), part("b", "By how much did the price increase?", 1, ans="£", sp=0)),
 Q("Good", [2,1], stem("In a sale, a jacket costs £51 after a 15% discount."), part("a", "Work out the price before the sale.", 2, ans="£"),
   part("b", "Sam says the original price is 51 × 1.15 = £58.65. Explain his mistake.", 1, ans="", lines=1)),
 Q("Good", [2,1,1], stem("VAT is charged at 20%. A printer costs £150 including VAT."), part("a", "Work out the price before VAT.", 2, ans="£"),
   part("b", "How much VAT is paid?", 1, ans="£", sp=0), part("c", "A desk costs £96 including VAT. Work out its price before VAT.", 1, ans="£", sp=0)),
 Q("Great", [2,1], stem("The population of a town fell by 8%. It is now 27 600."), part("a", "Work out the population before the fall.", 2),
   part("b", "Kim works out 27 600 × 1.08. Explain why this is wrong.", 1, ans="", lines=1)),
 Q("Great", [2,1,1], stem("Ravi's salary increased by 3.5% to £31 050."), part("a", "Work out his salary before the increase.", 2, ans="£"),
   part("b", "How much was the increase?", 1, ans="£", sp=0), part("c", "The next year, his salary increases by 3.5% again. Work out his new salary.", 1, ans="£", sp=0)),
 Q("Great", [4], whole("A car loses 10% of its value each year.<br>After 2 years it is worth £12 150.<br>Work out its value when it was new.", 4, ans="£", sp=3)),
 Q("Killer", [4], stem("Shop A sells a coat for £36 after a 25% reduction.", "Shop B sells the same coat for £34 after a reduction of one third."),
   whole("Which shop had the higher price before the reduction? By how much?", 4, ans="Shop ________ by £", sp=3)),
 Q("Killer", [3,1,1], stem("Lena invests some money at 4% compound interest per year.", "After 3 years she has £5624.32"),
   part("a", "Work out how much she invested.", 3, ans="£"), part("b", "How much interest did she earn?", 1, ans="£", sp=0),
   part("c", "After how many more whole years will she first have more than £6000?", 1, sp=0)),
 Q("Killer", [5], stem("A shop sells a lamp for £84. This price gives the shop a profit of 40% on what it paid for the lamp.", "In a sale, the shop reduces the price of the lamp to £63."),
   whole("Work out the percentage profit or loss the shop now makes. Say whether it is a profit or a loss.", 5, ans="________ % &nbsp;", sp=3)),
 Q("Killer", [3,2], stem("The price of a TV is reduced by 20%. The new price is then reduced by a further 10%. The sale price is £432."),
   part("a", "Work out the original price.", 3, ans="£"), part("b", "Ali says the total reduction is 30%. Is he right? Explain.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","£70","2","M1 84 ÷ 1.2. A1 cao."), (1,"(b)","£14","1",""),
 (2,"(a)","£60","2","M1 51 ÷ 0.85. A1 cao."), (2,"(b)","£51 is 85% of the original, so divide by 0.85","1",""),
 (3,"(a)","£125","2","M1 150 ÷ 1.2. A1 cao."), (3,"(b)","£25","1",""), (3,"(c)","£80","1",""),
 (4,"(a)","30 000","2","M1 27 600 ÷ 0.92. A1 cao."), (4,"(b)","27 600 is 92% of the original, not 100%","1",""),
 (5,"(a)","£30 000","2","M1 31 050 ÷ 1.035. A1 cao."), (5,"(b)","£1050","1",""), (5,"(c)","£32 136.75","1",""),
 (6,"","£15 000","4","B1 multiplier 0.9. M1 0.9² (0.81). M1 12 150 ÷ 0.81. A1 cao."),
 (7,"","Shop B, by £3","4","M1 36 ÷ 0.75. A1 £48. M1 34 ÷ " + fr("2","3") + " (or × 1.5). A1 £51 and B by £3."),
 (8,"(a)","£5000","3","M1 1.04³. M1 5624.32 ÷ 1.04³. A1 cao."), (8,"(b)","£624.32","1",""), (8,"(c)","2","1","£5849.29, then £6083.26."),
 (9,"","5% profit","5","M1 84 ÷ 1.4. A1 cost £60. M1 63 − 60 = 3. M1 " + fr("3","60") + " × 100. A1 5% profit."),
 (10,"(a)","£600","3","M1 0.8 × 0.9 = 0.72. M1 432 ÷ 0.72. A1 cao."), (10,"(b)","No: it is 28%","2","M1 1 − 0.72 or 432 ÷ 600. A1 28%, not 30%, because the 10% is taken off a smaller amount."),
]
check(Q, MS)
