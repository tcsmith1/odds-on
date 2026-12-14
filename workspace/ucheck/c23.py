from qh import *
import math
META = {"tier": "Higher", "num": 23, "name": "Direct & inverse proportion", "calc": True}
assert 12/4 == 3 and 3*7 == 21 and 6*10/4 == 15
assert round(235/5, 2) == 47 and round(345/7.5, 2) == 46
assert 50/25 == 2 and math.sqrt(162/2) == 9
assert 8*3 == 24 and 24/16 == 1.5 and 24/0.5 == 48
assert 6/3 == 2 and round(2*math.sqrt(20), 2) == 8.94 and (10/2)**2 == 25
assert 20*9 == 180 and math.sqrt(180/5) == 6
assert round((1.2**3 - 1)*100, 1) == 72.8
assert (30/5, 30/3, 30/12) == (6, 10, 2.5)
assert 450/(3*5) == 30 and 1200/(5*30) == 8 and 1200/(4*30) == 10
Q = [
 Q("Good", [2,1], stem("y is directly proportional to x. When x = 4, y = 12"), part("a", "Find a formula for y in terms of x.", 2, ans="Answer"), part("b", "Work out the value of y when x = 7", 1, ans="y =", sp=0)),
 Q("Good", [2,1], stem("It takes 6 workers 10 days to build a wall."), part("a", "How long would it take 4 workers to build the same wall?", 2, ans="Answer ________ days"),
   part("b", "Write down one assumption you have made.", 1, ans="", lines=1)),
 Q("Good", [3], stem("A 500 g bag of rice costs £2.35. A 750 g bag of the same rice costs £3.45."), whole("Which bag is the better value? You must show your working.", 3, sp=2)),
 Q("Great", [2,2], stem("y is directly proportional to x². When x = 5, y = 50"), part("a", "Find a formula for y in terms of x.", 2), part("b", "Work out the positive value of x when y = 162", 2, ans="x =")),
 Q("Great", [2,1,1], stem("y is inversely proportional to x. When x = 3, y = 8"), part("a", "Find a formula for y in terms of x.", 2), part("b", "Work out the value of y when x = 16", 1, ans="y =", sp=0), part("c", "Work out the value of x when y = 0.5", 1, ans="x =", sp=0)),
 Q("Great", [2,1,1], stem("T is directly proportional to the square root of L. When L = 9, T = 6"), part("a", "Find a formula for T in terms of L.", 2), part("b", "Work out the value of T when L = 20. Give your answer to 2 decimal places.", 1, ans="T =", sp=0), part("c", "Work out the value of L when T = 10", 1, ans="L =", sp=0)),
 Q("Killer", [3,2], stem("The force, F, between two magnets is inversely proportional to the square of the distance, d, between them.", "When d = 3, F = 20"), part("a", "Find a formula for F in terms of d.", 3, sp=2), part("b", "Work out the value of d when F = 5", 2, ans="d =")),
 Q("Killer", [4], stem("y is directly proportional to x³."), whole("x is increased by 20%. Work out the percentage increase in y.", 4, ans="Answer ________ %", sp=3)),
 Q("Killer", [4], stem("y is inversely proportional to x. Complete the table."),
   T(("x", "2", "5", "", "12"), ("y", "15", "", "3", ""), w=[60, 70, 70, 70, 70]), whole("", 4, ans="", sp=2)),
 Q("Killer", [4,2], stem("3 machines make 450 items in 5 hours. All the machines work at the same rate."), part("a", "How long would it take 5 machines to make 1200 items?", 4, ans="Answer ________ hours", sp=2),
   part("b", "How many machines are needed to make 1200 items in 4 hours?", 2, ans="Answer")),
]
MS = [
 (1,"(a)","y = 3x","2","M1 12 = k × 4. A1 cao."), (1,"(b)","21","1","Ft their k."),
 (2,"(a)","15 days","2","M1 6 × 10 = 60 worker-days. A1 cao."), (2,"(b)","All the workers work at the same rate (oe)","1",""),
 (3,"","750 g bag: 46p per 100 g against 47p per 100 g","3","M1 a comparable unit price for one bag. M1 for both. A1 correct conclusion from correct values. Accept g per £ methods."),
 (4,"(a)","y = 2x²","2","M1 50 = k × 25. A1 cao."), (4,"(b)","9","2","M1 x² = 81. A1 cao."),
 (5,"(a)","y = "+fr(24, "x"),"2","M1 8 = k/3. A1 cao."), (5,"(b)","1.5","1",""), (5,"(c)","48","1",""),
 (6,"(a)","T = 2√L","2","M1 6 = k√9. A1 cao."), (6,"(b)","8.94","1","8.944…"), (6,"(c)","25","1",""),
 (7,"(a)","F = "+fr(180, "d²"),"3","M1 F = k/d². M1 20 = k/9. A1 cao."), (7,"(b)","6","2","M1 d² = 36. A1 cao."),
 (8,"","72.8%","4","M1 multiplier 1.2. M1 1.2³. A1 1.728. A1 72.8."),
 (9,"","x = 5 → y = 6; y = 3 → x = 10; x = 12 → y = 2.5","4","B1 k = 30 (xy = 30). B1 B1 B1 for each value."),
 (10,"(a)","8 hours","4","M1 450 ÷ 3 ÷ 5 = 30 items per machine per hour. M1 5 × 30 = 150 per hour. M1 1200 ÷ 150. A1 cao."), (10,"(b)","10","2","M1 1200 ÷ 4 ÷ 30. A1 cao."),
]
check(Q, MS)
