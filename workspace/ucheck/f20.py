from qh import *
META = {"tier": "Foundation", "num": 20, "name": "Rounding, estimating & error intervals", "calc": False}
assert round(3762, -2) == 3800 and round(4.567, 1) == 4.6 and round(6.25) == 6 and round(25851, -3) == 26000
assert 50*20 == 1000 and 800/40 == 20 and 60*5/0.5 == 600
assert round(45678, -3) == 46000 and round(199.6, -2) == 200
assert 400*20 == 8000 and (6.3, 6.4) and (2350, 2449)
assert (100/4)**.5 == 5 and 3**2*20 == 180 and 40*25.5 == 1020 > 1000 and 40*24.5 == 980
Q = [
 Q("Good", [1,1,1,1], part("a", "Round 3762 to the nearest 100", 1, sp=0), part("b", "Round 4.567 to 1 decimal place.", 1, sp=0), part("c", "Round 0.0478 to 1 significant figure.", 1, sp=0), part("d", "Round 6.25 to the nearest whole number.", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "Round 25 851 to the nearest thousand.", 1, sp=0), part("b", "Round 7.995 to 2 decimal places.", 1, sp=0), part("c", "Round 0.6 to the nearest whole number.", 1, sp=0)),
 Q("Good", [2,2], stem("By rounding each number to 1 significant figure, work out an estimate for"), part("a", "48 × 21", 2), part("b", fr(798, 39), 2)),
 Q("Great", [4], whole("By rounding each number to 1 significant figure, work out an estimate for " + fr("61.3 × 4.92", "0.487"), 4, sp=3)),
 Q("Great", [2,2], part("a", "The length of a pencil is 12 cm, to the nearest centimetre. Write down the error interval for the length, l cm.", 2, ans="Answer ______ ≤ l &lt; ______"),
   part("b", "The mass of a bag is 3.4 kg, to 1 decimal place. Write down the error interval for the mass, m kg.", 2, ans="Answer ______ ≤ m &lt; ______")),
 Q("Great", [1,1,1,1], part("a", "Round 45 678 to 2 significant figures.", 1, sp=0), part("b", "Round 0.003049 to 2 significant figures.", 1, sp=0), part("c", "Round 3.14159 to 3 decimal places.", 1, sp=0), part("d", "Round 199.6 to 1 significant figure.", 1, sp=0)),
 Q("Killer", [2,2], stem("A school sells 397 tickets for a show at £19.95 each."), part("a", "Work out an estimate for the money taken.", 2, ans="Answer £"), part("b", "Is your answer an overestimate or an underestimate? Give a reason.", 2, ans="", lines=2)),
 Q("Killer", [2,2], part("a", "A number x is truncated to 1 decimal place. The result is 6.3. Write down the error interval for x.", 2, ans="Answer ______ ≤ x &lt; ______"),
   part("b", "2400 people went to a concert, to the nearest 100. Write down the least and greatest possible number of people.", 2, ans="Least ________ &nbsp; Greatest")),
 Q("Killer", [3,2], stem("Work out an estimate for"), part("a", rt(fr("99.2", "4.1")), 3, sp=2), part("b", "3.1² × 19.6", 2)),
 Q("Killer", [4], stem("A lift can safely carry 1000 kg. 40 bags of cement are put in the lift. Each bag has a mass of 25 kg, to the nearest kg."), whole("Can you be sure the lift is safe? You must show your working.", 4, ans="", sp=2), '<div class="lines"><div></div></div>'),
]
MS = [
 (1,"(a)","3800","1",""), (1,"(b)","4.6","1",""), (1,"(c)","0.05","1",""), (1,"(d)","6","1",""),
 (2,"(a)","26 000","1",""), (2,"(b)","8.00","1",""), (2,"(c)","1","1",""),
 (3,"(a)","1000","2","M1 50 × 20. A1 cao."), (3,"(b)","20","2","M1 800 ÷ 40. A1 cao."),
 (4,"","600","4","M1 60. M1 5. M1 0.5. A1 600 from correct roundings."),
 (5,"(a)","11.5 ≤ l &lt; 12.5","2","B1 11.5. B1 12.5."), (5,"(b)","3.35 ≤ m &lt; 3.45","2","B1 3.35. B1 3.45."),
 (6,"(a)","46 000","1",""), (6,"(b)","0.0030","1",""), (6,"(c)","3.142","1",""), (6,"(d)","200","1",""),
 (7,"(a)","£8000","2","M1 400 × 20. A1 cao."), (7,"(b)","Overestimate: both numbers were rounded up","2","B1 overestimate. B1 reason."),
 (8,"(a)","6.3 ≤ x &lt; 6.4","2","B1 6.3. B1 6.4."), (8,"(b)","Least 2350, greatest 2449","2","B1 B1."),
 (9,"(a)","5","3","M1 100 and 4. M1 √25. A1 cao."), (9,"(b)","180","2","M1 3² × 20. A1 cao."),
 (10,"","No: the bags could total up to 40 × 25.5 = 1020 kg, which is more than 1000 kg","4","B1 25.5. M1 40 × 25.5. A1 1020. A1 conclusion."),
]
check(Q, MS)
