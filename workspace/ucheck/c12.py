from qh import *
from fractions import Fraction as F
META = {"tier": "Higher", "num": 12, "name": "Sharing in a ratio", "calc": True}
assert (96*5/8, 96*3/8) == (60, 36) and F(45,60) == F(3,4)
assert [750*k/10 for k in (2,3,5)] == [150, 225, 375] and F(1500,600) == F(5,2)
assert 21/7*3 == 9 and 9 + 21 == 30 and F(9,30) == F(3,10)
assert 12*9 == 108 and F(4,9)
assert 30/2 == 15 and 15*7 == 105 and (165 - 105)/15 == 4
assert round(30/8, 2) == 3.75 and 150/2*5 == 375
k = 20; assert 3*k + 20 == 5*k - 20 and 8*k == 160
assert 40/F(1,4) == 160
k = 2; assert 9*k + 10 == 2*(2*k + 10) and (9*k, 2*k) == (18, 4)
assert min(50*7, 120/2*7, 180/4*7) == 315
Q = [
 Q("Good", [2,1], part("a", "Share £96 in the ratio 5 : 3", 2, ans="Answer £ ______ and £"), part("b", "Simplify 45 : 60", 1, sp=0)),
 Q("Good", [2,2], part("a", "Share 750 g in the ratio 2 : 3 : 5", 2, ans="Answer ______ g, ______ g and ______ g"), part("b", "Write 1.5 kg : 600 g in its simplest form.", 2)),
 Q("Good", [2,1,1], stem("Green paint is made by mixing blue paint and yellow paint in the ratio 3 : 7", "Ali uses 21 litres of yellow paint."),
   part("a", "How much blue paint does he use?", 2, ans="Answer ________ litres"), part("b", "How much green paint does he make?", 1, ans="Answer ________ litres", sp=0),
   part("c", "What fraction of the green paint is blue?", 1, sp=0)),
 Q("Great", [3,1], stem("In a school, the ratio of boys to girls is 4 : 5", "There are 12 more girls than boys."),
   part("a", "How many students are in the school?", 3, sp=2), part("b", "What fraction of the students are boys?", 1, sp=0)),
 Q("Great", [4], stem("Ann, Ben and Cal share £165 in the ratio 2 : 5 : x", "Ann gets £30."), whole("Work out the value of x.", 4, ans="x =", sp=3)),
 Q("Great", [1,3], part("a", "Write 8 : 30 in the form 1 : n", 1, sp=0),
   part("b", "In a recipe, flour : sugar = 5 : 2<br>Jo has 400 g of flour and 150 g of sugar. What is the most flour she can use?", 3, ans="Answer ________ g", sp=2)),
 Q("Killer", [4], stem("Some money is shared between Asha and Ben in the ratio 3 : 5", "Ben then gives Asha £20. They now have the same amount."), whole("How much money was shared?", 4, ans="Answer £", sp=3)),
 Q("Killer", [4], stem(f"In a bag of sweets, {fr(1,4)} are red. The rest are blue and green in the ratio 2 : 1", "There are 40 green sweets."), whole("How many sweets are in the bag?", 4, sp=3)),
 Q("Killer", [4], stem("The ratio of Amy's age to her son's age is 9 : 2", "In 10 years' time, the ratio will be 2 : 1"), whole("How old are they now?", 4, ans="Amy ________ &nbsp; son", sp=3)),
 Q("Killer", [5], stem("Concrete is made from cement, sand and gravel in the ratio 1 : 2 : 4 by mass.", "A builder has 50 kg of cement, 120 kg of sand and 180 kg of gravel."),
   whole("What is the greatest mass of concrete the builder can make?", 5, ans="Answer ________ kg", sp=3)),
]
MS = [
 (1,"(a)","£60 and £36","2","M1 96 ÷ 8. A1 both."), (1,"(b)","3 : 4","1",""),
 (2,"(a)","150 g, 225 g, 375 g","2","M1 750 ÷ 10. A1 all three."), (2,"(b)","5 : 2","2","M1 1500 : 600. A1 cao."),
 (3,"(a)","9 litres","2","M1 21 ÷ 7 = 3. A1 cao."), (3,"(b)","30 litres","1","Ft 21 + their (a)."), (3,"(c)",fr(3,10),"1",""),
 (4,"(a)","108","3","M1 difference = 1 part. M1 1 part = 12. A1 108."), (4,"(b)",fr(4,9),"1",""),
 (5,"","x = 4","4","M1 2 parts = 30. M1 1 part = 15. M1 Cal gets 165 − 30 − 75 = £60. A1 4."),
 (6,"(a)","1 : 3.75","1",""), (6,"(b)","375 g","3","M1 sugar limits (150 g sugar needs 375 g flour; 400 g flour needs 160 g sugar). M1 150 ÷ 2 × 5. A1 375."),
 (7,"","£160","4","M1 3k + 20 = 5k − 20 (or difference 2 parts = £40). M1 k = 20. A1 Asha £60, Ben £100. A1 £160."),
 (8,"","160","4",f"M1 rest = {fr(3,4)}. M1 green = {fr(1,3)} of {fr(3,4)} = {fr(1,4)}. M1 40 × 4. A1 160."),
 (9,"","Amy 18, son 4","4","M1 9k + 10 and 2k + 10. M1 9k + 10 = 2(2k + 10). A1 k = 2. A1 both ages."),
 (10,"","315 kg","5","M1 a check of each ingredient (e.g. 120 kg sand needs 60 kg cement). M1 gravel limits: 180 ÷ 4 = 45. M1 45 kg cement, 90 kg sand. M1 45 × 7. A1 315."),
]
check(Q, MS)
