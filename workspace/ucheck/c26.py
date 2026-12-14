from qh import *
META = {"tier": "Higher", "num": 26, "name": "Compound interest, growth & decay", "calc": True}
r2 = lambda v: round(v + 1e-9, 2)
assert r2(2000*1.03**2) == 2121.80 and 1500*0.04*3 == 180 and r2(1500*1.04**3) == 1687.30 and r2(1687.296 - 1680) == 7.30
assert 12000*0.8 == 9600 and r2(18000*0.85**4) == 9396.11 and 0.85**4 > 0.5 > 0.85**5
assert 8000*1.05**4 < 10000 < 8000*1.05**5
assert r2(5000*1.025**3) == 5384.45 and r2(5000*(1+0.075)) == 5375 and r2(5384.453 - 5375) == 9.45
assert r2(3000*1.04**3) == 3374.59 and r2(3374.59/1.04**3) == 3000.00
assert round((5618/5000)**0.5, 6) == 1.06 and r2(5618*1.06) == 5955.08
assert round(20000*0.88*0.95**2) == 15884 and round((1 - 0.88*0.95**2)*100, 1) == 20.6
u = 1000
for _ in range(3): u = 1.03*u - 50
assert r2(u) == 938.18
Q = [
 Q("Good", [3], stem("Ali invests £2000 for 2 years at 3% per year compound interest."), whole("Work out the value of his investment at the end of the 2 years.", 3, ans="Answer £", sp=2)),
 Q("Good", [2,2], stem("Bea invests £1500 for 3 years."), part("a", "Work out the simple interest she would earn at 4% per year.", 2, ans="Answer £"),
   part("b", "How much more would she earn at 4% per year compound interest?", 2, ans="Answer £")),
 Q("Good", [1,1,1], part("a", "Write down the multiplier for an increase of 15%.", 1, sp=0), part("b", "Write down the multiplier for a decrease of 8%.", 1, sp=0), part("c", "A car costs £12 000. Its value falls by 20% in a year. Work out its value after one year.", 1, ans="Answer £", sp=0)),
 Q("Great", [3,2], stem("A van costs £18 000. Its value depreciates by 15% each year."), part("a", "Work out its value after 4 years.", 3, ans="Answer £", sp=2),
   part("b", "After how many whole years will its value first be less than half of what it cost?", 2, ans="Answer ________ years")),
 Q("Great", [3,1], stem("The population of a town is 8000. The population grows by 5% each year."), part("a", "How many years will it take for the population to exceed 10 000?", 3, ans="Answer ________ years", sp=2),
   part("b", "Give one reason why this model may not be reliable in 50 years' time.", 1, ans="", lines=1)),
 Q("Great", [4], stem("Cara has £5000 to invest for 3 years.", "Account A pays 2.5% per year compound interest. Account B pays 7.5% simple interest in total over the 3 years."),
   whole("Which account gives more money at the end of 3 years, and by how much?", 4, sp=3)),
 Q("Killer", [3,1], stem("Dev invested some money at 4% per year compound interest. After 3 years it was worth £3374.59"), part("a", "How much did Dev invest?", 3, ans="Answer £", sp=2), part("b", "How much interest did he earn in total?", 1, ans="Answer £", sp=0)),
 Q("Killer", [3,1], stem("£5000 is invested at r% per year compound interest. After 2 years it is worth £5618"), part("a", "Work out the value of r.", 3, ans="r =", sp=2), part("b", "Work out the value after one more year.", 1, ans="Answer £", sp=1)),
 Q("Killer", [3,2], stem("A car costs £20 000. Its value falls by 12% in the first year and by 5% in each year after that."), part("a", "Work out its value after 3 years. Give your answer to the nearest pound.", 3, ans="Answer £", sp=2),
   part("b", "Work out the overall percentage decrease after 3 years. Give your answer to 1 decimal place.", 2, ans="Answer ________ %")),
 Q("Killer", [3,1], stem("Eve's savings at the start of year n + 1 are given by", "u<sub>n+1</sub> = 1.03u<sub>n</sub> − 50 &nbsp;&nbsp;&nbsp; u<sub>0</sub> = 1000"),
   part("a", "Work out u<sub>3</sub>. Give your answer to the nearest penny.", 3, ans="Answer £", sp=2), part("b", "Explain what the 1.03 and the 50 represent.", 1, ans="", lines=2)),
]
MS = [
 (1,"","£2121.80","3","M1 multiplier 1.03. M1 2000 × 1.03². A1 cao (must show 2 dp for money)."),
 (2,"(a)","£180","2","M1 1500 × 0.04 × 3 or 60 per year. A1 cao."), (2,"(b)","£7.30","2","M1 1500 × 1.04³ (= 1687.30 or 187.30 interest). A1 cao."),
 (3,"(a)","1.15","1",""), (3,"(b)","0.92","1",""), (3,"(c)","£9600","1",""),
 (4,"(a)","£9396.11","3","M1 0.85. M1 18 000 × 0.85⁴. A1 cao."), (4,"(b)","5","2","M1 0.85⁴ = 0.522… and 0.85⁵ = 0.443…, or year-by-year values. A1 cao."),
 (5,"(a)","5","3","M1 8000 × 1.05ⁿ for one n. M1 values for n = 4 (9724) and n = 5 (10 210). A1 cao."), (5,"(b)","eg growth rate unlikely to stay at 5% for 50 years","1","Any sensible reason."),
 (6,"","Account A, by £9.45","4","M1 5000 × 1.025³. A1 £5384.45. M1 5000 × 1.075 (= £5375). A1 A, £9.45."),
 (7,"(a)","£3000","3","M1 1.04³. M1 3374.59 ÷ 1.04³. A1 cao."), (7,"(b)","£374.59","1","Ft their (a)."),
 (8,"(a)","6","3","M1 5618 ÷ 5000 (= 1.1236). M1 √1.1236 (= 1.06). A1 cao."), (8,"(b)","£5955.08","1",""),
 (9,"(a)","£15 884","3","M1 20 000 × 0.88. M1 × 0.95². A1 15 884 (15 884.00)."), (9,"(b)","20.6%","2","M1 (20 000 − 15 884) ÷ 20 000 × 100, or 1 − 0.88 × 0.95². A1 20.6 (20.58)."),
 (10,"(a)","£938.18","3","M1 u<sub>1</sub> = 980. M1 u<sub>2</sub> = 959.40. A1 938.18 (938.182)."), (10,"(b)","3% interest each year; £50 taken out each year","1","Both needed."),
]
check(Q, MS)
