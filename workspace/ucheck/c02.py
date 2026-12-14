from qh import *
from fractions import Fraction as F
META = {"tier": "Higher", "num": 2, "name": "Combining & changing ratios", "calc": False}
assert (2*4, 3*4, 5*3) == (8, 12, 15)
assert (3*3, 4*3, 5*2) == (9, 12, 10) and F(10, 31) == F(10, 9+12+10) and 62//31*10 == 20
assert F(6, 15) == F(2, 5)
assert F(7, 4) and (7*2, 4*2, 3*4) == (14, 8, 12) and F(14, 12) == F(7, 6)
assert (5*3, 2*3, 4*2) == (15, 6, 8) and F(15, 15+6+8) == F(15, 29)
assert 120 // 15 == 8 and (6*8, 40*8) == (48, 320) and 48 + 120 + 320 == 488
k = 6; assert 5*k - 12 == 3*k and 8*k == 48 and F(18, 18 + 9) == F(2, 3)
k = 24; assert F(7*k - 24, 3*k + 24) == F(3, 2) and 7*k == 168
x, y = 2, 1; assert F(3*x - y, x + 2*y) == F(5, 4) and F(x + y, x - y) == 3
assert (2*5, 3*5, 4*3) == (10, 15, 12) and 12 // (12 - 10) * 37 == 222
Q_ = [
 Q("Good", [2,1], stem("a : b = 2 : 3 and b : c = 4 : 5"), part("a", "Work out a : b : c", 2, sp=1), part("b", "Write down a : c", 1, sp=0)),
 Q("Good", [2,1,1], stem("A bag contains red, blue and green counters.", "red : blue = 3 : 4 and blue : green = 6 : 5"),
   part("a", "Work out red : blue : green", 2), part("b", "What fraction of the counters are green?", 1, sp=0),
   part("c", "There are 62 counters in the bag. How many are green?", 1, sp=0)),
 Q("Good", [2,1], stem("x : y = 3 : 5 and y : z = 2 : 3"), part("a", "Work out x : z in its simplest form.", 2), part("b", "Write x : z in the form 1 : n", 1, sp=0)),
 Q("Great", [1,2], stem("4a = 7b"), part("a", "Write down the ratio a : b", 1, sp=0), part("b", "b : c = 2 : 3<br>Work out a : c in its simplest form.", 2)),
 Q("Great", [2,1], stem("p : q = 2.5 : 1 and q : r = 3 : 4"), part("a", "Work out p : r in its simplest form.", 2),
   part("b", "Write p as a fraction of p + q + r", 1, sp=0)),
 Q("Great", [3,1], stem("A drink is made from orange juice, mango juice and water.", "orange : mango = 2 : 5 and mango : water = 3 : 8", "The drink contains 120 ml of mango juice."),
   part("a", "Work out how much orange juice and how much water the drink contains.", 3, ans="Orange ________ ml &nbsp;&nbsp; Water", sp=2),
   part("b", "Work out the total volume of the drink.", 1, sp=0)),
 Q("Killer", [3,2], stem("A box contains red and blue counters in the ratio 5 : 3", "12 red counters are taken out. The ratio of red to blue is now 1 : 1"),
   part("a", "How many counters were in the box at the start?", 3, sp=2),
   part("b", "How many blue counters must now be added to make the ratio red : blue = 2 : 3?", 2)),
 Q("Killer", [5], stem("Ann and Ben share some money in the ratio 7 : 3", "Ann then gives £24 to Ben. The ratio of Ann's money to Ben's money is now 3 : 2"),
   whole("How much money did Ann have at the start?", 5, ans="Answer £", sp=3)),
 Q("Killer", [3,2], stem("(3x − y) : (x + 2y) = 5 : 4"), part("a", "Find x : y in its simplest form.", 3, sp=2), part("b", "Hence find (x + y) : (x − y)", 2)),
 Q("Killer", [2,3], stem("a : b = 2 : 3 and b : c = 5 : 4"), part("a", "Work out a : b : c", 2),
   part("b", "c is 12 more than a.<br>Work out the value of a + b + c", 3, sp=2)),
]
MS = [
 (1,"(a)","8 : 12 : 15","2","M1 b made equal (e.g. 8 : 12 and 12 : 15). A1 cao."),
 (1,"(b)","8 : 15","1","Ft their (a)."),
 (2,"(a)","9 : 12 : 10","2","M1 blue made equal (12). A1 cao."),
 (2,"(b)",fr(10,31),"1","Ft their (a)."),
 (2,"(c)","20","1","Ft their (b) × 62."),
 (3,"(a)","2 : 5","2","M1 6 : 10 and 10 : 15, or 6 : 15 seen. A1 cao."),
 (3,"(b)","1 : 2.5","1","Ft their (a)."),
 (4,"(a)","7 : 4","1","B1 cao."),
 (4,"(b)","7 : 6","2","M1 14 : 8 and 8 : 12 (b made equal). A1 cao."),
 (5,"(a)","15 : 8","2","M1 5 : 2 and 3 : 4 combined (15 : 6 : 8). A1 cao."),
 (5,"(b)",fr(15,29),"1","Ft their combined ratio."),
 (6,"(a)","Orange 48 ml, water 320 ml","3","M1 6 : 15 : 40. M1 120 ÷ 15 = 8. A1 both."),
 (6,"(b)","488 ml","1","Ft 120 + their values."),
 (7,"(a)","48","3","M1 5k − 12 = 3k (or 2 parts = 12). M1 k = 6. A1 48."),
 (7,"(b)","9","2","M1 18 red needs 27 blue. A1 9. Ft their (a)."),
 (8,"","£168","5","M1 7k and 3k. M1 (7k − 24) : (3k + 24) = 3 : 2. M1 2(7k − 24) = 3(3k + 24). M1 k = 24. A1 £168."),
 (9,"(a)","2 : 1","3","M1 4(3x − y) = 5(x + 2y). M1 7x = 14y. A1 2 : 1."),
 (9,"(b)","3 : 1","2","M1 substitute x = 2, y = 1 (or 2y and y). A1 3 : 1."),
 (10,"(a)","10 : 15 : 12","2","M1 b made equal. A1 cao."),
 (10,"(b)","222","3","M1 c − a = 2 parts. M1 1 part = 6. A1 222 (37 × 6)."),
]
Q = Q_; check(Q, MS)
