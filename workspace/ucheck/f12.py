from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 12, "name": "Fractions of amounts", "calc": False}
assert (F(1,4)*36, F(1,5)*45, F(1,2)*50, F(1,10)*70) == (9, 9, 25, 7) and F(3,4)*48 == 36 and F(2,5)*35 == 14
assert F(15,60) == F(1,4) and F(12,30) == F(2,5) and F(5,8)*64 == 40 and F(7,10)*3000 == 2100
assert 30 - F(2,5)*30 == 18 and F(1,3)*18 == 6 and F(6,30) == F(1,5)
assert F(3,4)*80 == 60 and F(2,3)*93 == 62 and F(1,3)*F(1,2)*60 == 10
assert F(1,4)*240 == 60 and F(1,3)*180 == 60 and 240-60-60 == 120
assert 42/F(3,5) == 70 and 12/F(2,7) == 42 and F(3,4)*800 - F(3,8)*800 == 300
assert 1 - F(1,3) - F(1,4) == F(5,12) and 15/F(5,12) == 36 and F(1,3)*36 == 12
Q = [
 Q("Good", [1,1,1,1], stem("Work out"), part("a", fr(1, 4) + " of 36", 1, sp=0), part("b", fr(1, 5) + " of 45", 1, sp=0), part("c", fr(1, 2) + " of 50", 1, sp=0), part("d", fr(1, 10) + " of 70", 1, sp=0)),
 Q("Good", [2,2], stem("Work out"), part("a", fr(3, 4) + " of 48", 2), part("b", fr(2, 5) + " of 35", 2)),
 Q("Good", [1,2], part("a", "What fraction of 60 is 15? Give your answer in its simplest form.", 1, sp=0), part("b", "Write 12 as a fraction of 30. Give your answer in its simplest form.", 2)),
 Q("Great", [2,2], part("a", "Work out " + fr(5, 8) + " of £64", 2, ans="Answer £"), part("b", "Work out " + fr(7, 10) + " of 3 kg. Give your answer in grams.", 2, ans="Answer ________ g")),
 Q("Great", [2,1,1], stem("There are 30 students in a class. " + fr(2, 5) + " of the students are boys."), part("a", "How many girls are in the class?", 2), part("b", fr(1, 3) + " of the girls have a dog. How many girls have a dog?", 1, sp=0),
   part("c", "What fraction of the whole class are girls with a dog? Give your answer in its simplest form.", 1, sp=0)),
 Q("Great", [3,1], part("a", "Which is larger, " + fr(3, 4) + " of 80 or " + fr(2, 3) + " of 93? You must show your working.", 3, ans="Answer", sp=2), part("b", "Work out " + fr(1, 3) + " of " + fr(1, 2) + " of 60", 1, sp=0)),
 Q("Killer", [4], stem("Sam earns £240. He spends " + fr(1, 4) + " of it on rent. He then spends " + fr(1, 3) + " of what is left on food."), whole("How much money does Sam have left?", 4, ans="Answer £", sp=3)),
 Q("Killer", [3,1], part("a", fr(3, 5) + " of a number is 42. Work out the number.", 3, sp=2), part("b", fr(2, 7) + " of a different number is 12. Work out the number.", 1, sp=0)),
 Q("Killer", [4], stem("A water tank holds 800 litres when full. It is " + fr(3, 8) + " full."), whole("How many litres must be added so that the tank is " + fr(3, 4) + " full?", 4, ans="Answer ________ litres", sp=3)),
 Q("Killer", [4,1], stem("In a box of chocolates, " + fr(1, 3) + " are milk chocolate, " + fr(1, 4) + " are white chocolate and the rest are dark chocolate.", "There are 15 dark chocolates."),
   part("a", "How many chocolates are in the box?", 4, sp=3), part("b", "How many milk chocolates are in the box?", 1, sp=0)),
]
MS = [
 (1,"(a)","9","1",""), (1,"(b)","9","1",""), (1,"(c)","25","1",""), (1,"(d)","7","1",""),
 (2,"(a)","36","2","M1 48 ÷ 4 = 12. A1 cao."), (2,"(b)","14","2","M1 35 ÷ 5 = 7. A1 cao."),
 (3,"(a)",fr(1,4),"1",""), (3,"(b)",fr(2,5),"2","M1 12/30. A1 cao."),
 (4,"(a)","£40","2","M1 64 ÷ 8 = 8. A1 cao."), (4,"(b)","2100","2","M1 3000 g, or 0.3 kg = 300 g. A1 cao."),
 (5,"(a)","18","2","M1 12 boys. A1 cao."), (5,"(b)","6","1",""), (5,"(c)",fr(6,30)+" = "+fr(1,5),"1",""),
 (6,"(a)",fr(2,3)+" of 93 (62 against 60)","3","M1 3/4 of 80 = 60. M1 2/3 of 93 = 62. A1 conclusion."), (6,"(b)","10","1",""),
 (7,"","£120","4","M1 rent = 60. M1 left 180. M1 food = 60. A1 cao."),
 (8,"(a)","70","3","M1 42 ÷ 3 = 14 (one fifth). M1 14 × 5. A1 cao."), (8,"(b)","42","1",""),
 (9,"","300","4","M1 3/8 of 800 = 300. M1 3/4 of 800 = 600. M1 600 − 300. A1 cao."),
 (10,"(a)","36","4","M1 1/3 + 1/4 = 7/12. M1 dark = 5/12. M1 15 ÷ 5 × 12. A1 cao."), (10,"(b)","12","1","Ft their (a) ÷ 3."),
]
check(Q, MS)
