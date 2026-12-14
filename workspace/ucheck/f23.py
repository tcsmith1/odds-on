from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 23, "name": "Sharing in a ratio", "calc": False}
sh = lambda t, *r: [t*x//sum(r) for x in r]
assert sh(40, 3, 5) == [15, 25] and sh(72, 5, 3) == [45, 27] and sh(60, 1, 2) == [20, 40] and sh(24, 1, 1, 2) == [6, 6, 12] and sh(45, 4, 5) == [20, 25]
assert 30*3//5 == 18 and F(2,5) and sh(84, 2, 5) == [24, 60] and 60-24 == 36 and sh(9, 1, 2) == [3, 6]
assert 12/3*4 == 16 and 12+16 == 28 and 35*3/7 == 15
assert sh(180, 2, 3, 4) == [40, 60, 80] and F(4, 9)
assert 21/3 == 7 and (4*7, 7*7) == (28, 49) and 28+49 == 77
assert sh(180, 1, 2, 3) == [30, 60, 90] and 36/3*10 == 120 and 3*12 == 36
assert min(15/1, 25/2, 60/4) == 12.5 and 12.5*7 == 87.5
Q = [
 Q("Good", [2,2], part("a", "Share £40 in the ratio 3 : 5", 2, ans="Answer £______ and £"), part("b", "Share 72 in the ratio 5 : 3", 2, ans="Answer ______ and")),
 Q("Good", [2,1,1], part("a", "Ali and Ben share 60 sweets in the ratio 1 : 2. How many sweets does each get?", 2, ans="Ali ________ &nbsp; Ben"), part("b", "Share 24 in the ratio 1 : 1 : 2", 1, sp=0),
   part("c", "Share 45 in the ratio 4 : 5", 1, sp=0)),
 Q("Good", [2,1], stem("In a class of 30 students, the ratio of boys to girls is 2 : 3"), part("a", "How many girls are in the class?", 2), part("b", "What fraction of the class are boys?", 1, sp=0)),
 Q("Great", [2,1,1], part("a", "Cara and Dev share £84 in the ratio 2 : 5. How much does each get?", 2, ans="Cara £________ &nbsp; Dev £"), part("b", "How much more does Dev get than Cara?", 1, ans="Answer £", sp=0),
   part("c", "Share 9 m in the ratio 1 : 2", 1, sp=0)),
 Q("Great", [3,1], stem("Green paint is made by mixing blue paint and yellow paint in the ratio 3 : 4"), part("a", "Lou uses 12 litres of blue paint. How many litres of green paint does she make?", 3, ans="Answer ________ litres", sp=2),
   part("b", "How much blue paint is needed to make 35 litres of green paint?", 1, ans="Answer ________ litres", sp=0)),
 Q("Great", [3,1], part("a", "Share 180 in the ratio 2 : 3 : 4", 3, sp=2), part("b", "What fraction of the 180 is the largest share?", 1, sp=0)),
 Q("Killer", [3,1], stem("Amy and Ben share some money in the ratio 4 : 7. Ben gets £21 more than Amy."), part("a", "How much does each get?", 3, ans="Amy £________ &nbsp; Ben £", sp=2), part("b", "How much money was shared?", 1, ans="Answer £", sp=0)),
 Q("Killer", [3,1], stem("The angles in a triangle are in the ratio 1 : 2 : 3"), part("a", "Work out the size of each angle.", 3, sp=2), part("b", "What type of triangle is it? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [3,1], stem("Some money is shared between Ali, Bea and Cal in the ratio 2 : 3 : 5. Cal gets £36 more than Ali."), part("a", "How much money was shared?", 3, ans="Answer £", sp=2), part("b", "How much does Bea get?", 1, ans="Answer £", sp=0)),
 Q("Killer", [5], stem("Concrete is made by mixing cement, sand and gravel in the ratio 1 : 2 : 4 by mass.", "Tom has 15 kg of cement, 25 kg of sand and 60 kg of gravel."), whole("What is the greatest mass of concrete he can make?", 5, ans="Answer ________ kg", sp=3)),
]
MS = [
 (1,"(a)","£15 and £25","2","M1 40 ÷ 8 = 5. A1 both."), (1,"(b)","45 and 27","2","M1 72 ÷ 8 = 9. A1 both."),
 (2,"(a)","Ali 20, Ben 40","2","M1 60 ÷ 3. A1 both."), (2,"(b)","6, 6, 12","1",""), (2,"(c)","20, 25","1",""),
 (3,"(a)","18","2","M1 30 ÷ 5 = 6. A1 cao."), (3,"(b)",fr(2,5),"1",""),
 (4,"(a)","Cara £24, Dev £60","2","M1 84 ÷ 7 = 12. A1 both."), (4,"(b)","£36","1",""), (4,"(c)","3 m and 6 m","1",""),
 (5,"(a)","28","3","M1 1 part = 4. M1 yellow = 16. A1 cao."), (5,"(b)","15","1",""),
 (6,"(a)","40, 60, 80","3","M1 180 ÷ 9 = 20. M1 2 × 20, 3 × 20, 4 × 20. A1 all three."), (6,"(b)",fr(4,9),"1",""),
 (7,"(a)","Amy £28, Ben £49","3","M1 3 parts = 21. M1 1 part = 7. A1 both."), (7,"(b)","£77","1",""),
 (8,"(a)","30°, 60°, 90°","3","M1 180 ÷ 6. M1 30 × 1, 2, 3. A1 all three."), (8,"(b)","Right-angled: one angle is 90°","1",""),
 (9,"(a)","£120","3","M1 3 parts = 36. M1 1 part = 12. A1 10 × 12."), (9,"(b)","£36","1",""),
 (10,"","87.5","5","M1 parts available: cement 15, sand 25 ÷ 2 = 12.5, gravel 60 ÷ 4 = 15. M1 sand runs out first. A1 12.5 parts. M1 12.5 × 7. A1 87.5."),
]
check(Q, MS)
